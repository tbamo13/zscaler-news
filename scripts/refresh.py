"""Weekly refresh for Zscaler News & Updates.

Pipeline (one run):
  1. Collect new items from Zscaler's own feeds (release notes, blogs, press releases, trust advisories).
  2. Triage with Claude: which items get a full card, which roll into a per-product digest, which are skipped.
  3. For competitive candidates, research Palo Alto's own site (web search limited to paloaltonetworks.com).
  4. Write each card with Claude from the full source text only.
  5. Layer 1 checks in code on every card (links, dates, every number/version/CVE found on the source page).
  6. Layer 2 AI fact-check, in a separate fresh request, when a trigger applies (see TRIGGERS below).
  7. Write site/data/news.json (approved cards), runs/held.json (flagged), runs/<date>.md (report for the
     pull request) and runs/state.json (what has been seen). The workflow opens a pull request for Tim.

Model: Claude Opus 5.5 at high effort for triage, writing, research and fact-checking (Tim's choice, 2026-11-30).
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
MAX_CARDS = 30
MAX_HIGHLIGHTS = 6
SOURCE_CHARS = 24000
UA = "Mozilla/5.0 (compatible; ZscalerNewsBot/1.0; +https://news.timzscaler.com)"
ET = dt.timezone(dt.timedelta(hours=-5))  # labels only; GitHub runs the schedule in America/New_York

CATEGORIES = ["release-notes", "announcements", "threatlabz", "corporate", "advisories"]

# ----------------------------------------------------------------------------------------------
# Usage + cost tracking
# ----------------------------------------------------------------------------------------------
class Usage:
    def __init__(self):
        self.t = {"in": 0, "out": 0, "cache_write": 0, "cache_read": 0, "search": 0, "calls": 0}
        self.by_step: dict[str, float] = {}

    def add(self, step: str, u) -> None:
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
        self.by_step[step] = self.by_step.get(step, 0.0) + self.cost(d)

    @staticmethod
    def cost(d) -> float:
        return (d["in"] * PRICES["in"] + d["out"] * PRICES["out"] + d["cache_write"] * PRICES["cache_write"]
                + d["cache_read"] * PRICES["cache_read"]) / 1e6 + d["search"] * PRICES["search"]

    def total(self) -> float:
        return self.cost(self.t)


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


def fetch_page_text(url: str) -> str:
    try:
        r = SESSION.get(url, timeout=40)
        if r.status_code != 200 or "html" not in r.headers.get("content-type", ""):
            return ""
        soup = BeautifulSoup(r.text, "html.parser")
        for t in soup(["script", "style", "noscript", "svg", "nav", "header", "footer", "form", "aside"]):
            t.decompose()
        main = soup.find("article") or soup.find("main") or soup.body or soup
        return clean_text(str(main))[:SOURCE_CHARS * 2]
    except requests.RequestException:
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


def item_key(url: str, title: str) -> str:
    return hashlib.sha1((url.strip() + "|" + title.strip()).encode()).hexdigest()[:16]


def read_feed(url: str):
    try:
        r = SESSION.get(url, timeout=60)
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
            cat = sources.BLOG_PATH_CATEGORY.get(seg[1] if len(seg) > 1 else "", sources.BLOG_DEFAULT_CATEGORY)
            add(source="blog", category=cat, product="", title=clean_text(e.get("title", "")), url=link, date=entry_date(e),
                feed_text=clean_text(e.get("description", "") or e.get("summary", "")), blog_section=seg[1] if len(seg) > 1 else "")
        log.append(f"- Zscaler blogs: {len(out) - n0} new")

    # press releases from zscaler.com (sitemap -> each page's own publish date)
    n0 = len(out)
    try:
        import xml.etree.ElementTree as ETree
        r = SESSION.get(sources.SITEMAP, timeout=60)
        r.raise_for_status()
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        rows = [(u.findtext("s:loc", namespaces=ns) or "", (u.findtext("s:lastmod", namespaces=ns) or "")[:10])
                for u in ETree.fromstring(r.content).findall("s:url", ns)]
        recent = sorted([(loc, lm) for loc, lm in rows if sources.PRESS_PATH in loc and not loc.rstrip("/").endswith("/featured")
                         and lm and lm >= since.isoformat()], key=lambda x: x[1], reverse=True)[:sources.PRESS_MAX_PAGES]
        for loc, _ in recent:
            page = fetch_page_text(loc)
            if not page:
                continue
            ds = date_strings_full(page)
            pub = ds[0] if ds else None
            PAGE_CACHE[loc] = page
            add(source="press", category="corporate", product="", title=press_title(page, loc), url=loc, date=pub,
                feed_text=page[:1500])
        log.append(f"- Press releases (zscaler.com/press): {len(out) - n0} new ({len(recent)} recently edited pages checked)")
    except Exception as ex:
        log.append(f"- Press releases (zscaler.com/press): not read ({type(ex).__name__})")

    for name, url, cat, src in (("Press releases (ir.zscaler.com)", sources.IR_FEED, "corporate", "ir"),
                                ("Trust advisories", sources.TRUST_FEED, "advisories", "trust")):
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


# ----------------------------------------------------------------------------------------------
# "Your clouds & New York data centers" callout: plain code, straight from Zscaler's Trust feed
# ----------------------------------------------------------------------------------------------
DC_RE = re.compile(r"([A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+)*(?: [IVX]+)?) \(([A-Z]{3}\d{0,2})\)|"
                   r"([A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+)*(?: [IVX]+)?) (?:Datacenter|Data Center|Data center)")
LOCATION_HINT = re.compile(r"\b(?:Datacenter|Data Center|Data center|Service Location)\b|\([A-Z]{3}\d{0,2}\)|- [A-Z]{3}\d?$")
# regions where Tim's NYC customers have no traffic; posts about them are dropped from the callout
OTHER_REGIONS = re.compile(r"\b(?:China|Shanghai|Beijing|India|Mumbai|Chennai|Hyderabad|Delhi|APAC|EMEA|Europe|EU|UK|London|"
                           r"Frankfurt|Paris|Japan|Tokyo|Osaka|Singapore|Sydney|Melbourne|Australia|Brazil|Sao Paulo|Mexico|"
                           r"Canada|Toronto|Dubai|Abu Dhabi|Korea|Seoul|Jakarta|Hong Kong|Taiwan|Africa|Johannesburg)\b")
ACTIVE = {"Upcoming", "In Progress", "Investigating", "Identified", "Monitoring", "Postponed"}


def _rfc822(s: str | None) -> dt.datetime | None:
    from email.utils import parsedate_to_datetime
    try:
        return parsedate_to_datetime(s) if s else None
    except (TypeError, ValueError):
        return None


def parse_trust(xml_bytes: bytes, now: dt.datetime) -> list[dict]:
    import xml.etree.ElementTree as ETree
    root = ETree.fromstring(xml_bytes)
    mine, ny_re = set(sources.MY_CLOUDS), re.compile("|".join(sources.MY_DATACENTER_PATTERNS))
    out = []
    for it in root.findall("./channel/item"):
        title = re.sub(r"\s+", " ", it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        clouds = sources.clouds_in_title(title)
        link_cloud = urlparse(link).path.strip("/").split("/")[0] if link else ""
        hit = sorted(set(clouds or [link_cloud]) & mine, key=sources.MY_CLOUDS.index)
        if not hit or sources.is_gov(title):
            continue
        body = clean_text(html.unescape(it.findtext("description") or ""))
        short = (title.rsplit(" - ", 1)[0] if clouds else title).strip()
        m = DC_RE.search(short)
        dc = (m.group(1) or m.group(3)) if m else None
        ny = bool(ny_re.search(short)) or (dc is None and bool(ny_re.search(body)))
        if not ny and (LOCATION_HINT.search(short) or OTHER_REGIONS.search(short)):
            continue  # data-center or regional work somewhere other than New York
        status = (it.findtext("Status") or "").strip() or None
        pub, start, end = _rfc822(it.findtext("pubDate")), _rfc822(it.findtext("startTime")), _rfc822(it.findtext("endTime"))
        resolved = _rfc822(it.findtext("ResolvedDate"))
        if status in ACTIVE and end and (now - end).days > 2:
            status = "Window ended"  # the post was never closed out; treat it as past
        last = max([d for d in (pub, end if end and end <= now else None, resolved) if d] or [now])
        if status not in ACTIVE and (now - last).days > sources.CALLOUT_RECENT_DAYS:
            continue
        if status is None and (now - (pub or now)).days > 30:
            continue
        summary = clean_text(it.findtext("summary") or "") or body
        if len(summary) > 300:
            summary = summary[:300].rsplit(" ", 1)[0].rstrip(",.;:") + "…"
        out.append({
            "id": (it.findtext("guid") or link).split(" ")[0], "title": short, "url": link,
            "category": (it.findtext("category") or "").strip(), "status": status,
            "start": start.isoformat() if start else None, "end": end.isoformat() if end else None,
            "published": pub.isoformat() if pub else None, "clouds": hit,
            "datacenter": dc, "newYork": ny,
            "impact": clean_text(it.findtext("customerImpact") or "")[:200] or None,
            "summary": summary,
        })
    merged: dict[tuple, dict] = {}  # Zscaler often posts the same event once per cloud: show it once
    for x in out:
        k = (x["title"].lower(), x["start"])
        if k in merged:
            merged[k]["clouds"] = sorted(set(merged[k]["clouds"]) | set(x["clouds"]), key=sources.MY_CLOUDS.index)
        else:
            merged[k] = x
    out = list(merged.values())
    active = sorted([x for x in out if x["status"] in ACTIVE], key=lambda x: (not x["newYork"], x["start"] or x["published"] or ""))
    recent = sorted([x for x in out if x["status"] not in ACTIVE], key=lambda x: x["published"] or "", reverse=True)
    recent.sort(key=lambda x: not x["newYork"])  # New York first; stable sort keeps newest-first within each group
    return (active + recent)[:30]


def build_my_clouds(now: dt.datetime, log: list[str]) -> dict:
    posts = []
    try:
        r = SESSION.get(sources.TRUST_ALL_FEED, timeout=60)
        r.raise_for_status()
        posts = parse_trust(r.content, now)
        log.append(f"- Trust portal (your clouds + New York): {len(posts)} posts in the callout")
    except Exception as ex:  # the callout is useful but never blocks the run
        log.append(f"- Trust portal callout: not read ({type(ex).__name__})")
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
    return {"updated": now.isoformat(timespec="seconds"), "clouds": list(sources.MY_CLOUDS), "releases": releases, "posts": posts}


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
TRIAGE_SYSTEM = """You triage Zscaler's own published updates for "Zscaler News & Updates", a weekly briefing for a Zscaler Account Executive on the healthcare team. Readers: the AE, his SEs and teammates. Competitor focus: Palo Alto Networks only.

For each candidate decide:
- action "card": deserves its own card. Use for new capabilities or products, general availability, notable enhancements, security-relevant changes, deprecations or anything that requires customer action, ThreatLabz research, press releases, earnings/M&A/leadership news, and service advisories that announce a change, a required action or a security response.
- action "digest": a real but minor release-note item (small UI changes, minor fixes, routine version bumps). These roll into one "Other <product> updates" card listing Zscaler's own titles.
- Press releases can arrive from both ir.zscaler.com and zscaler.com/press: keep one ("card") and mark the other "skip" with reason "duplicate".
- Zscaler posts that compare how security vendors design or deliver their platforms (for example the "How SASE Vendors Design their Solution" series) are "card" with competitive_candidate true and category announcements, even though they read like thought leadership: they are useful competitive material.
- action "skip": not news for this audience: anything that applies only to Zscaler GovCloud or FedRAMP environments (the customers are not on GovCloud), event or webinar promotions, opinion or thought-leadership posts with no product or company news, resolved routine incidents, duplicates of another candidate).
Also decide:
- category: one of release-notes, announcements, threatlabz, corporate, advisories. Keep the given category unless clearly wrong (for example a press release announcing a ThreatLabz report is threatlabz; a press release launching a product is announcements).
- section: for release-notes and announcements, the Product Updates section it belongs in (see SECTIONS below). Place each item by what it is about, not only by which feed it came from: for example a DLP, CASB or SSPM feature listed in the ZIA release notes goes to DLP, and a Cloud Browser Isolation feature goes to Browser. Use "None" for corporate, threatlabz and advisories items.
- products: short product labels (ZIA, ZPA, ZDX, Client Connector, Zero Trust Branch, Zero Trust Cloud, Data Protection, DSPM, Risk360, Deception, AI Security, ThreatLabz, Agentic SOC, Exposure Management, Microsegmentation...). Empty list for company-level news.
- highlight: true only for the few most important items of the week (at most 6 across the whole list).
- competitive_candidate: true only for bigger updates whose competitive value against Palo Alto Networks would be obvious at a glance (major capabilities, platform launches, AI security, research that supports a zero trust argument). Most items are false.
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
                "highlight": {"type": "boolean"},
                "competitive_candidate": {"type": "boolean"},
                "reason": {"type": "string"},
            },
            "required": ["key", "action", "category", "section", "products", "highlight", "competitive_candidate", "reason"],
            "additionalProperties": False}},
        "headline": {"type": "string", "description": "One short line naming the week's most important updates, under 90 characters."},
    },
    "required": ["decisions", "headline"],
    "additionalProperties": False,
}

WRITER_SYSTEM = """You write one card for "Zscaler News & Updates", a public site for a Zscaler Account Executive and his team. Accuracy is the top priority: readers repeat these cards to customers.

Hard rules:
1. Use ONLY the SOURCE TEXT and the METADATA provided (and, for the competitive line only, the PALO ALTO EVIDENCE if provided). METADATA comes from Zscaler's own feed: you may state the product, date, clouds and source it gives. No outside knowledge, no assumptions, no embellishment. Do not credit Zscaler ThreatLabz (or any team or person) unless the source text or metadata names them.
2. Copy every number, version, CVE ID, product name, console path and limit exactly as the source writes it. Write dates out in words, for example "November 20, 2026", never as 2026-11-20.
3. summary: 1-2 plain-English sentences on what changed or what was announced.
4. bullets: 2-5 short technical bullets, each one fact the source states (what it does, where it is configured, requirements, availability stage, limits, dates). No marketing language. No healthcare claims unless the source makes them.
5. applies: ONE sentence beginning "Example:" describing a realistic way a customer might use or be affected by this. It is an illustration, not a fact: it must not introduce any new factual claim, statistic, customer name or availability statement.
6. competitive_line: only if COMPETITIVE CANDIDATE is yes, otherwise "". One sentence on the Zscaler advantage this update gives in a Palo Alto Networks conversation.
   - Default: speak only to Zscaler's side and make no statement about what Palo Alto does or does not do.
   - You may make a statement about Palo Alto ONLY if the PALO ALTO EVIDENCE directly states it; then set pan_evidence_index to that evidence item's number. Never claim Palo Alto lacks something unless the evidence explicitly says so.
   - Otherwise set pan_evidence_index to -1.
7. low_confidence: list any statement in your card you are not fully certain the source supports (empty list if none).
8. Never name customers. Never give financial or legal advice."""

WRITER_SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "bullets": {"type": "array", "items": {"type": "string"}},
        "applies": {"type": "string"},
        "competitive_line": {"type": "string"},
        "pan_evidence_index": {"type": "integer"},
        "low_confidence": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["summary", "bullets", "applies", "competitive_line", "pan_evidence_index", "low_confidence"],
    "additionalProperties": False,
}

PAN_SYSTEM = """You research Palo Alto Networks' own published information to support a single, careful competitive comparison. You may only search paloaltonetworks.com. Report what Palo Alto's pages say about their comparable capability, quoting their exact sentences with citations. If you cannot find a directly relevant statement on Palo Alto's own site, say exactly: NO RELEVANT EVIDENCE. Do not speculate and do not use your own knowledge."""

CHECK_SYSTEM = """You are an independent fact-checker. You did not write the card. Compare each statement in the CARD against the SOURCE TEXT and the METADATA (and the PALO ALTO EVIDENCE for statements about Palo Alto). METADATA comes from Zscaler's own feed and is trusted: a product name, date, cloud list or source type that matches it is supported even if the page text does not repeat it. A statement is supported only if the source states it or it follows directly from what the source states, with every number, version, CVE ID, date, name and console path matching exactly. Anything that goes beyond the source is unsupported, even if you believe it is true.
- summary_supported: is the summary fully supported?
- bullets: one verdict per bullet, in order.
- applies_ok: true if the "applies" sentence is clearly an illustrative example and adds no new factual claim (numbers, availability, capabilities not in the source, customer names).
- competitive_supported: true if the competitive line is empty, or if it speaks only to Zscaler's side and is supported by the source, or if every statement about Palo Alto is directly supported by the Palo Alto evidence.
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
def triage(client, cands: list[dict]) -> tuple[dict, str]:
    decisions, headline = {}, ""
    for i in range(0, len(cands), 60):
        batch = cands[i:i + 60]
        lines = [json.dumps({"key": c["key"], "category": c["category"], "product": c["product"], "title": c["title"],
                             "date": c["date"].isoformat(), "url": c["url"], "excerpt": c["feed_text"][:700]}, ensure_ascii=False)
                 for c in batch]
        res = ask_json(client, "triage", TRIAGE_SYSTEM, "CANDIDATES (one JSON object per line):\n" + "\n".join(lines), TRIAGE_SCHEMA)
        for d in res["decisions"]:
            decisions[d["key"]] = d
        headline = headline or res.get("headline", "")
    return decisions, headline


def pan_research(client, item: dict, summary_hint: str) -> list[dict]:
    """Search only paloaltonetworks.com. Returns evidence items {url, title, quote} taken from the API's citations."""
    tools = [{"type": "web_search_20250305", "name": "web_search", "allowed_domains": list(sources.PAN_HOSTS), "max_uses": 4}]
    messages = [{"role": "user", "content":
                 f"Zscaler update: {item['title']}\nWhat it is: {summary_hint}\n\n"
                 "Find what Palo Alto Networks' own site says about their comparable capability, if anything. Quote exact sentences."}]
    evidence = []
    for _ in range(4):  # handle pause_turn continuations
        msg = client.messages.create(model=MODEL, max_tokens=16000, system=PAN_SYSTEM, messages=messages, tools=tools,
                                     output_config={"effort": EFFORT})
        USAGE.add("palo_alto_research", msg.usage)
        if msg.stop_reason == "refusal":
            return []
        for b in msg.content:
            for c in (getattr(b, "citations", None) or []):
                url = getattr(c, "url", "") or ""
                if sources.host_allowed(urlparse(url).hostname or "", sources.PAN_HOSTS) and getattr(c, "cited_text", ""):
                    evidence.append({"url": url, "title": getattr(c, "title", "") or "", "quote": c.cited_text.strip()})
        if msg.stop_reason != "pause_turn":
            break
        messages = messages + [{"role": "assistant", "content": msg.content}]
    if "NO RELEVANT EVIDENCE" in text_of(msg).upper():
        return []
    uniq, seen_q = [], set()
    for e in evidence:
        if e["quote"] not in seen_q:
            seen_q.add(e["quote"])
            uniq.append(e)
    return uniq[:6]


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


def write_card(client, item: dict, src: str, competitive: bool, evidence: list[dict], effort: str = EFFORT) -> dict:
    ev = "\n".join(f"[{i}] {e['url']}\n\"{e['quote']}\"" for i, e in enumerate(evidence)) or "(none)"
    user = (f"METADATA (from Zscaler's own feed; trusted):\n{metadata(item)}\n"
            f"CATEGORY: {item['category']}\nCOMPETITIVE CANDIDATE: {'yes' if competitive else 'no'}\n\n"
            f"SOURCE TEXT:\n<<<\n{src}\n>>>\n\nPALO ALTO EVIDENCE:\n{ev}")
    return ask_json(client, "write_cards" if effort == EFFORT else f"write_cards_{effort}", WRITER_SYSTEM, user, WRITER_SCHEMA, effort=effort)


def fact_check(client, card: dict, src: str, evidence: list[dict], item: dict) -> dict:
    ev = "\n".join(f"[{i}] {e['url']}\n\"{e['quote']}\"" for i, e in enumerate(evidence)) or "(none)"
    body = {"summary": card["summary"], "bullets": card["bullets"], "applies": card["applies"], "competitive_line": card["competitive_line"]}
    user = (f"CARD:\n{json.dumps(body, ensure_ascii=False, indent=1)}\n\nMETADATA (from Zscaler's own feed; trusted):\n{metadata(item)}\n\n"
            f"SOURCE TEXT:\n<<<\n{src}\n>>>\n\nPALO ALTO EVIDENCE:\n{ev}")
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
    toks |= set(re.findall(r"\b\d{1,3}(?:,\d{3})+\b|\b\d{2,}\b", text))     # whole numbers (2+ digits)
    return sorted(toks)


def date_strings(text: str) -> list[tuple[int, int]]:
    out = []
    for m in re.finditer(r"\b(" + "|".join(MONTHS) + r")\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})\b", text, re.I):
        out.append((MONTHS.index(m.group(1).lower()) + 1, int(m.group(2))))
    return out


def layer1(card_text: str, src: str, url: str, comp_url: str | None) -> list[str]:
    problems = []
    if not sources.host_allowed(urlparse(url).hostname or "", sources.ZSCALER_HOSTS):
        problems.append("source link is not a Zscaler site")
    if comp_url and not sources.host_allowed(urlparse(comp_url).hostname or "", sources.PAN_HOSTS):
        problems.append("Palo Alto link is not paloaltonetworks.com")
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
        t.append("competitive card")
    if item["category"] == "corporate":
        t.append("corporate news")
    if item["category"] == "threatlabz":
        t.append("ThreatLabz research")
    if AVAIL_RE.search(" ".join([card["summary"], *card["bullets"]])):
        t.append("availability, licensing or pricing language")
    if item.get("highlight"):
        t.append("weekly highlight")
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fact-check-all", action="store_true")
    ap.add_argument("--compare-effort", action="store_true", help="also write cards at medium effort for a one-time comparison report")
    ap.add_argument("--lookback-days", type=int, default=0, help="override the window start (default: since the last run, or 14 days on the first run)")
    args = ap.parse_args()

    RUNS.mkdir(exist_ok=True)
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

    print(f"Window {since} to {until}")
    cands, coverage = collect(since, until, state["seen"])
    print(f"{len(cands)} new candidates")
    report = [f"# Zscaler News refresh · {now.astimezone(ET).strftime('%b %d, %Y')}", "",
              f"Window: **{since:%b %d} to {until:%b %d, %Y}** · Model: Claude Opus 5.5 (effort: {EFFORT}) · Run `{run_id}`", ""]

    my_clouds = build_my_clouds(now, coverage)
    news["myClouds"] = my_clouds

    if not cands:
        news["updated"] = now.isoformat(timespec="seconds")
        NEWS.write_text(json.dumps(news, ensure_ascii=False, indent=1), encoding="utf-8")
        report += ["No new items from Zscaler's sources in this window, so no new cards.",
                   f"The **Your clouds & New York data centers** callout was refreshed ({len(my_clouds['posts'])} Trust posts).", "",
                   "<details><summary>Source coverage</summary>", "", *coverage, "", "</details>"]
        (RUNS / "last-report.md").write_text("\n".join(report), encoding="utf-8")
        state["lastWindowEnd"] = until.isoformat()
        STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")
        print("CARDS=0 CALLOUT_ONLY")
        return 0

    client = make_client()
    decisions, headline = triage(client, cands)

    cards_in, digests, skipped = [], {}, []
    for c in cands:
        d = decisions.get(c["key"], {"action": "digest" if c["category"] == "release-notes" else "card", "category": c["category"], "section": None,
                                     "products": [c["product"]] if c["product"] else [], "highlight": False, "competitive_candidate": False, "reason": "not triaged"})
        c["category"] = d["category"]
        default_section = sources.FEED_SECTION.get(c["product"], "Other products") if c["product"] else "Other products"
        sec = d.get("section")
        c["section"] = (sec if sec in sources.SECTIONS else default_section) if c["category"] in ("release-notes", "announcements") else None
        c["products"] = d["products"] or ([c["product"]] if c["product"] else [])
        c["highlight"] = d["highlight"]
        c["competitive"] = d["competitive_candidate"]
        if d["action"] == "card":
            cards_in.append(c)
        elif d["action"] == "digest" and c["source"] == "help":
            digests.setdefault(c["section"], []).append(c)
        else:
            skipped.append((c, d.get("reason", "")))

    # keep the run within budget: highlights and competitive first, then newest
    cards_in.sort(key=lambda c: (not c["highlight"], not c["competitive"], -c["date"].toordinal()))
    overflow = cards_in[MAX_CARDS:]
    cards_in = cards_in[:MAX_CARDS]
    for c in overflow:
        if c["source"] == "help":
            digests.setdefault(c["section"], []).append(c)
        else:
            skipped.append((c, "over the weekly card limit"))
    hl_count = 0
    for c in cards_in:
        if c["highlight"]:
            hl_count += 1
            c["highlight"] = hl_count <= MAX_HIGHLIGHTS

    new_items, flagged, rows, comparisons = [], [], [], []
    for c in cards_in:
        src = source_text(c)
        if len(src) < 80:
            flagged.append((c, "Source text could not be read, so the card could not be written safely."))
            continue
        try:
            evidence = []
            hint = c["feed_text"][:400]
            if c["competitive"]:
                evidence = pan_research(client, c, hint)
            card = write_card(client, c, src, c["competitive"], evidence)
            if args.compare_effort:
                comparisons.append((c, card, write_card(client, c, src, c["competitive"], evidence, effort="medium")))
        except Refused:
            flagged.append((c, "Claude declined to write this card (safety classifier)."))
            continue
        except Exception as ex:  # keep the run going; report the problem
            flagged.append((c, f"Card could not be written: {type(ex).__name__}: {ex}"))
            continue

        pan = None
        idx = card.get("pan_evidence_index", -1)
        if card["competitive_line"] and 0 <= idx < len(evidence):
            pan = evidence[idx]
        elif card["competitive_line"] and idx >= 0:
            card["competitive_line"] = ""  # pointed at evidence that doesn't exist: drop the line
        if not c["competitive"]:
            card["competitive_line"] = ""

        l1 = layer1(card_text_for_check(card), metadata(c) + "\n" + src, c["url"], pan["url"] if pan else None)
        trig = triggers(c, card, l1, args.fact_check_all)
        status, notes = "auto", []
        if trig:
            try:
                v = fact_check(client, card, src, evidence, c)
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
                card["competitive_line"], pan = "", None
            if not card["bullets"]:
                flagged.append((c, "No bullet survived the fact-check."))
                continue
            status = "verified"
        elif l1:
            status = "auto"

        item = {
            "id": c["key"], "runId": run_id, "category": c["category"], "section": c["section"], "products": c["products"], "title": c["title"],
            "url": c["url"], "sourceName": urlparse(c["url"]).hostname.replace("www.", ""), "published": c["date"].isoformat(),
            "added": now.isoformat(timespec="seconds"), "highlight": bool(c["highlight"]), "summary": card["summary"],
            "clouds": c.get("clouds") or None,
            "bullets": card["bullets"], "applies": card["applies"] or None,
            "competitive": ({"line": card["competitive_line"], "sourceUrl": pan["url"] if pan else None,
                             "sourceTitle": pan["title"] if pan else None} if card["competitive_line"] else None),
            "check": {"status": status, "note": ("Fact-checked. " + " ".join(notes)) if status == "verified" else "Every number, version and date found on the source page."},
        }
        new_items.append(item)
        rows.append((item, trig, l1, notes))

    # digests: Zscaler's own titles, no AI text
    for section, items in sorted(digests.items(), key=lambda kv: sources.SECTIONS.index(kv[0]) if kv[0] in sources.SECTIONS else 99):
        product = section
        items.sort(key=lambda x: x["date"])
        first, last = items[0]["date"], items[-1]["date"]
        when = f"{first:%B %d, %Y}" if first == last else f"{first:%B %d} to {last:%B %d, %Y}"
        new_items.append({
            "id": item_key(items[-1]["summary_page"], product + run_id), "runId": run_id, "category": "release-notes",
            "section": section, "products": sorted({i["product"] for i in items}), "title": f"Other {section} updates · {when}", "url": items[-1]["summary_page"],
            "sourceName": "help.zscaler.com", "published": last.isoformat(), "added": now.isoformat(timespec="seconds"),
            "highlight": False, "summary": f"{len(items)} more {product} update{'s' if len(items) != 1 else ''} published {when}. Titles are Zscaler's own.",
            "bullets": [i["title"] + (f" ({i['product']})" if len({x['product'] for x in items}) > 1 else "") for i in items], "applies": None, "competitive": None,
            "check": {"status": "auto", "note": "Digest of Zscaler's own release-note titles."},
        })

    # write outputs
    news["items"] = new_items + [i for i in news.get("items", []) if i.get("id") not in {n["id"] for n in new_items}]
    news["updated"] = now.isoformat(timespec="seconds")
    news["latestRun"] = {"id": run_id, "windowStart": since.isoformat(), "windowEnd": until.isoformat(), "headline": headline}
    NEWS.write_text(json.dumps(news, ensure_ascii=False, indent=1), encoding="utf-8")

    for c, why in flagged:
        held["items"].insert(0, {"runId": run_id, "title": c["title"], "url": c["url"], "published": c["date"].isoformat(), "category": c["category"], "reason": why})
    held["items"] = held["items"][:200]
    HELD.write_text(json.dumps(held, ensure_ascii=False, indent=1), encoding="utf-8")

    for c in cands:
        state["seen"][c["key"]] = until.isoformat()
    cutoff = (until - dt.timedelta(days=180)).isoformat()
    state["seen"] = {k: v for k, v in state["seen"].items() if v >= cutoff}
    state["lastWindowEnd"] = until.isoformat()
    STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")

    # report for the pull request
    n_ver = sum(1 for r in rows if r[0]["check"]["status"] == "verified")
    n_auto = len(rows) - n_ver
    report += [f"**Headline:** {headline}", "",
               f"| Cards | ✅ Verified | ⚪ Auto-checked | 📋 Digests | ⚠️ Held | Skipped | Est. cost |",
               f"|---|---|---|---|---|---|---|",
               f"| {len(rows)} | {n_ver} | {n_auto} | {len(digests)} | {len(flagged)} | {len(skipped)} | ${USAGE.total():.2f} |", "",
               "**To publish:** review below, then **Merge** this pull request. To reject everything, close it without merging.", ""]
    report += ["## Your clouds & New York data centers", ""]
    for r in my_clouds["releases"]:
        report.append(f"- {r['product']} on {r['cloud']}: last release deployed {r['lastDeployed'] or 'not read'}")
    for p in my_clouds["posts"][:12]:
        report.append(f"- **{p['status'] or p['category']}** · {p['title']}{' · 🗽 New York' if p['newYork'] else ''} · {', '.join(p['clouds'])} · [Trust post]({p['url']})")
    report.append("")
    if flagged:
        report += ["## ⚠️ Held for your decision (not in this update)", ""]
        report += [f"- **{c['title']}** ({c['date']:%b %d}) · {why} · [source]({c['url']})" for c, why in flagged]
        report += ["", "Held items are saved in `runs/held.json`. Ask Claude to add any you want after you've checked them.", ""]
    report += ["## Cards in this update", ""]
    for item, trig, l1, notes in rows:
        mark = "✅" if item["check"]["status"] == "verified" else "⚪"
        badge = " · 🟣 competitive" + (" (Palo Alto source linked)" if item["competitive"] and item["competitive"]["sourceUrl"] else " (Zscaler side only)") if item["competitive"] else ""
        report += [f"### {mark} {item['title']}", f"{item['category']} · {', '.join(item['products']) or 'company'} · {item['published']}{badge} · [source]({item['url']})", "",
                   item["summary"], "", *[f"- {b}" for b in item["bullets"]]]
        if item["applies"]:
            report += ["", f"*How does this apply:* {item['applies']}"]
        if item["competitive"]:
            report += ["", f"*Competitive:* {item['competitive']['line']}" + (f" ([Palo Alto source]({item['competitive']['sourceUrl']}))" if item["competitive"]["sourceUrl"] else "")]
        report += ["", f"<sub>Check: {'fact-checked because ' + ', '.join(trig) if trig else 'auto-checked (no trigger applied)'}"
                   + (f" · Layer 1 notes: {'; '.join(l1)}" if l1 else "") + (f" · Changes: {' '.join(notes)}" if notes else "") + "</sub>", ""]
    if skipped:
        report += ["<details><summary>Skipped items</summary>", ""] + [f"- {c['title']} · {r} · [source]({c['url']})" for c, r in skipped] + ["", "</details>", ""]
    report += ["<details><summary>Source coverage</summary>", "", *coverage, "", "</details>", "",
               "<details><summary>Cost by step (estimate)</summary>", ""]
    report += [f"- {k}: ${v:.2f}" for k, v in USAGE.by_step.items()]
    report += [f"- web searches (Palo Alto only): {USAGE.t['search']}", f"- API calls: {USAGE.t['calls']}", "", "</details>"]
    (RUNS / "last-report.md").write_text("\n".join(report), encoding="utf-8")
    (RUNS / f"{run_id}.md").write_text("\n".join(report), encoding="utf-8")

    if comparisons:
        comp = [f"# Effort comparison · {run_id}", "", "Same items, same sources, written at **high** (what was published) and **medium**.", ""]
        for c, hi, med in comparisons:
            comp += [f"## {c['title']}", "", "| | High | Medium |", "|---|---|---|",
                     f"| Summary | {hi['summary']} | {med['summary']} |",
                     f"| Bullets | {'<br>'.join(hi['bullets'])} | {'<br>'.join(med['bullets'])} |",
                     f"| Example | {hi['applies']} | {med['applies']} |",
                     f"| Competitive | {hi['competitive_line'] or '-'} | {med['competitive_line'] or '-'} |", ""]
        comp += ["Cost by step:", *[f"- {k}: ${v:.2f}" for k, v in USAGE.by_step.items()]]
        (RUNS / f"{run_id}-effort-comparison.md").write_text("\n".join(comp), encoding="utf-8")

    print(f"CARDS={len(rows)} DIGESTS={len(digests)} HELD={len(flagged)} COST=${USAGE.total():.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
