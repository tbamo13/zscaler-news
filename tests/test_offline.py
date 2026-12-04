"""Offline end-to-end tests of scripts/refresh.py: no network, no Claude.
Feeds are small fixtures; Claude (including the Batch API) is replaced by a stand-in that returns valid structured output.
Run:  python3 tests/test_offline.py
"""
import datetime as dt
import json
import shutil
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import refresh  # noqa: E402

NOW = dt.datetime.now(dt.timezone.utc)
D = lambda days: (NOW - dt.timedelta(days=days)).strftime("%a, %d %b %Y 08:00:00 GMT")  # noqa: E731
DD = lambda days: (NOW - dt.timedelta(days=days)).date().isoformat()  # noqa: E731
LONG = lambda days: (NOW - dt.timedelta(days=days)).strftime("%B %d, %Y").replace(" 0", " ")  # noqa: E731

# ---------------------------------------------------------------------------------------------- weekly sources
HELP_FEED = f"""<?xml version="1.0"?><rss version="2.0"><channel><title>Release Upgrade Summary</title>
<item><title>DLP and Malware Support for Claude</title>
<link>https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&amp;deployment_date={DD(3)}&amp;id=1</link>
<description>&lt;p&gt;You can create DLP and Malware Scanning policies for Claude under the Gen AI category. To onboard your Claude application, go to Data Security &amp;gt; DSPM &amp;gt; SaaS Application Tenants.&lt;/p&gt;</description>
<pubDate>{D(2)}</pubDate></item>
<item><title>Filter SaaS Security Insights Logs for Deleted Activity</title>
<link>https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&amp;deployment_date={DD(3)}&amp;id=2</link>
<description>The Is Deleted filter is added to SaaS Security Insights Logs.</description><pubDate>{D(3)}</pubDate></item>
</channel></rss>"""

# older ZPA release notes: only the backfill window reaches these
ZPA_FEED = "<?xml version=\"1.0\"?><rss version=\"2.0\"><channel><title>ZPA</title>" + "".join(
    f"""<item><title>ZPA feature {n}</title>
<link>https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&amp;deployment_date={DD(days)}&amp;id=z{n}</link>
<description>ZPA feature {n} adds support for App Connector group {n} with up to {n}0 connectors.</description><pubDate>{D(days)}</pubDate></item>"""
    for n, days in ((1, 40), (2, 41), (3, 42), (4, 43), (5, 44), (6, 45), (7, 46), (8, 40))) + "</channel></rss>"

BLOG_FEED = f"""<?xml version="1.0"?><rss version="2.0"><channel><title>Blog</title>
<item><title>What's New in GovCloud: November Zscaler Product Updates</title>
<link>https://www.zscaler.com/blogs/product-insights/whats-new-govcloud-november</link><description>GovCloud roundup</description><pubDate>{D(4)}</pubDate></item>
<item><title>New ThreatLabz research on ransomware</title>
<link>https://www.zscaler.com/blogs/security-research/ransomware-2026</link><description>Data theft rose more than 275% to 896.2 terabytes.</description><pubDate>{D(5)}</pubDate></item>
<item><title>How SASE Vendors Design their Solution - Part 7</title>
<link>https://www.zscaler.com/blogs/product-insights/how-sase-vendors-design-part-7</link><description>Comparing how SASE vendors build their data planes.</description><pubDate>{D(4)}</pubDate></item>
<item><title>A customer story we no longer read</title>
<link>https://www.zscaler.com/blogs/customer-stories/some-story</link><description>Not in Tim's blog sections.</description><pubDate>{D(4)}</pubDate></item>
</channel></rss>"""

IR_FEED = f"""<?xml version="1.0"?><rss version="2.0"><channel><title>IR</title>
<item><title>Zscaler Announces First Quarter Fiscal Year 2027 Financial Results</title>
<link>https://ir.zscaler.com/news-releases/news-release-details/q1</link><description>Revenue grew 20% to $949.3 million.</description><pubDate>{D(6)}</pubDate></item>
</channel></rss>"""

SITEMAP = f"""<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://www.zscaler.com/press/crowdstrike-acquire-zscaler</loc><lastmod>{DD(6)}T10:44:05+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/press/old-release-re-edited</loc><lastmod>{DD(5)}T09:19:41+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/press/featured</loc><lastmod>{DD(1)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/press/backfill-launch</loc><lastmod>{DD(35)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/blogs/product-insights/backfill-product-post</loc><lastmod>{DD(30)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/blogs/product-insights/gap-product-post</loc><lastmod>{DD(44)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/blogs/cybersecurity-best-practices/backfill-best-practice</loc><lastmod>{DD(39)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/blogs/company-news/backfill-company-news</loc><lastmod>{DD(41)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/blogs/security-research/backfill-threat-post</loc><lastmod>{DD(41)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/blogs/customer-stories/backfill-customer-story</loc><lastmod>{DD(41)}T00:00:00+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/blogs/product-insights/old-post-re-edited</loc><lastmod>{DD(30)}T00:00:00+00:00</lastmod></url>
</urlset>"""


def section_feed(*items):
    return "<?xml version=\"1.0\"?><rss version=\"2.0\"><channel><title>Section</title>" + "".join(
        f"<item><title>{t}</title><link>{u}</link><description>{d}</description><pubDate>{D(days)}</pubDate></item>" for t, u, d, days in items) + "</channel></rss>"


SECTION_FEEDS = {
    # reaches back only 33 days: older product posts in the window come from the sitemap, page by page
    "product-insights": section_feed(("Feed Product Post", "https://www.zscaler.com/blogs/product-insights/feed-product-post",
                                      "This feed post explains ZDX alerting improvements for help desk teams across sites.", 33)),
    "company-news": section_feed(("Backfill Company News", "https://www.zscaler.com/blogs/company-news/backfill-company-news",
                                  "Zscaler opened a new office to support customers across the region, with engineering and support teams on site.", 42),
                                 ("Old company news", "https://www.zscaler.com/blogs/company-news/old", "Old.", 400)),
    "cybersecurity-best-practices": section_feed(("Backfill Best Practice", "https://www.zscaler.com/blogs/cybersecurity-best-practices/backfill-best-practice",
                                                  "Five steps to zero trust: inventory your apps, connect users to apps and not networks, inspect all traffic, and minimize the attack surface.", 40),
                                                 ("Old best practice", "https://www.zscaler.com/blogs/cybersecurity-best-practices/old", "Old.", 300)),
}


def page(title, date_text, body):
    return (f"<html><head><meta property=\"og:title\" content=\"{title} | Zscaler Blog\"></head><body><main><h1>{title}</h1>"
            f"<p>{date_text}</p><p>{body}</p></main></body></html>")


PAGES = {
    "https://www.zscaler.com/press/crowdstrike-acquire-zscaler":
        page("CrowdStrike to Acquire Zscaler, Bringing Network Security and Zero Trust to the Falcon Platform", LONG(6), "CrowdStrike announced it will acquire Zscaler."),
    "https://www.zscaler.com/press/old-release-re-edited":
        page("Zscaler Extends Cloud DLP Service With Inline Exact Data Match", "October 22, 2018", "Old news."),
    "https://www.zscaler.com/blogs/security-research/ransomware-2026":
        page("Ransomware", LONG(5), "Ransomware data theft increased more than 275% year over year, reaching 896.2 terabytes of exfiltrated data. Manager-level titles and above accounted for 62% of victims."),
    "https://www.zscaler.com/blogs/product-insights/how-sase-vendors-design-part-7":
        page("How SASE Vendors Design their Solution - Part 7", LONG(4), "Some SASE vendors backhaul traffic through a small number of data centers, while others run the full stack in every location."),
    "https://ir.zscaler.com/news-releases/news-release-details/q1":
        "<html><body><main><p>Revenue grew 20% to $949.3 million. Enters into definitive agreement to be acquired by CrowdStrike.</p></main></body></html>",
    # backfill pages
    "https://www.zscaler.com/press/backfill-launch": page("Zscaler Launches Backfill Platform", LONG(38), "Zscaler launched the Backfill Platform for 300 customers."),
    "https://www.zscaler.com/blogs/product-insights/backfill-product-post": page("Backfill Product Post", LONG(39), "This post explains a ZIA feature with 12 new controls."),
    "https://www.zscaler.com/blogs/product-insights/gap-product-post": page("Gap Product Post", LONG(45), "This post explains a ZPA feature that adds 4 new App Connector health checks for admins."),
    "https://www.zscaler.com/blogs/cybersecurity-best-practices/backfill-best-practice": page("Backfill Best Practice", LONG(40), "Five steps to zero trust: inventory your apps, connect users to apps and not networks, inspect all traffic, and minimize the attack surface."),
    "https://www.zscaler.com/blogs/company-news/backfill-company-news": page("Backfill Company News", LONG(42), "Zscaler opened a new office to support customers across the region, with engineering and support teams on site."),
    "https://www.zscaler.com/blogs/security-research/backfill-threat-post": page("Backfill Threat Post", LONG(42), "ThreatLabz research."),
    "https://www.zscaler.com/blogs/customer-stories/backfill-customer-story": page("Backfill Customer Story", LONG(42), "A story."),
    "https://www.zscaler.com/blogs/product-insights/old-post-re-edited": page("Old Post Re-edited", "March 3, 2019", "Old post."),
}


def trust_item(title, link, category, status, days, *, start=None, end=None, impact="", body="Details."):
    t = lambda d: (NOW + dt.timedelta(days=d)).strftime("%a, %d %b %Y 08:00:00 GMT") if d is not None else ""  # noqa: E731
    return (f"<item><title>{title}</title><link>{link}</link><description>{body}</description><pubDate>{D(days)}</pubDate>"
            f"<startTime>{t(start)}</startTime><endTime>{t(end)}</endTime><ResolvedDate></ResolvedDate>"
            + (f"<Status>{status}</Status>" if status else "") + f"<guid>{link}</guid><category>{category}</category>"
            + (f"<customerImpact>{impact}</customerImpact>" if impact else "") + "</item>")


TRUST_ALL = "<?xml version=\"1.0\"?><rss version=\"2.0\"><channel><title>Trust</title>" + "".join([
    trust_item("New York IV  Datacenter Scheduled Maintenance - Service Expansion - zscalertwo.net", "https://trust.zscaler.com/zscalertwo.net/posts/1", "Scheduled maintenance", "Upcoming", 1, start=3, end=3),
    trust_item("Chicago II Datacenter Scheduled Maintenance - Service Expansion - zscalertwo.net", "https://trust.zscaler.com/zscalertwo.net/posts/2", "Scheduled maintenance", "Upcoming", 1, start=4, end=4),
    trust_item("Boston I Datacenter Issue - zscalerthree.net", "https://trust.zscaler.com/zscalerthree.net/posts/3", "Recent incident", "In Progress", 0, start=0, impact="A subset of customer traffic forwarded through Boston 1 may experience degraded performance."),
    trust_item("Dallas I Datacenter Scheduled Maintenance - zscalertwo.net", "https://trust.zscaler.com/zscalertwo.net/posts/4", "Scheduled maintenance", "Upcoming", 1, start=2, end=2),
    trust_item("Administration UI Issue - zscalertwo.net", "https://trust.zscaler.com/zscalertwo.net/posts/5", "Recent incident", "Resolved", 2, start=-2, end=-2),
    trust_item("Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK - zscaler.net, zscalertwo.net, private.zscaler.com", "https://trust.zscaler.com/zscaler.net/posts/6", "Advisory", None, 4),
    trust_item("Zscaler Update on CVE-2026-1 - Old Flaw - zscalertwo.net", "https://trust.zscaler.com/zscaler.net/posts/7", "Advisory", None, 40),
    trust_item("Maintenance only for other clouds - zscaler.net, zscloud.net", "https://trust.zscaler.com/zscaler.net/posts/8", "Scheduled maintenance", "Upcoming", 1, start=2, end=2),
    trust_item("Reporting delays - zscalertwo.net", "https://trust.zscaler.com/zscalertwo.net/posts/9", "Recent incident", "In Progress", 6, start=-6, end=-5),
    trust_item("Additions to Zscaler Aggregate &amp; Hub IP Address Ranges - zscalertwo.net, zscalerthree.net", "https://trust.zscaler.com/zscaler.net/posts/10", "Scheduled maintenance", "Upcoming", 1, start=5, end=5),
    trust_item("Zscaler GovCloud maintenance - zscalertwo.net", "https://trust.zscaler.com/zscalertwo.net/posts/11", "Scheduled maintenance", "Upcoming", 1, start=5, end=5),
]) + "</channel></rss>"


class Resp:
    def __init__(self, body, status=200, ctype="text/html"):
        self.content = body.encode() if isinstance(body, str) else body
        self.text = body if isinstance(body, str) else body.decode()
        self.status_code = status
        self.headers = {"content-type": ctype}

    def raise_for_status(self):
        if self.status_code >= 400:
            raise refresh.requests.HTTPError(self.status_code)


def fake_get(url, timeout=0, **kw):
    if url.startswith(refresh.sources.HELP):
        if "/zia/release-upgrade-summary" in url:
            return Resp(HELP_FEED, ctype="text/xml")
        if "/zpa/release-upgrade-summary" in url:
            return Resp(ZPA_FEED, ctype="text/xml")
        return Resp("", 404)
    for sec, body in SECTION_FEEDS.items():
        if url == refresh.sources.BLOG_SECTION_FEED.format(section=sec):
            return Resp(body, ctype="text/xml")
    if url == refresh.sources.BLOG_FEED:
        return Resp(BLOG_FEED, ctype="text/xml")
    if url == refresh.sources.IR_FEED:
        return Resp(IR_FEED, ctype="text/xml")
    if url == refresh.sources.TRUST_ALL_FEED:
        return Resp(TRUST_ALL, ctype="text/xml")
    if url == refresh.sources.SITEMAP:
        return Resp(SITEMAP, ctype="text/xml")
    if url in PAGES:
        return Resp(PAGES[url])
    return Resp("", 404)


# ---------------------------------------------------------------------------------------------- fake Claude
def answer(system: str, user: str) -> dict:
    if system.startswith("You triage"):
        rows = [json.loads(line) for line in user.split("\n")[1:] if line.strip()]
        dec = []
        for r in rows:
            t = r["title"]
            cat = ("threatlabz" if "ThreatLabz" in t or "Threat Post" in t else
                   "corporate" if ("Financial" in t or "CrowdStrike" in t or "Company News" in t or "Launches" in t) else
                   "release-notes" if r["category"] == "release-notes" else "announcements")
            action = "digest" if ("Filter SaaS" in t or "feature 8" in t) else "card"
            imp = 5 if ("CrowdStrike" in t or "Launches" in t) else 4 if "Claude" in t else 3 if "feature 1" in t or "feature 2" in t else 2
            sec = ("DLP" if "Claude" in t else "ZIA" if "Filter" in t else "ZPA" if "ZPA" in t else "Other products") if cat in ("release-notes", "announcements") else "None"
            dec.append({"key": r["key"], "action": action, "category": cat, "section": sec, "products": ["ZIA"] if "Claude" in t else [],
                        "importance": imp, "competitive": "SASE Vendors" in t, "reason": "test"})
        return {"decisions": dec, "headline": "Test headline"}
    if system.startswith("You write one card"):
        assert "PALO ALTO" not in user, "no Palo Alto research any more"
        comp = "COMPETITIVE: yes" in user
        if "Claude" in user:
            return {"summary": "ZIA now supports DLP and Malware Scanning policies for Claude.", "bullets": ["Onboard under Data Security > DSPM > SaaS Application Tenants.", "Available since version 9.9."],
                    "applies": "Example: a hospital using Claude can scan that tenant.", "competitive_line": "", "low_confidence": []}
        if "ZPA feature 3" in user:  # a number that isn't on the source page -> Layer 1 fails -> held in the backfill
            return {"summary": "ZPA feature 3 shipped.", "bullets": ["Supports 999 connectors."], "applies": "Example: scale out.", "competitive_line": "", "low_confidence": []}
        return {"summary": "Zscaler published an update.", "bullets": ["See the source for details."], "applies": "Example: share it with the team.",
                "competitive_line": "The post compares how SASE vendors build their data planes." if comp else "", "low_confidence": []}
    if system.startswith("You are an independent fact-checker"):
        card = json.loads(user.split("CARD:\n", 1)[1].split("\n\nMETADATA", 1)[0])
        assert "METADATA (from Zscaler's own feed; trusted)" in user
        return {"summary_supported": True, "summary_issue": "", "applies_ok": True, "applies_issue": "", "competitive_supported": True, "competitive_issue": "",
                "bullets": [{"index": i, "supported": "9.9" not in b, "issue": "version not in source" if "9.9" in b else ""} for i, b in enumerate(card["bullets"])]}
    if system.startswith("You sort Zscaler Trust portal posts"):
        rows = [json.loads(line) for line in user.split("\n")[1:] if line.strip()]
        out = []
        for r in rows:
            include = not (r["tier"] == "secondary" and "Expansion" in r["title"])
            out.append({"id": r["id"], "include": include, "section": "security" if "CVE-" in r["title"] else "event",
                        "customer_impact": bool(r["customer_impact_field"]) or "IP Address" in r["title"],
                        "impact_note": "degraded performance" if r["customer_impact_field"] else ("update allowlists" if "IP Address" in r["title"] else ""), "reason": "test"})
        return {"decisions": out}
    raise AssertionError("unexpected call: " + system[:40])


USAGE = SimpleNamespace(input_tokens=5000, output_tokens=800, cache_creation_input_tokens=0, cache_read_input_tokens=0, server_tool_use=None)


def msg(out):
    return SimpleNamespace(content=[SimpleNamespace(type="text", text=json.dumps(out))], stop_reason="end_turn", usage=USAGE)


class FakeMessages:
    def __init__(self):
        self.calls = []
        self.batches = FakeBatches(self)

    def create(self, **kw):
        self.calls.append(kw)
        assert not kw.get("tools"), "no web search any more"
        return msg(answer(kw["system"][0]["text"], kw["messages"][0]["content"]))


class FakeBatches:
    def __init__(self, parent):
        self.parent, self.store, self.n = parent, {}, 0

    def create(self, requests):
        self.n += 1
        bid = f"msgbatch_{self.n}"
        self.store[bid] = [(r["custom_id"], msg(answer(r["params"]["system"][0]["text"], r["params"]["messages"][0]["content"]))) for r in requests]
        self.parent.calls += [r["params"] for r in requests]
        return SimpleNamespace(id=bid, processing_status="in_progress")

    def retrieve(self, bid):
        return SimpleNamespace(id=bid, processing_status="ended")

    def results(self, bid):
        return [SimpleNamespace(custom_id=cid, result=SimpleNamespace(type="succeeded", message=m)) for cid, m in self.store[bid]]

    def cancel(self, bid):
        pass


# ---------------------------------------------------------------------------------------------- tests
def setup():
    tmp = Path(tempfile.mkdtemp())
    (tmp / "site" / "data").mkdir(parents=True)
    (tmp / "site" / "data" / "news.json").write_text('{"schema":1,"updated":null,"latestRun":null,"items":[]}')
    refresh.ROOT, refresh.NEWS = tmp, tmp / "site" / "data" / "news.json"
    refresh.RUNS = tmp / "runs"
    refresh.STATE, refresh.HELD = refresh.RUNS / "state.json", refresh.RUNS / "held.json"
    refresh.SESSION.get = fake_get
    fake = SimpleNamespace(messages=FakeMessages())
    refresh.make_client = lambda: fake
    refresh.time.sleep = lambda s: None
    return tmp, fake


def run(*argv):
    sys.argv = ["refresh.py", *argv]
    return refresh.main()


def test_unit_rules():
    w = refresh.week_of
    assert w(dt.date(2026, 11, 29)) == dt.date(2026, 11, 29) and w(dt.date(2026, 12, 5)) == dt.date(2026, 11, 29) and w(dt.date(2026, 12, 6)) == dt.date(2026, 12, 6)
    # 25 per week, most important first; release notes over the limit become digest lines
    cands = [{"key": f"k{i}", "date": dt.date(2026, 11, 30), "importance": 1 + i % 5, "competitive": False, "source": "help" if i % 2 else "blog",
              "title": f"t{i}", "url": f"https://help.zscaler.com/x{i}", "category": "release-notes"} for i in range(30)]
    existing = [{"published": "2026-12-01", "title": "x", "check": {"note": ""}}] * 3
    digests, skipped = [], []
    keep = refresh.limit_per_week(cands, digests, skipped, existing)
    assert len(keep) == refresh.MAX_CARDS_PER_WEEK - 3 and min(c["importance"] for c in keep) >= max(c["importance"] for c in digests + [s[0] for s in skipped])
    assert all(c["source"] == "help" for c in digests) and all(c["source"] != "help" for c, _ in skipped)
    # 5 highlights per week, counting highlights already published
    items = [{"id": str(i), "published": "2026-11-30", "importance": i % 5 + 1, "title": f"t{i}", "check": {"note": ""}} for i in range(9)]
    refresh.assign_highlights(items, [{"highlight": True, "published": "2026-12-02"}])
    assert sum(1 for i in items if i.get("highlight")) == refresh.HIGHLIGHTS_PER_WEEK - 1
    assert min(i["importance"] for i in items if i.get("highlight")) >= max(i["importance"] for i in items if not i.get("highlight"))
    # the code check compares whole version numbers, not their pieces (Sept 2026 backfill held 4 good cards over this)
    card = "Zscaler Client Connector 4.10.0.463 for Windows adds 39 fixes, up from 4.10. CVE-2026-25684 is fixed."
    src = "Title: Zscaler Client Connector 4.10.0.463 Enhancements and Fixes\nThis release adds 39 fixes (previous 4.10). CVE-2026-25684."
    assert refresh.layer1(card, src, "https://help.zscaler.com/x") == [], refresh.layer1(card, src, "https://help.zscaler.com/x")
    assert refresh.layer1("Adds 40 fixes in 4.10.0.464.", src, "https://help.zscaler.com/x"), "wrong numbers must still be caught"
    src2 = "Risk360 reports now support X25519MLKEM768 and secp384r1 on x86 hosts, with 12 new reports."
    assert refresh.layer1("Risk360 adds 12 reports for X25519MLKEM768 and secp384r1 on x86.", src2, "https://help.zscaler.com/x") == []
    assert refresh.layer1("Risk360 adds 13 reports.", src2, "https://help.zscaler.com/x"), "a wrong standalone number is still caught"
    print("unit rules: ok")


def test_weekly():
    tmp, fake = setup()
    # cost gate: estimate above the cap -> stop before writing, nothing published
    assert run("--cost-cap", "0.01") == 3
    news = json.loads(refresh.NEWS.read_text())
    assert news["items"] == [] and "Approval needed" in (refresh.RUNS / "last-report.md").read_text()
    assert not any(c["system"][0]["text"].startswith("You write one card") for c in fake.messages.calls), "nothing may be written before approval"
    # approved run
    assert run("--cost-cap", "0.01", "--approve-cost") == 0
    news = json.loads(refresh.NEWS.read_text())
    titles = [i["title"] for i in news["items"]]
    print("Weekly items:", *titles, sep="\n  ")
    assert not any("GovCloud" in t for t in titles), "GovCloud must be ignored"
    assert not any("customer story" in t.lower() for t in titles), "only Tim's blog sections"
    assert not any("Java4Shell" in t for t in titles), "Trust advisories are no longer cards"
    assert any(t.startswith("CrowdStrike to Acquire Zscaler") for t in titles), "zscaler.com press release expected"
    assert not any("Exact Data Match" in t for t in titles), "re-edited old press release must be ignored"
    claude = next(i for i in news["items"] if "Claude" in i["title"])
    assert claude["check"]["status"] == "verified" and all("9.9" not in b for b in claude["bullets"]), "unsupported bullet must be removed"
    assert claude["section"] == "DLP"
    sase = next(i for i in news["items"] if "SASE Vendors" in i["title"])
    assert sase["competitive"] and sase["competitive"]["sourceUrl"] is None, "competitive comes from the source, no Palo Alto link"
    assert not any(i.get("competitive") for i in news["items"] if "SASE" not in i["title"])
    assert any(i["title"].startswith("Other ZIA updates") and i.get("digest") for i in news["items"]), "digest card expected in ZIA"
    hl = [i for i in news["items"] if i["highlight"]]
    assert 0 < len(hl) <= refresh.HIGHLIGHTS_PER_WEEK * 2 and not any(i.get("digest") for i in hl)
    assert news["latestRun"]["headline"] == "Test headline"
    # Data Center tab rules
    mc = news["myClouds"]
    by_title = {p["title"]: p for p in mc["posts"]}
    print("Data Center posts:", *[f"{p['section']:8} impact={p['customerImpact']!s:5} {p['tier']:9} {p['title']}" for p in mc["posts"]], sep="\n  ")
    assert "New York IV  Datacenter Scheduled Maintenance - Service Expansion" in {p["title"] for p in mc["posts"]} or \
        any(p["datacenter"] == "New York IV" for p in mc["posts"]), "New York IV expansion is kept"
    assert not any("Chicago II" in t for t in by_title), "secondary data center expansion is dropped"
    boston = next(p for p in mc["posts"] if p["datacenter"] == "Boston I")
    assert boston["customerImpact"] and boston["tier"] == "secondary", "secondary data center outage with impact is kept"
    assert not any("Dallas" in t for t in by_title), "other data centers are dropped"
    assert not any("Administration UI" in t for t in by_title), "resolved posts drop off"
    assert not any("Old Flaw" in t for t in by_title), "advisories older than 30 days drop off"
    assert not any("other clouds" in t for t in by_title), "other clouds only: dropped"
    assert not any("Reporting delays" in t for t in by_title), "window ended days ago but never closed: dropped"
    assert not any("GovCloud" in t for t in by_title)
    ip = next(p for p in mc["posts"] if "IP Address" in p["title"])
    assert ip["customerImpact"] and ip["section"] == "event"
    sec = next(p for p in mc["posts"] if "Java4Shell" in p["title"])
    assert sec["section"] == "security" and sec["clouds"] == ["zscalertwo.net", "private.zscaler.com"]
    assert mc["releases"][0]["lastDeployed"] == DD(3), "deployment date must come from the link"
    report = (refresh.RUNS / "last-report.md").read_text()
    assert "Security Trust Posts" in report and "GovCloud items ignored: 1" in report and "Palo Alto" not in report
    # second run: nothing new -> Data Center refresh only, no duplicate cards
    n_before = len(news["items"])
    assert run() == 0
    assert len(json.loads(refresh.NEWS.read_text())["items"]) == n_before
    # data-center-only run
    assert run("--data-center-only") == 0
    print("weekly: ok")
    shutil.rmtree(tmp)


def test_backfill():
    tmp, fake = setup()
    since, until = DD(50), DD(30)
    # existing weekly item must not be duplicated by the backfill
    news = json.loads(refresh.NEWS.read_text())
    news["items"] = [{"id": "x", "title": "Backfill Product Post", "url": "https://www.zscaler.com/blogs/product-insights/backfill-product-post/",
                      "published": DD(31), "category": "announcements", "check": {"note": ""}},
                     {"id": "y", "title": "Another ZPA note already on the site", "category": "release-notes", "check": {"note": ""}, "published": DD(2),
                      "url": "https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-01&id=other"}]
    refresh.NEWS.write_text(json.dumps(news))
    n_calls = len(fake.messages.calls)
    assert run("--backfill", since, until, "--stage", "estimate", "--name", "test") == 0
    plan = json.loads((refresh.RUNS / "backfill" / "test-plan.json").read_text())
    titles = [c["title"] for c in plan["cards"]] + [c["title"] for c in plan["digests"]]
    print("Backfill plan:", *titles, sep="\n  ")
    assert not any("Threat" in t for t in titles), "no ThreatLabz in the backfill"
    assert not any("Customer Story" in t for t in titles) and not any("Re-edited" in t for t in titles)
    assert "Backfill Product Post" not in titles, "already on the site"
    assert {"Backfill Best Practice", "Backfill Company News", "Zscaler Launches Backfill Platform", "Feed Product Post", "Gap Product Post"} <= set(titles), titles
    assert not any(t.startswith("Old ") for t in titles)
    assert sum(1 for t in titles if t.startswith("ZPA feature")) == 8, "a release note already on the site must not hide the others on the same page"
    assert not any(c["system"][0]["text"].startswith("You write one card") for c in fake.messages.calls[n_calls:]), "estimate writes nothing"
    assert not (tmp / "site" / "data" / "backfill-test.json").exists()
    rep = (refresh.RUNS / "backfill" / "test-report.md").read_text()
    assert "Step 1 of 2" in rep and "Estimated cost" in rep
    news_before = refresh.NEWS.read_text()
    assert run("--backfill", since, until, "--stage", "write", "--name", "test") == 0
    out = json.loads((tmp / "site" / "data" / "backfill-test.json").read_text())
    items = out["items"]
    assert items and all(i["backfill"] for i in items) and refresh.NEWS.read_text() == news_before, "backfill never touches news.json"
    assert not any("ZPA feature 3" == i["title"] for i in items), "Layer 1 failure is held, not published"
    held = json.loads((refresh.RUNS / "backfill" / "test-held.json").read_text())["items"]
    assert any(h["title"] == "ZPA feature 3" and "Layer 1" in h["reason"] for h in held) and len(held) == 1, held
    assert not any(c["system"][0]["text"].startswith("You are an independent fact-checker") for c in fake.messages.calls[n_calls:]), "no AI fact-check in the backfill"
    weeks = {}
    for i in items:
        if i["highlight"]:
            k = refresh.week_of(dt.date.fromisoformat(i["published"]))
            weeks[k] = weeks.get(k, 0) + 1
    assert weeks and max(weeks.values()) <= refresh.HIGHLIGHTS_PER_WEEK
    assert any(i.get("digest") and "ZPA" in i["title"] for i in items), "digest lines per section per week"
    rep = (refresh.RUNS / "backfill" / "test-report.md").read_text()
    assert "Step 2 of 2" in rep
    # the weekly per-week limit counts backfilled cards too
    assert any(i.get("backfill") for i in refresh.all_existing_items(json.loads(news_before)))
    print("backfill: ok · cost $%.2f" % refresh.USAGE.total())
    shutil.rmtree(tmp)


if __name__ == "__main__":
    test_unit_rules()
    test_weekly()
    test_backfill()
    print("\nALL CHECKS PASSED")
