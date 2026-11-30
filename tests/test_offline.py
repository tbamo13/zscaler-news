"""Offline end-to-end test of scripts/refresh.py: no network, no Claude.
Feeds are small fixtures; Claude is replaced by a stand-in that returns valid structured output.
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

FIX = Path(__file__).parent / "fixtures"
NOW = dt.datetime.now(dt.timezone.utc)
D = lambda days: (NOW - dt.timedelta(days=days)).strftime("%a, %d %b %Y 08:00:00 GMT")  # noqa: E731
DD = lambda days: (NOW - dt.timedelta(days=days)).date().isoformat()  # noqa: E731

HELP_FEED = f"""<?xml version="1.0"?><rss version="2.0"><channel><title>Release Upgrade Summary</title>
<item><title>DLP and Malware Support for Claude</title>
<link>https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&amp;deployment_date={DD(3)}&amp;id=1</link>
<description>&lt;p&gt;You can create DLP and Malware Scanning policies for Claude under the Gen AI category. To onboard your Claude application, go to Data Security &amp;gt; DSPM &amp;gt; SaaS Application Tenants.&lt;/p&gt;</description>
<pubDate>{D(2)}</pubDate></item>
<item><title>Filter SaaS Security Insights Logs for Deleted Activity</title>
<link>https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&amp;deployment_date={DD(3)}&amp;id=2</link>
<description>The Is Deleted filter is added to SaaS Security Insights Logs.</description><pubDate>{D(3)}</pubDate></item>
</channel></rss>"""

BLOG_FEED = f"""<?xml version="1.0"?><rss version="2.0"><channel><title>Blog</title>
<item><title>What's New in GovCloud: November Zscaler Product Updates</title>
<link>https://www.zscaler.com/blogs/product-insights/whats-new-govcloud-november</link><description>GovCloud roundup</description><pubDate>{D(4)}</pubDate></item>
<item><title>New ThreatLabz research on ransomware</title>
<link>https://www.zscaler.com/blogs/security-research/ransomware-2026</link><description>Data theft rose more than 275% to 896.2 terabytes.</description><pubDate>{D(5)}</pubDate></item>
</channel></rss>"""

IR_FEED = f"""<?xml version="1.0"?><rss version="2.0"><channel><title>IR</title>
<item><title>Zscaler Announces First Quarter Fiscal Year 2027 Financial Results</title>
<link>https://ir.zscaler.com/news-releases/news-release-details/q1</link><description>Revenue grew 20% to $949.3 million.</description><pubDate>{D(6)}</pubDate></item>
</channel></rss>"""

TRUST_ADV = f"""<?xml version="1.0"?><rss version="2.0"><channel><title>Trust</title>
<item><title>Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK - zscaler.net, zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net, zdxcloud.net</title>
<link>https://trust.zscaler.com/zscaler.net/posts/32751</link><description>Zscaler has patched or is patching its systems against CVE-2026-114938, a Java4Shell flaw in OpenJDK, and has found no evidence of abuse in its cloud environments.</description><pubDate>{D(4)}</pubDate></item>
<item><title>Maintenance only for other clouds - zscaler.net, zscloud.net</title>
<link>https://trust.zscaler.com/zscaler.net/posts/1</link><description>Other clouds.</description><pubDate>{D(4)}</pubDate></item>
</channel></rss>"""

SITEMAP = f"""<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://www.zscaler.com/press/crowdstrike-acquire-zscaler</loc><lastmod>{DD(6)}T10:44:05+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/press/old-release-re-edited</loc><lastmod>{DD(5)}T09:19:41+00:00</lastmod></url>
<url><loc>https://www.zscaler.com/press/featured</loc><lastmod>{DD(1)}T00:00:00+00:00</lastmod></url>
</urlset>"""
NEWDATE = (NOW - dt.timedelta(days=6)).strftime("%B %d, %Y").replace(" 0", " ")

PAGES = {
    "https://www.zscaler.com/press/crowdstrike-acquire-zscaler":
        f"<html><body><main><h1>CrowdStrike to Acquire Zscaler, Bringing Network Security and Zero Trust to the Falcon Platform</h1><p>{NEWDATE}</p><p>CrowdStrike announced it will acquire Zscaler.</p></main></body></html>",
    "https://www.zscaler.com/press/old-release-re-edited":
        "<html><body><main><h1>Zscaler Extends Cloud DLP Service With Inline Exact Data Match</h1><p>October 22, 2018</p><p>Old news.</p></main></body></html>",
    "https://www.zscaler.com/blogs/security-research/ransomware-2026":
        "<html><body><article><h1>Ransomware</h1><p>Ransomware data theft increased more than 275% year over year, reaching 896.2 terabytes of exfiltrated data. Manager-level titles and above accounted for 62% of victims.</p></article></body></html>",
    "https://ir.zscaler.com/news-releases/news-release-details/q1":
        "<html><body><main><p>Revenue grew 20% to $949.3 million. Enters into definitive agreement to be acquired by CrowdStrike.</p></main></body></html>",
}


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
        return Resp(HELP_FEED, ctype="text/xml") if "/zia/release-upgrade-summary" in url else Resp("", 404)
    if url == refresh.sources.BLOG_FEED:
        return Resp(BLOG_FEED, ctype="text/xml")
    if url == refresh.sources.IR_FEED:
        return Resp(IR_FEED, ctype="text/xml")
    if url == refresh.sources.TRUST_FEED:
        return Resp(TRUST_ADV, ctype="text/xml")
    if url == refresh.sources.TRUST_ALL_FEED:
        return Resp((FIX / "trust-feed.xml").read_bytes(), ctype="text/xml")
    if url == refresh.sources.SITEMAP:
        return Resp(SITEMAP, ctype="text/xml")
    if url in PAGES:
        return Resp(PAGES[url])
    return Resp("", 404)


class FakeMessages:
    def __init__(self):
        self.calls = []

    def create(self, **kw):
        self.calls.append(kw)
        usage = SimpleNamespace(input_tokens=5000, output_tokens=800, cache_creation_input_tokens=0, cache_read_input_tokens=0,
                                server_tool_use=SimpleNamespace(web_search_requests=1 if kw.get("tools") else 0))
        sys_txt = kw["system"][0]["text"] if isinstance(kw["system"], list) else kw["system"]
        user = kw["messages"][0]["content"]
        if kw.get("tools"):  # Palo Alto research
            cit = SimpleNamespace(url="https://www.paloaltonetworks.com/sase/example", title="Example", cited_text="Example capability statement.")
            return SimpleNamespace(content=[SimpleNamespace(type="text", text="They say: Example capability statement.", citations=[cit])], stop_reason="end_turn", usage=usage)
        if sys_txt.startswith("You triage"):
            keys = [json.loads(l)["key"] for l in user.split("\n")[1:] if l.strip()]
            titles = {json.loads(l)["key"]: json.loads(l)["title"] for l in user.split("\n")[1:] if l.strip()}
            dec = []
            for k in keys:
                t = titles[k]
                action = "digest" if "Filter SaaS" in t else "card"
                dec.append({"key": k, "action": action, "section": ("DLP" if "Claude" in t else "ZIA") if ("Claude" in t or "Filter" in t) else "None", "category": "threatlabz" if "ThreatLabz" in t else ("corporate" if ("Financial" in t or "CrowdStrike" in t) else ("advisories" if "Java4Shell" in t else "release-notes")),
                            "products": ["ZIA"] if "Claude" in t or "Filter" in t else [], "highlight": "Claude" in t,
                            "competitive_candidate": "ThreatLabz" in t, "reason": "test"})
            out = {"decisions": dec, "headline": "Test headline"}
        elif sys_txt.startswith("You write one card"):
            if "Claude" in user:
                out = {"summary": "ZIA now supports DLP and Malware Scanning policies for Claude.", "bullets": ["Onboard under Data Security > DSPM > SaaS Application Tenants.", "Available since version 9.9."],
                       "applies": "Example: a hospital using Claude can scan that tenant.", "competitive_line": "", "pan_evidence_index": -1, "low_confidence": []}
            elif "Java4Shell" in user:
                assert "Clouds affected (from the advisory title)" in user
                out = {"summary": "Zscaler patched its systems against CVE-2026-114938.", "bullets": ["Applies to CVE-2026-114938."], "applies": "Example: patch your OpenJDK.",
                       "competitive_line": "", "pan_evidence_index": -1, "low_confidence": []}
            elif "CrowdStrike to Acquire" in user:
                assert "zscaler.com/press" in user
                out = {"summary": "CrowdStrike announced it will acquire Zscaler.", "bullets": ["CrowdStrike will acquire Zscaler."], "applies": "Example: share the release.",
                       "competitive_line": "", "pan_evidence_index": -1, "low_confidence": []}
            elif "Financial" in user:
                out = {"summary": "Zscaler reported Q1 results and a CrowdStrike agreement.", "bullets": ["Revenue grew 20% to $949.3 million."], "applies": "Example: share the release.",
                       "competitive_line": "", "pan_evidence_index": -1, "low_confidence": []}
            else:
                out = {"summary": "ThreatLabz found data theft rose more than 275%.", "bullets": ["896.2 terabytes exfiltrated.", "62% of victims were managers or above."],
                       "applies": "Example: frame exfiltration risk.", "competitive_line": "Palo Alto says: Example capability statement.", "pan_evidence_index": 0, "low_confidence": []}
        elif sys_txt.startswith("You are an independent fact-checker"):
            card = json.loads(user.split("CARD:\n", 1)[1].split("\n\nMETADATA", 1)[0])
            assert "METADATA (from Zscaler's own feed; trusted)" in user, "fact-checker must get the feed metadata"
            out = {"summary_supported": True, "summary_issue": "", "applies_ok": True, "applies_issue": "", "competitive_supported": True, "competitive_issue": "",
                   "bullets": [{"index": i, "supported": "9.9" not in b, "issue": "version not in source" if "9.9" in b else ""} for i, b in enumerate(card["bullets"])]}
        else:
            raise AssertionError("unexpected call")
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=json.dumps(out), citations=None)], stop_reason="end_turn", usage=usage)


def main():
    tmp = Path(tempfile.mkdtemp())
    (tmp / "site" / "data").mkdir(parents=True)
    (tmp / "site" / "data" / "news.json").write_text('{"schema":1,"updated":null,"latestRun":null,"items":[]}')
    refresh.ROOT, refresh.NEWS = tmp, tmp / "site" / "data" / "news.json"
    refresh.RUNS = tmp / "runs"
    refresh.STATE, refresh.HELD = refresh.RUNS / "state.json", refresh.RUNS / "held.json"
    refresh.SESSION.get = fake_get
    fake = SimpleNamespace(messages=FakeMessages())
    refresh.make_client = lambda: fake
    sys.argv = ["refresh.py"]
    assert refresh.main() == 0

    news = json.loads(refresh.NEWS.read_text())
    titles = [i["title"] for i in news["items"]]
    print("Items:", *titles, sep="\n  ")
    assert not any("GovCloud" in t for t in titles), "GovCloud must be ignored"
    adv = next(i for i in news["items"] if "Java4Shell" in i["title"])
    assert adv["title"] == "Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK", adv["title"]
    assert "zscalertwo.net" in adv["clouds"] and len(adv["clouds"]) == 6
    assert not any("other clouds" in t for t in titles), "advisories for other clouds only must be dropped"
    assert any(t.startswith("CrowdStrike to Acquire Zscaler") for t in titles), "zscaler.com press release expected"
    assert not any("Exact Data Match" in t for t in titles), "re-edited old press release must be ignored"
    claude = next(i for i in news["items"] if "Claude" in i["title"])
    assert claude["check"]["status"] == "verified" and all("9.9" not in b for b in claude["bullets"]), "unsupported bullet must be removed"
    tl = next(i for i in news["items"] if "ThreatLabz" in i["title"])
    assert tl["competitive"] and tl["competitive"]["sourceUrl"].startswith("https://www.paloaltonetworks.com"), "competitive line needs a PAN link"
    assert any(i["title"].startswith("Other ZIA updates") and i["section"] == "ZIA" for i in news["items"]), "digest card expected in ZIA"
    assert claude["section"] == "DLP", "triage section must be kept"
    assert next(i for i in news["items"] if "Financial" in i["title"])["section"] is None
    assert news["myClouds"]["releases"][0]["lastDeployed"] == DD(3), "deployment date must come from the link"
    assert news["latestRun"]["headline"] == "Test headline"
    report = (refresh.RUNS / "last-report.md").read_text()
    assert "Your clouds & New York data centers" in report and "GovCloud items ignored: 1" in report
    print("\nReport preview:\n" + report[:1500])
    # second run: nothing new -> callout-only refresh, no duplicate cards
    n_before = len(news["items"])
    assert refresh.main() == 0
    assert len(json.loads(refresh.NEWS.read_text())["items"]) == n_before
    print("\nALL CHECKS PASSED · calls:", len(fake.messages.calls), "· est. cost $%.2f" % refresh.USAGE.total())
    shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
