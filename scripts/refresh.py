"""Weekly refresh (and backfill) for Zscaler News & Updates.

Weekly run:
  1. Collect new items from Zscaler's own sources (release notes; Product Insights, Company News, Cybersecurity Best
     Practices and Security Research blogs; press releases).
  2. Triage with Claude: card, digest line or skip; product section; importance 1-5; competitive only when the source
     itself compares vendors or approaches.
  3. Keep at most 25 cards per Sunday-to-Saturday week (most important first). Estimate the cost; if it's over the $5
     cap, stop before writing and ask Tim (the workflow opens an issue).
  4. Write each card with Claude from the source text only.
  5. Layer 1 checks in code on every card (link, dates, every number/version/CVE found on the source page).
  6. Layer 2 AI fact-check, in a separate fresh request, when a trigger applies (see triggers()).
  7. Highlights: the top 8 cards per week by importance.
  8. Data Center tab: Trust portal posts filtered to Tim's clouds and data centers (see trust_candidates()).
  9. Write site/data/news.json, runs/held.json, runs/<date>.md and runs/state.json. The workflow opens a pull request.

Backfill (--backfill START END): estimate stage (collect + triage through the Batch API, plan saved for approval), then
write stage (cards through the Batch API, Layer 1 code check only) into site/data/backfill-<name>.json.

Model: Claude Opus 5.5 at high effort (Tim's choice, 2026-11-30).
Authentication: Workload Identity Federation from GitHub Actions (no API key stored anywhere).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

import feedparser
import requests
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).parent))
import sources  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
NEWS = ROOT / "site" / "data" / "news.json"
RUNS = ROOT / "runs"
STATE = RUNS / "state.json"
HELD = RUNS / "held.json"

MODEL = "claude-opus-5-5"
EFFORT = "high"
PRICES = {"in": 4.0, "out": 20.0, "cache_write": 5.0, "cache_read": 0.20, "search": 0.01}  # USD per MTok / per search
BATCH_DISCOUNT = 0.5          # Message Batches API: half price (backfill runs)
MAX_CARDS_PER_WEEK = 25       # full AI cards per Sunday-to-Saturday week, all tabs together (Tim, 2026-12-01)
HIGHLIGHTS_PER_WEEK = 8       # top highlights per week: two even rows of 4 on the site (Tim, 2026-12-01)
COST_CAP = 5.00               # weekly runs stop before writing and ask when the estimate is above this (Tim, 2026-12-01)
# Per-card cost estimates, measured on the Nov 30 run (write $0.97 / 23 cards, fact-check $0.60 / 18) plus a margin
EST_WRITE_PER_CARD = 0.05
EST_CHECK_PER_CARD = 0.04
SOURCE_CHARS = 24000
UA = "Mozilla/5.0 (compatible; ZscalerNewsBot/1.0; +https://news.timzscaler.com)"
ET = dt.timezone(dt.timedelta(hours=-5))  # labels only; GitHub runs the schedule in America/New_York

CATEGORIES = ["release-notes", "announcements", "threatlabz", "corporate"]  # card categories ("advisories" is legacy)

# ----------------------------------------------------------------------------------------------
# Usage + cost tracking
# ----------------------------------------------------------------------------------------------
class Usage:
    def __init__(self):
        self.t = {"in": 0, "out": 0, "cache_write": 0, "cache_read": 0, "search": 0, "calls": 0}
        self.by_step: dict[str, float] = {}
        self.discount = 0.0

    def add(self, step: str, u, factor: float = 1.0) -> None:
        if u is None:
            return
        d = {
            "in": getattr(u, "input_tokens", 0) or 0,
            "out": getattr(u, "output_tokens", 0) or 0,
            "cache_write": getattr(u, "cache_creation_input_tokens", 0) or 0,
            "cache_read": getattr(u, "cache_read_input_tokens", 0) or 0,
            "search": getattr(getattr(u, "server_tool_use", None), "web_search_requests", 0) or 0,
        }
        for k, v in d.items():
            self.t[k] += v
        self.t["calls"] += 1
        self.by_step[step] = self.by_step.get(step, 0.0) + self.cost(d) * factor
        self.discount += self.cost(d) * (1 - factor)

    @staticmethod
    def cost(d) -> float:
        return (d["in"] * PRICES["in"] + d["out"] * PRICES["out"] + d["cache_write"] * PRICES["cache_write"]
                + d["cache_read"] * PRICES["cache_read"]) / 1e6 + d["search"] * PRICES["search"]

    def total(self) -> float:
        return self.cost(self.t) - self.discount


USAGE = Usage()

# ----------------------------------------------------------------------------------------------
# Claude client (Workload Identity Federation from GitHub Actions)
# ----------------------------------------------------------------------------------------------
def github_oidc_token() -> str:
    """Fetch a fresh GitHub OIDC token each time the SDK asks (tokens last ~5 minutes; the request URL lasts the job)."""
    url = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=https://api.anthropic.com"
    r = requests.get(url, headers={"Authorization": "Bearer " + os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]}, timeout=30)
    r.raise_for_status()
    return r.json()["value"]


def make_client():
    import anthropic
    from anthropic import WorkloadIdentityCredentials

    creds = WorkloadIdentityCredentials(
        identity_token_provider=github_oidc_token,
        federation_rule_id=os.environ["ANTHROPIC_FEDERATION_RULE_ID"],
        organization_id=os.environ["ANTHROPIC_ORGANIZATION_ID"],
        service_account_id=os.environ["ANTHROPIC_SERVICE_ACCOUNT_ID"],
        workspace_id=os.environ["ANTHROPIC_WORKSPACE_ID"],
    )
    return anthropic.Anthropic(credentials=creds, max_retries=4, timeout=900)


class Refused(Exception):
    pass


def text_of(msg) -> str:
    return "".join(getattr(b, "text", "") for b in msg.content if getattr(b, "type", "") == "text")


def ask_json(client, step: str, system: str, user: str, schema: dict, effort: str = EFFORT, max_tokens: int = 32000) -> dict:
    """One structured-output request. The system prompt is cached so repeated card requests are cheaper."""
    msg = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user}],
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": schema}},
    )
    USAGE.add(step, msg.usage)
    if msg.stop_reason == "refusal":
        raise Refused(step)
    if msg.stop_reason == "max_tokens":
        raise RuntimeError(f"{step}: response hit max_tokens")
    return json.loads(text_of(msg))


def batch_json(client, step: str, system: str, jobs: list[tuple[str, str]], schema: dict, effort: str = EFFORT,
               max_tokens: int = 32000, poll: int = 30, max_wait: int = 5 * 3600) -> dict:
    """Structured-output requests through the Message Batches API (half price; results usually within an hour).
    jobs: [(custom_id, user_text)]. Returns {custom_id: parsed dict, or an Exception for that request}."""
    if not jobs:
        return {}
    reqs = [{"custom_id": cid, "params": {
        "model": MODEL, "max_tokens": max_tokens,
        "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        "messages": [{"role": "user", "content": user}],
        "output_config": {"effort": effort, "format": {"type": "json_schema", "schema": schema}}}} for cid, user in jobs]
    b = client.messages.batches.create(requests=reqs)
    print(f"{step}: batch {b.id} submitted with {len(reqs)} requests")
    waited = 0
    while b.processing_status != "ended":
        if waited >= max_wait:
            client.messages.batches.cancel(b.id)
            raise RuntimeError(f"{step}: batch {b.id} did not finish within {max_wait // 3600} hours")
        time.sleep(poll)
        waited += poll
        b = client.messages.batches.retrieve(b.id)
    out = {}
    for r in client.messages.batches.results(b.id):
        res = r.result
        if res.type != "succeeded":
            out[r.custom_id] = RuntimeError(f"batch request {res.type}")
            continue
        msg = res.message
        USAGE.add(step, msg.usage, factor=BATCH_DISCOUNT)
        if msg.stop_reason == "refusal":
            out[r.custom_id] = Refused(step)
        elif msg.stop_reason == "max_tokens":
            out[r.custom_id] = RuntimeError(f"{step}: response hit max_tokens")
        else:
            try:
                out[r.custom_id] = json.loads(text_of(msg))
            except json.JSONDecodeError as ex:
                out[r.custom_id] = ex
    for cid, _ in jobs:
        out.setdefault(cid, RuntimeError("no result returned"))
    print(f"{step}: batch {b.id} finished after about {waited // 60} minutes")
    return out


# ----------------------------------------------------------------------------------------------
# Fetching sources
# ----------------------------------------------------------------------------------------------
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.8"})


def clean_text(fragment: str) -> str:
    soup = BeautifulSoup(fragment or "", "html.parser")
    for t in soup(["script", "style", "noscript", "svg", "img"]):
        t.decompose()
    txt = soup.get_text("\n")
    txt = html.unescape(txt)
    txt = re.sub(r"[ \t ]+", " ", txt)
    txt = re.sub(r"\n\s*\n+", "\n\n", txt)
    return txt.strip()


PAGE_CACHE: dict[str, str] = {}
PAGE_TITLE: dict[str, str] = {}
_MONTHS = "january february march april may june july august september october november december".split()


def date_strings_full(text: str) -> list[dt.date]:
    out = []
    for m in re.finditer(r"\b(" + "|".join(_MONTHS) + r")\s+(\d{1,2}),\s+(\d{4})\b", text, re.I):
        try:
            out.append(dt.date(int(m.group(3)), _MONTHS.index(m.group(1).lower()) + 1, int(m.group(2))))
        except ValueError:
            pass
    return out


def press_title(page: str, url: str) -> str:
    """The page's first substantial line that isn't site chrome; falls back to the URL slug."""
    for line in page.split("\n"):
        t = line.strip()
        if len(t) > 25 and not re.match(r"(?i)(news and announcements|press release|skip to|menu)", t):
            return t[:300]
    return urlparse(url).path.rstrip("/").rsplit("/", 1)[-1].replace("-", " ").capitalize()


FETCH_FAILED: list[str] = []


def fetch_page_text(url: str) -> str:
    try:
        for attempt in range(4):  # zscaler.com (Cloudflare) answers 429 to bursts: wait and retry before giving up
            r = SESSION.get(url, timeout=40)
            if r.status_code not in (403, 429, 500, 502, 503, 504) or attempt == 3:
                break
            ra = r.headers.get("Retry-After", "")
            time.sleep(int(ra) if ra.isdigit() and int(ra) <= 120 else (30, 60, 90)[attempt] if r.status_code == 429 else 5 * (attempt + 1))
        if r.status_code != 200 or "html" not in r.headers.get("content-type", ""):
            if r.status_code != 404:
                FETCH_FAILED.append(f"{url} ({r.status_code})")
            return ""
        soup = BeautifulSoup(r.text, "html.parser")
        og = soup.find("meta", attrs={"property": "og:title"})
        h1 = soup.find("h1")
        t0 = (og.get("content") if og else "") or (h1.get_text(" ", strip=True) if h1 else "")
        if t0:
            PAGE_TITLE[url] = re.sub(r"\s*\|\s*Zscaler.*$", "", html.unescape(t0)).strip()
        for t in soup(["script", "style", "noscript", "svg", "nav", "header", "footer", "form", "aside"]):
            t.decompose()
        main = soup.find("article") or soup.find("main") or soup.body or soup
        return clean_text(str(main))[:SOURCE_CHARS * 2]
    except requests.RequestException as ex:
        FETCH_FAILED.append(f"{url} ({type(ex).__name__})")
        return ""


def entry_date(e) -> dt.date | None:
    for k in ("published_parsed", "updated_parsed"):
        t = e.get(k)
        if t:
            return dt.date(t.tm_year, t.tm_mon, t.tm_mday)
    return None


def deploy_date(link: str) -> dt.date | None:
    """help.zscaler.com links carry the real per-cloud deployment date (the feed's pubDate can be a later edit time)."""
    from urllib.parse import parse_qs
    v = parse_qs(urlparse(link or "").query).get("deployment_date", [None])[0]
    try:
        return dt.date.fromisoformat(v) if v else None
    except ValueError:
        return None


def norm_url(url: str) -> str:
    """Same page, ignoring www. and a trailing slash. The query string is kept: every help.zscaler.com release note
    shares one page path and differs only by its ?deployment_date=...&id=..."""
    u = urlparse((url or "").strip())
    return (u.netloc.lower().replace("www.", "") + u.path.rstrip("/")).lower() + (("?" + u.query) if u.query else "")


def item_key(url: str, title: str) -> str:
    return hashlib.sha1((url.strip() + "|" + title.strip()).encode()).hexdigest()[:16]


def read_feed(url: str):
    try:
        for attempt in range(3):  # zscaler.com (Cloudflare) answers 429 to bursts: wait and retry
            r = SESSION.get(url, timeout=60)
            if r.status_code != 429 or attempt == 2:
                break
            ra = r.headers.get("Retry-After", "")
            time.sleep(int(ra) if ra.isdigit() and int(ra) <= 120 else 30 * (attempt + 1))
        if r.status_code != 200:
            return None, f"HTTP {r.status_code}"
        f = feedparser.parse(r.content)
        if f.bozo and not f.entries:
            return None, "unreadable feed"
        return f, None
    except requests.RequestException as ex:
        return None, type(ex).__name__


def collect(since: dt.date, until: dt.date, seen: dict) -> tuple[list[dict], list[str]]:
    """Return candidate items published in [since, until] that haven't been processed before, plus a coverage log."""
    year = until.year
    out, log = [], []

    gov_skipped = [0]

    def add(**kw):
        if not kw["date"] or not (since <= kw["date"] <= until):
            return
        if not sources.host_allowed(urlparse(kw["url"]).hostname or "", sources.ZSCALER_HOSTS):
            return
        if sources.is_gov(kw["title"], kw["url"]):  # GovCloud is ignored
            gov_skipped[0] += 1
            return
        if kw["source"] == "trust":  # service advisories: only ones that touch Tim's customers' clouds
            clouds = kw.get("clouds") or []
            if clouds and not set(clouds) & set(sources.MY_CLOUDS):
                return
        k = item_key(kw["url"], kw["title"])
        if k in seen:
            return
        kw["key"] = k
        out.append(kw)

    years = {year, since.year}
    for product, path, page in sources.RELEASE_NOTE_FEEDS:
        for y in sorted(years):
            f, err = read_feed(f"{sources.HELP}/{path.format(year=y)}")
            if err:
                log.append(f"- {product} release notes {y}: not read ({err})")
                continue
            n = 0
            for e in f.entries:
                d = deploy_date(e.get("link", "")) or entry_date(e)
                before = len(out)
                add(source="help", category="release-notes", product=product, title=clean_text(e.get("title", "")),
                    url=e.get("link", ""), date=d, feed_text=clean_text(e.get("description", "") or e.get("summary", "")),
                    summary_page=f"https://help.zscaler.com/{page.format(year=y)}")
                n += len(out) - before
            log.append(f"- {product} release notes {y}: {n} new")

    f, err = read_feed(sources.BLOG_FEED)
    if err:
        log.append(f"- Zscaler blogs: not read ({err})")
    else:
        n0 = len(out)
        for e in f.entries:
            link = e.get("link", "")
            seg = urlparse(link).path.strip("/").split("/")
            cat = sources.BLOG_PATH_CATEGORY.get(seg[1] if len(seg) > 1 else "")
            if not cat:  # only the blog sections Tim chose
                continue
            add(source="blog", category=cat, product="", title=clean_text(e.get("title", "")), url=link, date=entry_date(e),
                feed_text=clean_text(e.get("description", "") or e.get("summary", "")), blog_section=seg[1] if len(seg) > 1 else "")
        log.append(f"- Zscaler blogs: {len(out) - n0} new")

    # press releases from zscaler.com (sitemap -> each page's own publish date)
    n0 = len(out)
    try:
        pages, listed = sitemap_pages(since, lambda loc: sources.PRESS_PATH in loc and not loc.rstrip("/").endswith("/featured"),
                                      sources.PRESS_MAX_PAGES, until=until, cache=load_json(page_dates_file(), {}))
        for loc, page, pub in pages:
            add(source="press", category="corporate", product="", title=PAGE_TITLE.get(loc) or press_title(page, loc), url=loc, date=pub,
                feed_text=page[:1500])
        log.append(f"- Press releases (zscaler.com/press): {len(out) - n0} new ({listed} recently edited pages checked)")
    except Exception as ex:
        log.append(f"- Press releases (zscaler.com/press): not read ({type(ex).__name__})")

    for name, url, cat, src in (("Press releases (ir.zscaler.com)", sources.IR_FEED, "corporate", "ir"),):
        f, err = read_feed(url)
        if err:
            log.append(f"- {name}: not read ({err})")
            continue
        n0 = len(out)
        for e in f.entries:
            raw_title = re.sub(r"\s+", " ", clean_text(e.get("title", ""))).strip()
            clouds = sources.clouds_in_title(raw_title) if src == "trust" else []
            add(source=src, category=cat, product="", title=(raw_title.rsplit(" - ", 1)[0].strip() if clouds else raw_title),
                raw_title=raw_title, clouds=clouds, url=e.get("link", ""),
                date=entry_date(e), feed_text=clean_text(e.get("description", "") or e.get("summary", "")))
        log.append(f"- {name}: {len(out) - n0} new")
    log.append(f"- GovCloud items ignored: {gov_skipped[0]}")
    return out, log


def page_dates_file() -> Path:
    """Publish dates already read, so later backfill months skip those pages."""
    return RUNS / "backfill" / "page-dates.json"


def sitemap_pages(since: dt.date, want, max_pages: int, until: dt.date | None = None, pause: float = 1.0,
                  cache: dict | None = None) -> tuple[list[tuple[str, str, dt.date | None]], int]:
    """zscaler.com sitemap -> pages edited since `since` that match `want(loc)`. Each page is opened to read its own
    publish date (the first full date on the page), because the sitemap's lastmod also changes when old pages are edited.
    Pages are read one at a time with a pause (Cloudflare throttles bursts). `cache` maps url -> [lastmod, date]: a page
    whose lastmod hasn't changed is only re-read when its known date falls inside the window.
    Returns (pages published inside the window with their text, number of pages listed)."""
    import xml.etree.ElementTree as ETree
    r = SESSION.get(sources.SITEMAP, timeout=60)
    r.raise_for_status()
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    rows = [(u.findtext("s:loc", namespaces=ns) or "", (u.findtext("s:lastmod", namespaces=ns) or "")[:10])
            for u in ETree.fromstring(r.content).findall("s:url", ns)]
    recent = sorted([(loc, lm) for loc, lm in rows if want(loc) and lm and lm >= since.isoformat()],
                    key=lambda x: x[1], reverse=True)[:max_pages]
    until = until or dt.date.today()
    cache = cache if cache is not None else {}
    out = []
    for loc, lm in recent:
        known = cache.get(loc)
        if known and known[0] == lm and known[1] and not (since.isoformat() <= known[1] <= until.isoformat()):
            continue  # already know it was published outside the window
        page = fetch_page_text(loc)
        time.sleep(pause)
        if not page:
            continue
        PAGE_CACHE[loc] = page
        ds = date_strings_full(page)
        pub = ds[0] if ds else None
        cache[loc] = [lm, pub.isoformat() if pub else None]
        if pub and since <= pub <= until:
            out.append((loc, page, pub))
    return out, len(recent)


def collect_backfill(since: dt.date, until: dt.date, skip_ids: set) -> tuple[list[dict], list[str]]:
    """Backfill sources (Tim, 2026-12-01): release notes, Product Insights / Company News / Cybersecurity Best Practices
    blogs and press releases. No ThreatLabz, no Trust portal."""
    out, log, seen_keys = [], [], set()
    gov = [0]

    def add(**kw):
        if not kw["date"] or not (since <= kw["date"] <= until):
            return
        if not sources.host_allowed(urlparse(kw["url"]).hostname or "", sources.ZSCALER_HOSTS):
            return
        if sources.is_gov(kw["title"], kw["url"]):
            gov[0] += 1
            return
        k, u = item_key(kw["url"], kw["title"]), norm_url(kw["url"])
        if k in skip_ids or u in skip_ids or k in seen_keys or u in seen_keys:
            return
        seen_keys.update((k, u))
        kw["key"] = k
        out.append(kw)

    for product, path, page in sources.RELEASE_NOTE_FEEDS:
        for y in sorted({since.year, until.year}):
            f, err = read_feed(f"{sources.HELP}/{path.format(year=y)}")
            if err:
                log.append(f"- {product} release notes {y}: not read ({err})")
                continue
            n = len(out)
            for e in f.entries:
                add(source="help", category="release-notes", product=product, title=clean_text(e.get("title", "")),
                    url=e.get("link", ""), date=deploy_date(e.get("link", "")) or entry_date(e),
                    feed_text=clean_text(e.get("description", "") or e.get("summary", "")),
                    summary_page=f"https://help.zscaler.com/{page.format(year=y)}")
            log.append(f"- {product} release notes {y}: {len(out) - n} in the window")

    def blog_section(loc):
        seg = urlparse(loc).path.strip("/").split("/")
        return seg[1] if len(seg) > 2 and seg[0] == "blogs" else ""

    # Blogs: each section's own feed (50 latest posts, with dates) first. Only when a section's feed doesn't reach back to
    # the window start are that section's older pages read one by one through the sitemap (slow: Cloudflare throttles).
    cache = load_json(page_dates_file(), {})
    for sec in sources.BACKFILL_BLOG_SECTIONS:
        n, f0 = len(out), len(FETCH_FAILED)
        f, err = read_feed(sources.BLOG_SECTION_FEED.format(section=sec))
        dates = [entry_date(e) for e in (f.entries if f else [])]
        oldest = min([d for d in dates if d], default=None)
        for e in (f.entries if f else []):
            add(source="blog", category=sources.BLOG_PATH_CATEGORY[sec], product="", title=clean_text(e.get("title", "")),
                url=e.get("link", ""), date=entry_date(e), feed_text=clean_text(e.get("description", "") or e.get("summary", "")), blog_section=sec)
        note = f"feed reaches back to {oldest:%B %d, %Y}" if oldest else f"feed not read ({err})"
        if oldest is None or oldest > since:
            gap_end = min(until, oldest - dt.timedelta(days=1)) if oldest else until
            pages, listed = sitemap_pages(since, lambda loc, sec=sec: blog_section(loc) == sec, sources.BACKFILL_MAX_PAGES, until=gap_end, cache=cache)
            for loc, page, pub in pages:
                add(source="blog", category=sources.BLOG_PATH_CATEGORY[sec], product="", title=PAGE_TITLE.get(loc) or press_title(page, loc),
                    url=loc, date=pub, feed_text=page[:1500], blog_section=sec)
            note += f"; older posts checked page by page ({listed} pages, {len(FETCH_FAILED) - f0} could not be read)"
        log.append(f"- Zscaler blog · {sec}: {len(out) - n} in the window ({note})")

    n, f0 = len(out), len(FETCH_FAILED)
    pages, listed = sitemap_pages(since, lambda loc: sources.PRESS_PATH in loc and not loc.rstrip("/").endswith("/featured"),
                                  sources.BACKFILL_MAX_PAGES, until=until, cache=cache)
    for loc, page, pub in pages:
        add(source="press", category="corporate", product="", title=PAGE_TITLE.get(loc) or press_title(page, loc), url=loc, date=pub,
            feed_text=page[:1500])
    log.append(f"- Press releases (zscaler.com/press): {len(out) - n} in the window ({listed} pages checked; {len(FETCH_FAILED) - f0} could not be read)")
    page_dates_file().parent.mkdir(parents=True, exist_ok=True)
    page_dates_file().write_text(json.dumps(cache, indent=0, sort_keys=True), encoding="utf-8")
    log.append(f"- GovCloud items ignored: {gov[0]}")
    if FETCH_FAILED:
        log.append(f"- ⚠️ {len(FETCH_FAILED)} zscaler.com pages could not be read, so items on them may be missing: "
                   + "; ".join(FETCH_FAILED[:10]) + (" …" if len(FETCH_FAILED) > 10 else ""))
    return out, log


# ----------------------------------------------------------------------------------------------
# Data Center tab: Zscaler's Trust portal, filtered to Tim's clouds and data centers (rules from Tim, 2026-12-01)
#   - his clouds: zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net (GovCloud ignored)
#   - New York III / IV: large downtime maintenance, big performance updates, anything that could affect customers
#   - Chicago, Chicago II, Washington DC, Washington DC IV, Boston I: only unplanned outages with customer impact or
#     large maintenance with downtime
#   - other data centers and regions: dropped
#   - closed posts (completed, resolved, cancelled) drop off at every run; open posts stay until Zscaler closes them
#   - security advisories go to "Security Trust Posts"; customer-impacting events get the "Customer impact" badge
# Code applies the cloud, location and open/closed rules; Claude judges impact and size from Zscaler's own wording.
# ----------------------------------------------------------------------------------------------
LOCATION_HINT = re.compile(r"\b(?:Datacenter|Data Center|Data center|data center|Service Location)\b|\([A-Z]{3}\d{0,2}\)")
OTHER_REGIONS = re.compile(r"\b(?:China|Shanghai|Beijing|India|Mumbai|Chennai|Hyderabad|Delhi|APAC|EMEA|Europe|EU|UK|London|"
                           r"Frankfurt|Paris|Japan|Tokyo|Osaka|Singapore|Sydney|Melbourne|Australia|Brazil|Sao Paulo|Mexico|"
                           r"Canada|Toronto|Dubai|Abu Dhabi|Korea|Seoul|Jakarta|Hong Kong|Taiwan|Africa|Johannesburg|"
                           r"Dallas|Atlanta|Miami|Denver|Los Angeles|San Jose|Seattle|Phoenix|Vancouver|Montreal)\b")
ACTIVE = {"Upcoming", "In Progress", "Investigating", "Identified", "Monitoring", "Postponed"}


def _rfc822(s: str | None) -> dt.datetime | None:
    from email.utils import parsedate_to_datetime
    try:
        return parsedate_to_datetime(s) if s else None
    except (TypeError, ValueError):
        return None


def trust_candidates(xml_bytes: bytes, now: dt.datetime) -> list[dict]:
    """Code rules: Tim's clouds, his data centers, open posts (advisories: last ADVISORY_DAYS days)."""
    import xml.etree.ElementTree as ETree
    root = ETree.fromstring(xml_bytes)
    mine = set(sources.MY_CLOUDS)
    out = []
    for it in root.findall("./channel/item"):
        title = re.sub(r"\s+", " ", it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        clouds = sources.clouds_in_title(title)
        link_cloud = urlparse(link).path.strip("/").split("/")[0] if link else ""
        hit = sorted(set(clouds or [link_cloud]) & mine, key=sources.MY_CLOUDS.index)
        if not hit or sources.is_gov(title):
            continue
        short = (title.rsplit(" - ", 1)[0] if clouds else title).strip()
        dc, tier = sources.datacenter_of(short)
        if not dc and (LOCATION_HINT.search(short) or OTHER_REGIONS.search(short)):
            continue  # a data center or region that isn't one of Tim's
        status = (it.findtext("Status") or "").strip() or None
        pub, start, end = _rfc822(it.findtext("pubDate")), _rfc822(it.findtext("startTime")), _rfc822(it.findtext("endTime"))
        if status is None:
            if (now - (pub or now)).days > sources.ADVISORY_DAYS:
                continue
        elif status not in ACTIVE:
            continue  # completed, resolved or cancelled: drops off
        elif end and (now - end).days > 2:
            continue  # the window ended days ago but the post was never closed out
        body = clean_text(html.unescape(it.findtext("description") or ""))
        summary = clean_text(it.findtext("summary") or "") or body
        if len(summary) > 300:
            summary = summary[:300].rsplit(" ", 1)[0].rstrip(",.;:") + "…"
        out.append({
            "id": (it.findtext("guid") or link).split(" ")[0], "title": short, "url": link,
            "category": (it.findtext("category") or "").strip() or "Advisory", "status": status,
            "start": start.isoformat() if start else None, "end": end.isoformat() if end else None,
            "published": pub.isoformat() if pub else None, "clouds": hit,
            "datacenter": dc, "tier": tier or "cloud", "newYork": tier == "primary",
            "impactText": clean_text(it.findtext("customerImpact") or "")[:400] or None,
            "summary": summary, "_body": body[:1500],
        })
    merged: dict[tuple, dict] = {}  # Zscaler often posts the same event once per cloud: show it once
    for x in out:
        k = (x["title"].lower(), x["start"])
        if k in merged:
            merged[k]["clouds"] = sorted(set(merged[k]["clouds"]) | set(x["clouds"]), key=sources.MY_CLOUDS.index)
        else:
            merged[k] = x
    return list(merged.values())


TRUST_SYSTEM = """You sort Zscaler Trust portal posts for the "Data Center Alerts and Updates" tab of a Zscaler Account Executive's news site. His customers use the clouds zscalertwo.net, zscalerthree.net, private.zscaler.com and zpatwo.net, and mainly the New York III and New York IV data centers. Use ONLY the post text given. For each post decide:
- include: apply these rules by the post's TIER:
  - tier "primary" (New York): include large maintenance with downtime or customer impact, big updates that improve performance or capacity (for example a service expansion or added capacity), IP address range additions, and anything that could affect customers. Leave out routine maintenance that Zscaler says has no customer impact and is not a performance or capacity improvement.
  - tier "secondary" (Chicago, Chicago II, Washington DC, Washington DC IV, Boston I): include ONLY unplanned outages or incidents with customer impact, or large planned maintenance with downtime. Leave out everything else, including expansions and no-impact maintenance.
  - tier "cloud" (not tied to one data center, affects the whole cloud): include incidents and advisories that could affect customers (for example admin portal, authentication, logging, scanning or connectivity problems, or a change customers must act on), IP address range additions, and Zscaler security advisories. Leave out no-impact maintenance.
- section: "security" for Zscaler security advisories about vulnerabilities or CVEs (how Zscaler is affected or protects customers); otherwise "event".
- customer_impact: true when Zscaler's text says customers may see downtime, disruption, degraded performance, errors or failures, or must take an action such as updating firewall allowlists for new IP ranges. False when Zscaler says no impact is expected, or the post is informational only.
- impact_note: when customer_impact is true, a short phrase taken from Zscaler's wording (under 15 words); otherwise "".
- reason: a few words."""

TRUST_SCHEMA = {
    "type": "object",
    "properties": {"decisions": {"type": "array", "items": {
        "type": "object",
        "properties": {
            "id": {"type": "string"}, "include": {"type": "boolean"}, "section": {"type": "string", "enum": ["event", "security"]},
            "customer_impact": {"type": "boolean"}, "impact_note": {"type": "string"}, "reason": {"type": "string"}},
        "required": ["id", "include", "section", "customer_impact", "impact_note", "reason"], "additionalProperties": False}}},
    "required": ["decisions"], "additionalProperties": False,
}

SECURITY_RE = re.compile(r"\bCVEs?\b|\bCVE-\d{4}-\d+|\bvulnerab|\bflaws?\b|\bexploit", re.I)


def short_note(t: str | None, n: int = 140) -> str:
    t = (t or "").strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",.;:") + "…"


def classify_trust(client, posts: list[dict], log: list[str]) -> list[dict]:
    """Claude applies the impact and size rules; if it can't run, a cautious code fallback keeps every open post."""
    decisions = {}
    if posts and client is not None:
        lines = [json.dumps({"id": p["id"], "tier": p["tier"], "datacenter": p["datacenter"], "category": p["category"], "status": p["status"],
                             "title": p["title"], "clouds": p["clouds"], "customer_impact_field": p["impactText"] or "",
                             "text": p["_body"][:1200]}, ensure_ascii=False) for p in posts]
        try:
            res = ask_json(client, "data_center_rules", TRUST_SYSTEM, "POSTS (one JSON object per line):\n" + "\n".join(lines), TRUST_SCHEMA)
            decisions = {d["id"]: d for d in res["decisions"]}
        except Exception as ex:
            log.append(f"- Data center rules: Claude step failed ({type(ex).__name__}); kept every open post for your review")
    kept = []
    for p in posts:
        d = decisions.get(p["id"])
        if d is None:  # fallback: keep, label from Zscaler's own impact field
            d = {"include": p["tier"] != "secondary" or bool(p["impactText"]), "section": "security" if SECURITY_RE.search(p["title"]) else "event",
                 "customer_impact": bool(p["impactText"]), "impact_note": short_note(p["impactText"]), "reason": "code fallback"}
        if not d["include"]:
            continue
        x = {k: v for k, v in p.items() if not k.startswith("_")}
        x.update({"section": d["section"], "customerImpact": bool(d["customer_impact"]), "impactNote": d["impact_note"] or None})
        kept.append(x)
    order = {"primary": 0, "cloud": 1, "secondary": 2}
    kept.sort(key=lambda x: (x["section"] != "event", not x["customerImpact"], order.get(x["tier"], 3), x["start"] or x["published"] or ""))
    return kept


def build_my_clouds(now: dt.datetime, log: list[str], client=None) -> dict:
    posts = []
    try:
        r = SESSION.get(sources.TRUST_ALL_FEED, timeout=60)
        r.raise_for_status()
        cands = trust_candidates(r.content, now)
        posts = classify_trust(client, cands, log)
        log.append(f"- Trust portal: {len(cands)} open posts for your clouds and data centers, {len(posts)} kept on the Data Center tab")
    except Exception as ex:  # the tab is useful but never blocks the run
        log.append(f"- Trust portal: not read ({type(ex).__name__})")
    releases = []
    for product, cloud, path, page in sources.CLOUD_RELEASE_FEEDS:
        f, err = read_feed(f"{sources.HELP}/{path.format(year=now.year)}")
        if err or not f.entries:
            releases.append({"product": product, "cloud": cloud, "lastDeployed": None, "items": 0, "url": None})
            continue
        dates = [d for d in (deploy_date(e.get("link", "")) or entry_date(e) for e in f.entries) if d]
        last = max(dates) if dates else None
        releases.append({"product": product, "cloud": cloud, "lastDeployed": last.isoformat() if last else None,
                         "items": sum(1 for d in dates if d == last),
                         "url": f"https://help.zscaler.com/{page.format(year=now.year)}?applicable_category={cloud}&deployment_date={last.isoformat()}" if last else None})
    return {"updated": now.isoformat(timespec="seconds"), "schema": 2, "clouds": list(sources.MY_CLOUDS),
            "datacenters": {"primary": ["New York III", "New York IV"],
                            "secondary": ["Chicago", "Chicago II", "Washington DC", "Washington DC IV", "Boston I"]},
            "releases": releases, "posts": posts}


def source_text(item: dict) -> str:
    """Full source text for writing and checking. Release notes: the feed entry is the release note itself."""
    if item["source"] == "help":
        txt = item["feed_text"]
    else:
        page = PAGE_CACHE.get(item["url"]) or fetch_page_text(item["url"])
        txt = page if len(page) > len(item.get("feed_text", "")) else item.get("feed_text", "")
        if page and item.get("feed_text") and item["feed_text"] not in page:
            txt = page + "\n\n[Feed description]\n" + item["feed_text"]
    return txt[:SOURCE_CHARS]


# ----------------------------------------------------------------------------------------------
# Prompts and schemas
# ----------------------------------------------------------------------------------------------
TRIAGE_SYSTEM = """You triage Zscaler's own published updates for "Zscaler News & Updates", a weekly briefing for a Zscaler Account Executive on the healthcare team. Readers: the AE, his SEs and teammates.

For each candidate decide:
- action "card": deserves its own card. Use for new capabilities or products, general availability, notable enhancements, security-relevant changes, deprecations or anything that requires customer action, ThreatLabz research, press releases, and earnings/M&A/leadership news.
- action "digest": a real but minor release-note item (small UI changes, minor fixes, routine version bumps). These roll into one "Other <product> updates" card listing Zscaler's own titles.
- Press releases can arrive from both ir.zscaler.com and zscaler.com/press: keep one ("card") and mark the other "skip" with reason "duplicate".
- action "skip": not news for this audience: anything that applies only to Zscaler GovCloud or FedRAMP environments (the customers are not on GovCloud), event or webinar promotions, opinion or thought-leadership posts with no product or company news, duplicates of another candidate. Zscaler posts that compare how vendors design or deliver their platforms (for example the "How SASE Vendors Design their Solution" series) are NOT skipped: they are "card" with competitive true.
Also decide:
- category: one of release-notes, announcements, threatlabz, corporate. Keep the given category unless clearly wrong (for example a press release announcing a ThreatLabz report is threatlabz; a press release launching a product is announcements).
- section: for release-notes and announcements, the Product Updates section it belongs in (see SECTIONS below). Place each item by what it is about, not only by which feed it came from: for example a DLP, CASB or SSPM feature listed in the ZIA release notes goes to DLP, and a Cloud Browser Isolation feature goes to Browser. Use "None" for corporate and threatlabz items.
- products: short product labels (ZIA, ZPA, ZDX, Client Connector, Zero Trust Branch, Zero Trust Cloud, Data Protection, DSPM, Risk360, Deception, AI Security, ThreatLabz, Agentic SOC, Exposure Management, Microsegmentation...). Empty list for company-level news.
- importance: 1 to 5. 5 = major news (acquisitions, major product launches or general availability, critical security research or responses); 4 = significant new capability or enhancement worth a highlight; 3 = solid, useful update; 2 = small but card-worthy; 1 = minor. Rate each item on its own merits. The site highlights the top 8 per week and keeps at most 25 cards per week, by importance.
- competitive: true ONLY when the source itself directly discusses competitors, compares vendors or their approaches, or positions Zscaler against named alternatives (for example legacy VPNs or firewalls as a product category). Do not mark something competitive just because it is a strong feature. Most items are false.
Use only the information provided. Do not invent facts. Keep "reason" to a few words.

SECTIONS:
""" + "\n".join(f"- {k}: {v}" for k, v in sources.SECTION_GUIDE.items())

TRIAGE_SCHEMA = {
    "type": "object",
    "properties": {
        "decisions": {"type": "array", "items": {
            "type": "object",
            "properties": {
                "key": {"type": "string"},
                "action": {"type": "string", "enum": ["card", "digest", "skip"]},
                "category": {"type": "string", "enum": CATEGORIES},
                "section": {"type": "string", "enum": sources.SECTIONS + ["None"]},
                "products": {"type": "array", "items": {"type": "string"}},
                "importance": {"type": "integer", "enum": [1, 2, 3, 4, 5]},
                "competitive": {"type": "boolean"},
                "reason": {"type": "string"},
            },
            "required": ["key", "action", "category", "section", "products", "importance", "competitive", "reason"],
            "additionalProperties": False}},
        "headline": {"type": "string", "description": "One short line naming the most important updates, under 90 characters."},
    },
    "required": ["decisions", "headline"],
    "additionalProperties": False,
}

WRITER_SYSTEM = """You write one card for "Zscaler News & Updates", a public site for a Zscaler Account Executive and his team. Accuracy is the top priority: readers repeat these cards to customers.

Hard rules:
1. Use ONLY the SOURCE TEXT and the METADATA provided. METADATA comes from Zscaler's own feed: you may state the product, date, clouds and source it gives. No outside knowledge, no assumptions, no embellishment. Do not credit Zscaler ThreatLabz (or any team or person) unless the source text or metadata names them.
2. Copy every number, version, CVE ID, product name, console path and limit exactly as the source writes it. Write dates out in words, for example "November 20, 2026", never as 2026-11-20.
3. summary: 1-2 plain-English sentences on what changed or what was announced.
4. bullets: 2-5 short technical bullets, each one fact the source states (what it does, where it is configured, requirements, availability stage, limits, dates). No marketing language. No healthcare claims unless the source makes them.
5. applies: ONE sentence beginning "Example:" describing a realistic way a customer might use or be affected by this. It is an illustration, not a fact: it must not introduce any new factual claim, statistic, customer name or availability statement.
6. competitive_line: only if COMPETITIVE is yes, otherwise "". One sentence on the competitive point the SOURCE ITSELF makes (how it compares vendors, approaches or alternatives). Do not name or describe any competitor the source does not name, and say nothing about a competitor beyond what the source states.
7. low_confidence: list any statement in your card you are not fully certain the source supports (empty list if none).
8. Never name customers. Never give financial or legal advice."""

WRITER_SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "bullets": {"type": "array", "items": {"type": "string"}},
        "applies": {"type": "string"},
        "competitive_line": {"type": "string"},
        "low_confidence": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["summary", "bullets", "applies", "competitive_line", "low_confidence"],
    "additionalProperties": False,
}

CHECK_SYSTEM = """You are an independent fact-checker. You did not write the card. Compare each statement in the CARD against the SOURCE TEXT and the METADATA. METADATA comes from Zscaler's own feed and is trusted: a product name, date, cloud list or source type that matches it is supported even if the page text does not repeat it. A statement is supported only if the source states it or it follows directly from what the source states, with every number, version, CVE ID, date, name and console path matching exactly. Anything that goes beyond the source is unsupported, even if you believe it is true.
- summary_supported: is the summary fully supported?
- bullets: one verdict per bullet, in order.
- applies_ok: true if the "applies" sentence is clearly an illustrative example and adds no new factual claim (numbers, availability, capabilities not in the source, customer names).
- competitive_supported: true if the competitive line is empty, or if every statement in it, including anything said about other vendors or approaches, is supported by the source.
Give a short reason for every false verdict."""

CHECK_SCHEMA = {
    "type": "object",
    "properties": {
        "summary_supported": {"type": "boolean"},
        "summary_issue": {"type": "string"},
        "bullets": {"type": "array", "items": {
            "type": "object",
            "properties": {"index": {"type": "integer"}, "supported": {"type": "boolean"}, "issue": {"type": "string"}},
            "required": ["index", "supported", "issue"], "additionalProperties": False}},
        "applies_ok": {"type": "boolean"},
        "applies_issue": {"type": "string"},
        "competitive_supported": {"type": "boolean"},
        "competitive_issue": {"type": "string"},
    },
    "required": ["summary_supported", "summary_issue", "bullets", "applies_ok", "applies_issue", "competitive_supported", "competitive_issue"],
    "additionalProperties": False,
}

# ----------------------------------------------------------------------------------------------
# Steps
# ----------------------------------------------------------------------------------------------
def triage(client, cands: list[dict], use_batch: bool = False) -> tuple[dict, str]:
    chunks = [cands[i:i + 60] for i in range(0, len(cands), 60)]

    def user_for(batch):
        lines = [json.dumps({"key": c["key"], "category": c["category"], "product": c["product"], "title": c["title"],
                             "date": c["date"].isoformat(), "url": c["url"], "excerpt": c["feed_text"][:700]}, ensure_ascii=False)
                 for c in batch]
        return "CANDIDATES (one JSON object per line):\n" + "\n".join(lines)

    if use_batch:
        res = batch_json(client, "triage", TRIAGE_SYSTEM, [(f"triage-{i}", user_for(b)) for i, b in enumerate(chunks)], TRIAGE_SCHEMA)
        results = [res[f"triage-{i}"] for i in range(len(chunks))]
    else:
        results = [ask_json(client, "triage", TRIAGE_SYSTEM, user_for(b), TRIAGE_SCHEMA) for b in chunks]
    decisions, headline = {}, ""
    for r in results:
        if isinstance(r, Exception):
            raise r
        for d in r["decisions"]:
            decisions[d["key"]] = d
        headline = headline or r.get("headline", "")
    return decisions, headline


SOURCE_KIND = {"help": "Zscaler release notes (help.zscaler.com)", "blog": "Zscaler blog (zscaler.com/blogs)",
               "press": "Zscaler press release (zscaler.com/press)",
               "ir": "Zscaler press release (ir.zscaler.com)", "trust": "Zscaler Trust portal service advisory (trust.zscaler.com)"}


def metadata(item: dict) -> str:
    """Facts that come from Zscaler's own feed rather than the page text. Trusted by the writer and the fact-checker."""
    lines = [f"Title: {item['title']}", f"Source type: {SOURCE_KIND.get(item['source'], item['source'])}",
             f"Source URL: {item['url']}", f"Published / deployed: {item['date'].isoformat()} ({item['date']:%B %d, %Y})"]
    if item.get("product"):
        lines.append(f"Zscaler feed: {item['product']} release notes (this item is a {item['product']} release note)")
    if item.get("blog_section"):
        lines.append(f"Blog section: {item['blog_section']}")
    if item.get("clouds"):
        lines.append("Clouds affected (from the advisory title): " + ", ".join(item["clouds"]))
    if item.get("section"):
        lines.append(f"Product section: {item['section']}")
    return "\n".join(lines)


def writer_prompt(item: dict, src: str) -> str:
    return (f"METADATA (from Zscaler's own feed; trusted):\n{metadata(item)}\n"
            f"CATEGORY: {item['category']}\nCOMPETITIVE: {'yes' if item.get('competitive') else 'no'}\n\n"
            f"SOURCE TEXT:\n<<<\n{src}\n>>>")


def write_card(client, item: dict, src: str) -> dict:
    return ask_json(client, "write_cards", WRITER_SYSTEM, writer_prompt(item, src), WRITER_SCHEMA)


def fact_check(client, card: dict, src: str, item: dict) -> dict:
    body = {"summary": card["summary"], "bullets": card["bullets"], "applies": card["applies"], "competitive_line": card["competitive_line"]}
    user = (f"CARD:\n{json.dumps(body, ensure_ascii=False, indent=1)}\n\nMETADATA (from Zscaler's own feed; trusted):\n{metadata(item)}\n\n"
            f"SOURCE TEXT:\n<<<\n{src}\n>>>")
    return ask_json(client, "fact_check", CHECK_SYSTEM, user, CHECK_SCHEMA)


# ----------------------------------------------------------------------------------------------
# Layer 1 checks (code, every card) and Layer 2 triggers
# ----------------------------------------------------------------------------------------------
MONTHS = "january february march april may june july august september october november december".split()
AVAIL_RE = re.compile(r"\b(generally available|general availability|\bGA\b|beta|limited availability|early access|preview|now available|"
                      r"included in|requires? (an? )?(additional )?licen[cs]e|licen[cs]e|SKU|pricing|price|available in|regions?)\b", re.I)


def norm(s: str) -> str:
    s = s.lower().replace("’", "'").replace("–", "-").replace("—", "-")
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)  # 3,882 -> 3882
    return re.sub(r"\s+", " ", s)


def tokens_to_check(text: str) -> list[str]:
    toks = set(re.findall(r"\bCVE-\d{4}-\d{3,}\b", text, re.I))
    toks |= set(re.findall(r"\b\d+(?:\.\d+){1,3}\b", text))                 # versions and decimals
    # whole numbers (2+ digits), but not pieces of a version (4.10.0.463, checked whole above) or of a name (Risk360, X25519, x86)
    toks |= set(re.findall(r"\b\d{1,3}(?:,\d{3})+\b|(?<![\w.])\d{2,}(?![\d]|\.\d)", text))
    return sorted(toks)


def date_strings(text: str) -> list[tuple[int, int]]:
    out = []
    for m in re.finditer(r"\b(" + "|".join(MONTHS) + r")\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})\b", text, re.I):
        out.append((MONTHS.index(m.group(1).lower()) + 1, int(m.group(2))))
    return out


def layer1(card_text: str, src: str, url: str) -> list[str]:
    problems = []
    if not sources.host_allowed(urlparse(url).hostname or "", sources.ZSCALER_HOSTS):
        problems.append("source link is not a Zscaler site")
    s = norm(src)
    for tok in tokens_to_check(card_text):
        t = norm(tok)
        if not re.search(r"(?<![\w.])" + re.escape(t) + r"(?![\w])", s):
            problems.append(f'"{tok}" not found on the source page')
    src_dates = set(date_strings(src))
    src_has = lambda mo, d: (mo, d) in src_dates or re.search(  # noqa: E731
        rf"\b{d}(st|nd|rd|th)?\s+{MONTHS[mo-1][:3]}|\b{MONTHS[mo-1][:3]}[a-z]*\.?\s+{d}(st|nd|rd|th)?\b", s)
    for mo, d in date_strings(card_text):
        if not src_has(mo, d):
            problems.append(f"date {MONTHS[mo-1].title()} {d} not found on the source page")
    return problems


def triggers(item: dict, card: dict, l1: list[str], check_all: bool) -> list[str]:
    t = []
    if check_all:
        t.append("fact-check everything was selected")
    if card.get("competitive_line"):
        t.append("competitive line")
    if item["category"] == "corporate":
        t.append("corporate news")
    if item["category"] == "threatlabz":
        t.append("ThreatLabz research")
    if AVAIL_RE.search(" ".join([card["summary"], *card["bullets"]])):
        t.append("availability, licensing or pricing language")
    if item.get("importance", 0) >= 4:
        t.append("high importance (likely highlight)")
    if l1:
        t.append("Layer 1 check failed")
    if card.get("low_confidence"):
        t.append("writer flagged low confidence")
    return t


# ----------------------------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------------------------
def load_json(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def card_text_for_check(card: dict) -> str:
    return " ".join([card["summary"], *card["bullets"], card.get("applies", ""), card.get("competitive_line", "")])


def week_of(d: dt.date) -> dt.date:
    """Sunday that starts the Sunday-to-Saturday week containing d."""
    return d - dt.timedelta(days=(d.weekday() + 1) % 7)


def is_digest(it: dict) -> bool:
    return bool(it.get("digest")) or ((it.get("check") or {}).get("note", "").startswith("Digest"))


def backfill_files() -> list[Path]:
    return sorted(NEWS.parent.glob("backfill-*.json"))


def all_existing_items(news: dict) -> list[dict]:
    items = list(news.get("items", []))
    for f in backfill_files():
        items += load_json(f, {"items": []}).get("items", [])
    return items


def apply_decisions(cands: list[dict], decisions: dict):
    cards_in, digests, skipped = [], [], []
    for c in cands:
        d = decisions.get(c["key"]) or {"action": "digest" if c["category"] == "release-notes" else "card", "category": c["category"],
                                       "section": None, "products": [c["product"]] if c["product"] else [], "importance": 2,
                                       "competitive": False, "reason": "not triaged"}
        c["category"] = d["category"] if d["category"] in CATEGORIES else c["category"]
        default_section = sources.FEED_SECTION.get(c["product"], "Other products") if c["product"] else "Other products"
        sec = d.get("section")
        c["section"] = (sec if sec in sources.SECTIONS else default_section) if c["category"] in ("release-notes", "announcements") else None
        c["products"] = d["products"] or ([c["product"]] if c["product"] else [])
        c["importance"] = int(d.get("importance") or 2)
        c["competitive"] = bool(d.get("competitive"))
        if d["action"] == "card":
            cards_in.append(c)
        elif d["action"] == "digest" and c["source"] == "help":
            digests.append(c)
        else:
            skipped.append((c, d.get("reason", "")))
    return cards_in, digests, skipped


def limit_per_week(cards_in: list[dict], digests: list[dict], skipped: list, existing: list[dict]) -> list[dict]:
    """At most MAX_CARDS_PER_WEEK full cards per Sunday-to-Saturday week, counting cards already published for that week.
    Most important first; release notes over the limit become digest lines, other items are skipped."""
    have: dict[dt.date, int] = {}
    for it in existing:
        if not is_digest(it) and it.get("published"):
            w = week_of(dt.date.fromisoformat(it["published"][:10]))
            have[w] = have.get(w, 0) + 1
    by_week: dict[dt.date, list[dict]] = {}
    for c in cards_in:
        by_week.setdefault(week_of(c["date"]), []).append(c)
    keep = []
    for w, cs in sorted(by_week.items()):
        cs.sort(key=lambda c: (-c["importance"], not c["competitive"], -c["date"].toordinal()))
        room = max(0, MAX_CARDS_PER_WEEK - have.get(w, 0))
        keep += cs[:room]
        for c in cs[room:]:
            if c["source"] == "help":
                digests.append(c)
            else:
                skipped.append((c, f"over the {MAX_CARDS_PER_WEEK}-card weekly limit (importance {c['importance']})"))
    return keep


def estimate_remaining(cards: list[dict], batch: bool, ai_check: bool) -> float:
    write = len(cards) * EST_WRITE_PER_CARD * (BATCH_DISCOUNT if batch else 1.0)
    if not ai_check:
        return write
    sure = sum(1 for c in cards if c["competitive"] or c["category"] in ("corporate", "threatlabz") or c["importance"] >= 4)
    return write + (sure + 0.3 * (len(cards) - sure)) * EST_CHECK_PER_CARD


def make_item(c: dict, card: dict, status: str, notes: list[str], run_id: str, now: dt.datetime, backfill: bool) -> dict:
    item = {
        "id": c["key"], "runId": run_id, "category": c["category"], "section": c["section"], "products": c["products"], "title": c["title"],
        "url": c["url"], "sourceName": urlparse(c["url"]).hostname.replace("www.", ""), "published": c["date"].isoformat(),
        "added": now.isoformat(timespec="seconds"), "highlight": False, "importance": c["importance"], "summary": card["summary"],
        "clouds": c.get("clouds") or None,
        "bullets": card["bullets"], "applies": card["applies"] or None,
        "competitive": {"line": card["competitive_line"], "sourceUrl": None} if card["competitive_line"] else None,
        "check": {"status": status, "note": ("Fact-checked. " + " ".join(notes)) if status == "verified" else "Every number, version and date found on the source page."},
    }
    if backfill:
        item["backfill"] = True
    return item


def write_cards_all(client, cards: list[dict], run_id: str, now: dt.datetime, *, batch: bool, ai_check: bool, check_all: bool = False,
                    backfill: bool = False):
    """Write every card, then check it. Weekly: Layer 1 code check + AI fact-check on triggers.
    Backfill (Tim, 2026-12-01): Layer 1 code check only; a card that fails it is held for Tim instead of published."""
    new_items, flagged, rows = [], [], []
    srcs = {}
    for c in cards:
        src = source_text(c)
        if len(src) < (30 if c["source"] == "help" else 80):  # a release note can be one short sentence; pages can't
            flagged.append((c, "Source text could not be read, so the card could not be written safely."))
        else:
            srcs[c["key"]] = src
    todo = [c for c in cards if c["key"] in srcs]
    if batch:
        written = batch_json(client, "write_cards", WRITER_SYSTEM, [(c["key"], writer_prompt(c, srcs[c["key"]])) for c in todo], WRITER_SCHEMA)
    else:
        written = {}
        for c in todo:
            try:
                written[c["key"]] = write_card(client, c, srcs[c["key"]])
            except Exception as ex:  # keep the run going; report the problem
                written[c["key"]] = ex
    for c in todo:
        card, src = written.get(c["key"]), srcs[c["key"]]
        if isinstance(card, Refused):
            flagged.append((c, "Claude declined to write this card (safety classifier)."))
            continue
        if isinstance(card, Exception) or card is None:
            flagged.append((c, f"Card could not be written: {type(card).__name__}: {card}"))
            continue
        if not c["competitive"]:
            card["competitive_line"] = ""
        l1 = layer1(card_text_for_check(card), metadata(c) + "\n" + src, c["url"])
        trig = triggers(c, card, l1, check_all) if ai_check else []
        status, notes = "auto", []
        if not ai_check and l1:
            flagged.append((c, "Layer 1 check: " + "; ".join(l1)))
            continue
        if trig:
            try:
                v = fact_check(client, card, src, c)
            except Refused:
                flagged.append((c, "The fact-checker declined this card (safety classifier)."))
                continue
            except Exception as ex:
                flagged.append((c, f"Fact-check could not run: {type(ex).__name__}: {ex}"))
                continue
            if not v["summary_supported"]:
                flagged.append((c, "Summary not supported by the source: " + v["summary_issue"]))
                continue
            bad = {b["index"] for b in v["bullets"] if not b["supported"]}
            if bad:
                notes.append(f"removed {len(bad)} unsupported bullet(s): " + "; ".join(b["issue"] for b in v["bullets"] if not b["supported"]))
                card["bullets"] = [b for i, b in enumerate(card["bullets"]) if i not in bad]
            if not v["applies_ok"]:
                notes.append("removed the example sentence: " + v["applies_issue"])
                card["applies"] = ""
            if card["competitive_line"] and not v["competitive_supported"]:
                notes.append("removed the competitive line: " + v["competitive_issue"])
                card["competitive_line"] = ""
            if not card["bullets"]:
                flagged.append((c, "No bullet survived the fact-check."))
                continue
            status = "verified"
        item = make_item(c, card, status, notes, run_id, now, backfill)
        new_items.append(item)
        rows.append((item, trig, l1, notes, card.get("low_confidence") or []))
    return new_items, flagged, rows


def make_digests(digests: list[dict], run_id: str, now: dt.datetime, backfill: bool = False) -> list[dict]:
    """One "Other <section> updates" card per section per week, from Zscaler's own release-note titles (no AI text)."""
    groups: dict[tuple, list[dict]] = {}
    for c in digests:
        groups.setdefault((week_of(c["date"]), c["section"] or "Other products"), []).append(c)
    out = []
    order = lambda kv: (kv[0][0], sources.SECTIONS.index(kv[0][1]) if kv[0][1] in sources.SECTIONS else 99)  # noqa: E731
    for (wk, section), items in sorted(groups.items(), key=order):
        items.sort(key=lambda x: x["date"])
        first, last = items[0]["date"], items[-1]["date"]
        when = f"{first:%B %d, %Y}" if first == last else f"{first:%B %d} to {last:%B %d, %Y}"
        it = {
            "id": item_key(items[-1].get("summary_page") or items[-1]["url"], section + wk.isoformat() + run_id), "runId": run_id,
            "category": "release-notes", "section": section, "products": sorted({i["product"] for i in items if i["product"]}),
            "title": f"Other {section} updates · {when}", "url": items[-1].get("summary_page") or items[-1]["url"],
            "sourceName": "help.zscaler.com", "published": last.isoformat(), "added": now.isoformat(timespec="seconds"),
            "highlight": False, "digest": True,
            "summary": f"{len(items)} more {section} update{'s' if len(items) != 1 else ''} published {when}. Titles are Zscaler's own.",
            "bullets": [i["title"] + (f" ({i['product']})" if len({x['product'] for x in items}) > 1 else "") for i in items],
            "applies": None, "competitive": None,
            "check": {"status": "auto", "note": "Digest of Zscaler's own release-note titles."},
        }
        if backfill:
            it["backfill"] = True
        out.append(it)
    return out


def assign_highlights(new_items: list[dict], existing: list[dict]) -> None:
    """Top HIGHLIGHTS_PER_WEEK cards per Sunday-to-Saturday week, by importance (counting highlights already published)."""
    have: dict[dt.date, int] = {}
    for it in existing:
        if it.get("highlight") and it.get("published"):
            w = week_of(dt.date.fromisoformat(it["published"][:10]))
            have[w] = have.get(w, 0) + 1
    by_week: dict[dt.date, list[dict]] = {}
    for it in new_items:
        if not is_digest(it):
            by_week.setdefault(week_of(dt.date.fromisoformat(it["published"][:10])), []).append(it)
    for w, its in by_week.items():
        its.sort(key=lambda it: (-(it.get("importance") or 0), -dt.date.fromisoformat(it["published"][:10]).toordinal()))
        for it in its[:max(0, HIGHLIGHTS_PER_WEEK - have.get(w, 0))]:
            it["highlight"] = True


def report_cards(rows, skipped, coverage) -> list[str]:
    out = ["## Cards in this update", ""]
    for item, trig, l1, notes, low in rows:
        mark = "✅" if item["check"]["status"] == "verified" else "⚪"
        badge = (" · ⭐ highlight" if item["highlight"] else "") + (" · 🟣 competitive (from the source)" if item["competitive"] else "")
        out += [f"### {mark} {item['title']}",
                f"{item['category']} · {', '.join(item['products']) or 'company'} · {item['published']} · importance {item.get('importance', '-')}{badge} · [source]({item['url']})", "",
                item["summary"], "", *[f"- {b}" for b in item["bullets"]]]
        if item["applies"]:
            out += ["", f"*How does this apply:* {item['applies']}"]
        if item["competitive"]:
            out += ["", f"*Competitive:* {item['competitive']['line']}"]
        out += ["", f"<sub>Check: {'fact-checked because ' + ', '.join(trig) if trig else 'Layer 1 code check'}"
                + (f" · Layer 1 notes: {'; '.join(l1)}" if l1 else "") + (f" · Changes: {' '.join(notes)}" if notes else "")
                + (f" · Writer was unsure about: {'; '.join(low)}" if low else "") + "</sub>", ""]
    if skipped:
        out += ["<details><summary>Skipped items</summary>", ""] + [f"- {c['title']} · {r} · [source]({c['url']})" for c, r in skipped] + ["", "</details>", ""]
    out += ["<details><summary>Source coverage</summary>", "", *coverage, "", "</details>", "",
            "<details><summary>Cost by step (estimate)</summary>", ""]
    out += [f"- {k}: ${v:.2f}" for k, v in USAGE.by_step.items()]
    out += [f"- API calls: {USAGE.t['calls']}", "", "</details>"]
    return out


def report_held(flagged) -> list[str]:
    if not flagged:
        return []
    return (["## ⚠️ Held for your decision (not in this update)", ""]
            + [f"- **{c['title']}** ({c['date']:%b %d}) · {why} · [source]({c['url']})" for c, why in flagged]
            + ["", "Held items are saved with this run's files in `runs/`. Ask Claude to add any you want after you've checked them.", ""])


def report_clouds(mc: dict) -> list[str]:
    out = ["## Data Center tab", ""]
    for r in mc["releases"]:
        out.append(f"- {r['product']} on {r['cloud']}: latest release deployed {r['lastDeployed'] or 'not read'}")
    ev = [p for p in mc["posts"] if p["section"] == "event"]
    sec = [p for p in mc["posts"] if p["section"] == "security"]
    out += ["", f"**Events that matter ({len(ev)})**", ""]
    out += [f"- {'🟠 **Customer impact** · ' if p['customerImpact'] else ''}**{p['status'] or p['category']}** · {p['title']}"
            f"{' · ' + p['datacenter'] if p['datacenter'] else ''} · {', '.join(p['clouds'])} · [Trust post]({p['url']})" for p in ev] or ["- None open right now."]
    out += ["", f"**Security Trust Posts ({len(sec)})**", ""]
    out += [f"- {p['title']} · {', '.join(p['clouds'])} · [Trust post]({p['url']})" for p in sec] or ["- None in the last 30 days."]
    return out + [""]


def save_held(held: dict, flagged, run_id: str) -> None:
    for c, why in flagged:
        held["items"].insert(0, {"runId": run_id, "title": c["title"], "url": c["url"], "published": c["date"].isoformat(), "category": c["category"], "reason": why})
    held["items"] = held["items"][:300]
    HELD.write_text(json.dumps(held, ensure_ascii=False, indent=1), encoding="utf-8")


def cand_to_json(c: dict) -> dict:
    return {k: (v.isoformat() if isinstance(v, dt.date) else v) for k, v in c.items()}


def cand_from_json(c: dict) -> dict:
    c = dict(c)
    c["date"] = dt.date.fromisoformat(c["date"])
    return c


# ----------------------------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fact-check-all", action="store_true")
    ap.add_argument("--lookback-days", type=int, default=0, help="override the window start (default: since the last run, or 14 days on the first run)")
    ap.add_argument("--approve-cost", action="store_true", help="write the cards even if the estimate is above the cost cap")
    ap.add_argument("--cost-cap", type=float, default=COST_CAP)
    ap.add_argument("--data-center-only", action="store_true", help="only rebuild the Data Center tab")
    ap.add_argument("--backfill", nargs=2, metavar=("START", "END"), help="backfill a past window (YYYY-MM-DD YYYY-MM-DD)")
    ap.add_argument("--stage", choices=["estimate", "write"], default="estimate", help="backfill stage")
    ap.add_argument("--name", default="", help="backfill name, e.g. 2026-09")
    args = ap.parse_args()
    RUNS.mkdir(exist_ok=True)
    if args.backfill:
        return backfill_main(args)
    return weekly_main(args)


def weekly_main(args) -> int:
    state = load_json(STATE, {"lastWindowEnd": None, "seen": {}})
    news = load_json(NEWS, {"schema": 1, "updated": None, "latestRun": None, "items": []})
    held = load_json(HELD, {"items": []})

    now = dt.datetime.now(dt.timezone.utc)
    until = now.date()
    if args.lookback_days:
        since = until - dt.timedelta(days=args.lookback_days)
    elif state.get("lastWindowEnd"):
        since = dt.date.fromisoformat(state["lastWindowEnd"]) - dt.timedelta(days=2)  # small overlap; seen-list prevents repeats
    else:
        since = until - dt.timedelta(days=14)
    run_id = now.strftime("%Y-%m-%d-%H%M")
    client = make_client()

    report = [f"# Zscaler News refresh · {now.astimezone(ET).strftime('%b %d, %Y')}", ""]
    coverage: list[str] = []
    my_clouds = build_my_clouds(now, coverage, client)
    news["myClouds"] = my_clouds

    if args.data_center_only:
        news["updated"] = now.isoformat(timespec="seconds")
        NEWS.write_text(json.dumps(news, ensure_ascii=False, indent=1), encoding="utf-8")
        report += ["Data Center tab rebuilt with the current rules. No new cards in this update.", "", *report_clouds(my_clouds),
                   "<details><summary>Source coverage</summary>", "", *coverage, "", "</details>", "", f"Estimated cost: ${USAGE.total():.2f}"]
        (RUNS / "last-report.md").write_text("\n".join(report), encoding="utf-8")
        print(f"DATA_CENTER_ONLY COST=${USAGE.total():.2f}")
        return 0

    print(f"Window {since} to {until}")
    cands, cov = collect(since, until, state["seen"])
    coverage = cov + coverage
    print(f"{len(cands)} new candidates")
    report += [f"Window: **{since:%b %d} to {until:%b %d, %Y}** · Model: Claude Opus 5.5 (effort: {EFFORT}) · Run `{run_id}`", ""]

    if not cands:
        news["updated"] = now.isoformat(timespec="seconds")
        NEWS.write_text(json.dumps(news, ensure_ascii=False, indent=1), encoding="utf-8")
        report += ["No new items from Zscaler's sources in this window, so no new cards. The Data Center tab was refreshed.", "",
                   *report_clouds(my_clouds), "<details><summary>Source coverage</summary>", "", *coverage, "", "</details>"]
        (RUNS / "last-report.md").write_text("\n".join(report), encoding="utf-8")
        state["lastWindowEnd"] = until.isoformat()
        STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")
        print("CARDS=0 CALLOUT_ONLY")
        return 0

    decisions, headline = triage(client, cands)
    cards_in, digests, skipped = apply_decisions(cands, decisions)
    existing = all_existing_items(news)
    cards_in = limit_per_week(cards_in, digests, skipped, existing)

    estimate = USAGE.total() + estimate_remaining(cards_in, batch=False, ai_check=True)
    if estimate > args.cost_cap and not args.approve_cost:
        report += ["## ⏸️ Approval needed before writing",
                   "", f"This week's run would write **{len(cards_in)} cards** (plus {len(digests)} release-note digest lines), "
                   f"estimated at **${estimate:.2f}**, which is over your **${args.cost_cap:.2f}** cap. Nothing has been written or published.", "",
                   "To approve: Actions → **Weekly refresh** → **Run workflow** → tick **Approve this week's cost estimate** → Run.",
                   "To skip this week: close this issue.", "", "### Cards it would write", ""]
        report += [f"- {c['title']} · {c['category']} · importance {c['importance']} · {c['date']:%b %d}" for c in cards_in]
        report += ["", "<details><summary>Source coverage</summary>", "", *coverage, "", "</details>"]
        (RUNS / "last-report.md").write_text("\n".join(report), encoding="utf-8")
        print(f"NEEDS_APPROVAL ESTIMATE=${estimate:.2f} CAP=${args.cost_cap:.2f}")
        return 3

    new_items, flagged, rows = write_cards_all(client, cards_in, run_id, now, batch=False, ai_check=True, check_all=args.fact_check_all)
    assign_highlights(new_items, existing)
    new_items += make_digests(digests, run_id, now)

    news["items"] = new_items + [i for i in news.get("items", []) if i.get("id") not in {n["id"] for n in new_items}]
    news["updated"] = now.isoformat(timespec="seconds")
    news["latestRun"] = {"id": run_id, "windowStart": since.isoformat(), "windowEnd": until.isoformat(), "headline": headline}
    NEWS.write_text(json.dumps(news, ensure_ascii=False, indent=1), encoding="utf-8")
    save_held(held, flagged, run_id)

    for c in cands:
        state["seen"][c["key"]] = until.isoformat()
    cutoff = (until - dt.timedelta(days=180)).isoformat()
    state["seen"] = {k: v for k, v in state["seen"].items() if v >= cutoff}
    state["lastWindowEnd"] = until.isoformat()
    STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")

    n_ver = sum(1 for r in rows if r[0]["check"]["status"] == "verified")
    n_dig = sum(1 for i in new_items if i.get("digest"))
    report += [f"**Headline:** {headline}", "",
               "| Cards | ⭐ Highlights | ✅ Verified | ⚪ Auto-checked | 📋 Digests | ⚠️ Held | Skipped | Est. cost |",
               "|---|---|---|---|---|---|---|---|",
               f"| {len(rows)} | {sum(1 for r in rows if r[0]['highlight'])} | {n_ver} | {len(rows) - n_ver} | {n_dig} | {len(flagged)} | {len(skipped)} | ${USAGE.total():.2f} |", "",
               "**To publish:** review below, then **Merge** this pull request. To reject everything, close it without merging.", ""]
    report += report_clouds(my_clouds) + report_held(flagged) + report_cards(rows, skipped, coverage)
    (RUNS / "last-report.md").write_text("\n".join(report), encoding="utf-8")
    (RUNS / f"{run_id}.md").write_text("\n".join(report), encoding="utf-8")
    print(f"CARDS={len(rows)} DIGESTS={n_dig} HELD={len(flagged)} COST=${USAGE.total():.2f}")
    return 0


def backfill_main(args) -> int:
    """Two stages (Tim, 2026-12-01). estimate: collect + triage (Batch API), save a plan and a cost estimate for approval.
    write: write the planned cards (Batch API, Layer 1 code check only) into site/data/backfill-<name>.json."""
    since, until = (dt.date.fromisoformat(x) for x in args.backfill)
    name = args.name or f"{since:%Y-%m}"
    bdir = RUNS / "backfill"
    bdir.mkdir(exist_ok=True)
    plan_path, report_path, out_path = bdir / f"{name}-plan.json", bdir / f"{name}-report.md", NEWS.parent / f"backfill-{name}.json"
    now = dt.datetime.now(dt.timezone.utc)
    run_id = f"backfill-{name}"
    news = load_json(NEWS, {"items": []})
    existing = all_existing_items(news)
    client = make_client()

    if args.stage == "estimate":
        skip = {i["id"] for i in existing} | {norm_url(i["url"]) for i in existing if not is_digest(i)}
        cands, coverage = collect_backfill(since, until, skip)
        print(f"{len(cands)} candidates from {since} to {until}")
        decisions, headlines = triage(client, cands, use_batch=True) if cands else ({}, "")
        cards_in, digests, skipped = apply_decisions(cands, decisions)
        cards_in = limit_per_week(cards_in, digests, skipped, [i for i in existing if since.isoformat() <= (i.get("published") or "")[:10] <= until.isoformat()])
        triage_cost = USAGE.total()
        estimate = estimate_remaining(cards_in, batch=True, ai_check=False)
        weeks = sorted({week_of(c["date"]) for c in cards_in} | {week_of(c["date"]) for c in digests})
        plan = {"name": name, "since": since.isoformat(), "until": until.isoformat(), "created": now.isoformat(timespec="seconds"),
                "triageCost": round(triage_cost, 2), "estimate": round(estimate, 2),
                "cards": [cand_to_json(c) for c in cards_in], "digests": [cand_to_json(c) for c in digests],
                "skipped": [[cand_to_json(c), r] for c, r in skipped], "coverage": coverage}
        plan_path.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
        rep = [f"# Backfill estimate · {since:%B %d} to {until:%B %d, %Y}", "",
               f"**Step 1 of 2.** Nothing has been written yet. Collecting and sorting cost **${triage_cost:.2f}** (Batch API).", "",
               "| Weeks | Cards to write | Release-note digest lines | Skipped | Estimated cost to write |", "|---|---|---|---|---|",
               f"| {len(weeks)} | {len(cards_in)} | {len(digests)} | {len(skipped)} | **${estimate:.2f}** |", "",
               "**To approve:** Actions → **Backfill** → **Run workflow** → pick the same month and **write** → Run. "
               "The cards are then added to this pull request for your review. To cancel, close this pull request.", "",
               "## Cards it would write, by week", ""]
        for w in weeks:
            cs = sorted([c for c in cards_in if week_of(c["date"]) == w], key=lambda c: -c["importance"])
            rep += [f"### Week of {w:%B %d, %Y} · {len(cs)} cards · {sum(1 for c in digests if week_of(c['date']) == w)} digest lines", ""]
            rep += [f"- {c['title']} · {c['category']}{' · ' + c['section'] if c['section'] else ''} · importance {c['importance']}"
                    f"{' · competitive' if c['competitive'] else ''} · {c['date']:%b %d}" for c in cs] + [""]
        rep += ["<details><summary>Skipped items</summary>", ""] + [f"- {c['title']} · {r} · [source]({c['url']})" for c, r in skipped] + ["", "</details>", "",
                "<details><summary>Source coverage</summary>", "", *coverage, "", "</details>"]
        report_path.write_text("\n".join(rep), encoding="utf-8")
        print(f"BACKFILL_ESTIMATE CARDS={len(cards_in)} DIGESTS={len(digests)} TRIAGE=${triage_cost:.2f} ESTIMATE=${estimate:.2f}")
        return 0

    plan = load_json(plan_path, None)
    if not plan:
        print(f"No plan at {plan_path}: run the estimate stage first.")
        return 2
    cards_in = [cand_from_json(c) for c in plan["cards"]]
    digests = [cand_from_json(c) for c in plan["digests"]]
    skipped = [(cand_from_json(c), r) for c, r in plan["skipped"]]
    new_items, flagged, rows = write_cards_all(client, cards_in, run_id, now, batch=True, ai_check=False, backfill=True)
    assign_highlights(new_items, existing)
    new_items += make_digests(digests, run_id, now, backfill=True)
    new_items.sort(key=lambda i: i["published"], reverse=True)
    out_path.write_text(json.dumps({"schema": 1, "name": name, "windowStart": plan["since"], "windowEnd": plan["until"],
                                    "generated": now.isoformat(timespec="seconds"), "items": new_items}, ensure_ascii=False, indent=1), encoding="utf-8")
    held_path = bdir / f"{name}-held.json"  # kept apart from runs/held.json so backfill and weekly pull requests never conflict
    held_path.write_text(json.dumps({"items": [{"runId": run_id, "title": c["title"], "url": c["url"], "published": c["date"].isoformat(),
                                                "category": c["category"], "reason": why} for c, why in flagged]}, ensure_ascii=False, indent=1), encoding="utf-8")
    total = plan.get("triageCost", 0) + USAGE.total()
    rep = [f"# Backfill · {dt.date.fromisoformat(plan['since']):%B %d} to {dt.date.fromisoformat(plan['until']):%B %d, %Y}", "",
           "**Step 2 of 2: cards written.** Review below, then **Merge** to publish. Backfilled cards show their dates and never show as \"new\". No email is sent.", "",
           "| Cards | ⭐ Highlights | 📋 Digests | ⚠️ Held | Skipped | Cost (collect + write) |", "|---|---|---|---|---|---|",
           f"| {len(rows)} | {sum(1 for r in rows if r[0]['highlight'])} | {sum(1 for i in new_items if i.get('digest'))} | {len(flagged)} | {len(skipped)} | ${total:.2f} |", "",
           "Highlights are saved for every week, but the site only shows highlights from the latest 4 weeks.", ""]
    rep += report_held(flagged) + report_cards(rows, skipped, plan["coverage"])
    report_path.write_text("\n".join(rep), encoding="utf-8")
    print(f"BACKFILL_WRITTEN CARDS={len(rows)} HELD={len(flagged)} COST=${total:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
