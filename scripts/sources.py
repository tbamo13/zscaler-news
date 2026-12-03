"""Where the weekly job looks for news. Zscaler-authored sources only.

Release-note feeds were taken from Zscaler's own RSS index (https://help.zscaler.com/rss) on 2026-11-30.
One cloud per product is enough: Zscaler publishes the same features to each cloud, so adding more clouds
would only create duplicates. Where Zscaler publishes per-cloud feeds, Tim's customers' clouds are used
(zscalertwo.net for ZIA, private.zscaler.com for ZPA). {year} is filled in with the current year at run time.
"""

HELP = "https://help.zscaler.com/rss-feed"

# (product label shown in the app, feed path under /rss-feed/, release summary page slug)
RELEASE_NOTE_FEEDS = [
    ("ZIA", "zia/release-upgrade-summary-{year}/zscalertwo.net", "zia/release-upgrade-summary-{year}"),
    ("Endpoint DLP", "zia/zscaler-endpoint-dlp-release-summary-{year}/Windows", "zia/zscaler-endpoint-dlp-release-summary-{year}"),
    ("ZPA", "zpa/release-upgrade-summary-{year}/private.zscaler.com", "zpa/release-upgrade-summary-{year}"),
    ("ZPA App Connector", "zpa/app-connector-release-summary-{year}/private.zscaler.com", "zpa/app-connector-release-summary-{year}"),
    ("ZPA Private Service Edge", "zpa/zpa-private-service-edge-release-summary-{year}/private.zscaler.com", "zpa/zpa-private-service-edge-release-summary-{year}"),
    ("ZPA Network Connector", "zpa/network-connector-release-summary-{year}/private.zscaler.com", "zpa/network-connector-release-summary-{year}"),
    ("ZPA Private Cloud Controller", "zpa/private-cloud-controller-release-summary-{year}/private.zscaler.com", "zpa/private-cloud-controller-release-summary-{year}"),
    ("ZDX", "zdx/release-upgrade-summary-{year}/zdxcloud.net", "zdx/release-upgrade-summary-{year}"),
    ("Client Connector", "zscaler-client-connector/release-upgrade-summary-{year}/mobile.zscalertwo.net", "zscaler-client-connector/release-upgrade-summary-{year}"),
    ("Client Connector (Windows)", "zscaler-client-connector/client-connector-app-release-summary-{year}/Windows", "zscaler-client-connector/client-connector-app-release-summary-{year}"),
    ("Client Connector (macOS)", "zscaler-client-connector/client-connector-app-release-summary-{year}/macOS", "zscaler-client-connector/client-connector-app-release-summary-{year}"),
    ("Client Connector (iOS)", "zscaler-client-connector/client-connector-app-release-summary-{year}/iOS", "zscaler-client-connector/client-connector-app-release-summary-{year}"),
    ("Client Connector (Android)", "zscaler-client-connector/client-connector-app-release-summary-{year}/Android", "zscaler-client-connector/client-connector-app-release-summary-{year}"),
    ("Client Connector (ChromeOS)", "zscaler-client-connector/client-connector-app-release-summary-{year}/ChromeOS", "zscaler-client-connector/client-connector-app-release-summary-{year}"),
    ("Client Connector (Linux)", "zscaler-client-connector/client-connector-app-release-summary-{year}/Linux", "zscaler-client-connector/client-connector-app-release-summary-{year}"),
    ("ZDX Module", "zscaler-client-connector/zdx-module-release-summary-{year}/Windows", "zscaler-client-connector/zdx-module-release-summary-{year}"),
    ("Zero Trust Cloud", "zero-trust-cloud/release-upgrade-summary-{year}/connector.zscalertwo.net", "zero-trust-cloud/release-upgrade-summary-{year}"),
    ("Zero Trust Cloud VDI", "zero-trust-cloud/zscaler-client-connector-vdi-release-summary-{year}/Windows", "zero-trust-cloud/zscaler-client-connector-vdi-release-summary-{year}"),
    ("Zero Trust Branch", "zero-trust-branch/release-upgrade-summary-{year}/goairgap.com", "zero-trust-branch/release-upgrade-summary-{year}"),
    ("Microsegmentation", "microsegmentation/release-upgrade-summary-{year}/Microsegmentation", "microsegmentation/release-upgrade-summary-{year}"),
    ("DSPM", "dspm/release-upgrade-summary-{year}/app.zsdpc.net", "dspm/release-upgrade-summary-{year}"),
    ("Risk360", "risk360/release-upgrade-summary-{year}/zscalerrisk.net", "risk360/release-upgrade-summary-{year}"),
    ("Agentic SOC", "agentic-soc/release-upgrade-summary-{year}/Agentic-SOC", "agentic-soc/release-upgrade-summary-{year}"),
    ("Exposure Management", "aem/release-upgrade-summary-{year}/app.avalor.io", "aem/release-upgrade-summary-{year}"),
    ("Unified Vulnerability Management", "uvm/release-upgrade-summary-{year}/app.avalor.io", "uvm/release-upgrade-summary-{year}"),
    ("Identity Protection", "identity-protection/release-upgrade-summary-{year}/app.avalor.io", "identity-protection/release-upgrade-summary-{year}"),
    ("ITDR", "itdr/release-upgrade-summary-{year}/illusionblack.com", "itdr/release-upgrade-summary-{year}"),
    ("Deception", "deception/release-upgrade-summary-{year}/illusionblack.com", "deception/release-upgrade-summary-{year}"),
    ("AI Asset Management", "ai-asset-mgmt/release-upgrade-summary-{year}/AI-Asset-Management", "ai-asset-mgmt/release-upgrade-summary-{year}"),
    ("Secure Access to AI Apps", "secure-ai-users/release-upgrade-summary-{year}/Secure-Access-to-AI-Apps", "secure-ai-users/release-upgrade-summary-{year}"),
    ("Secure AI Apps & Infrastructure", "secure-ai-apps-infra/release-upgrade-summary-{year}/Secure-AI-Apps-&-Infrastructure", "secure-ai-apps-infra/release-upgrade-summary-{year}"),
    ("Workflow Automation", "workflow-automation/release-upgrade-summary-{year}/Zscaler-Automation", "workflow-automation/release-upgrade-summary-{year}"),
    ("Authentication Service", "authentication-service/release-upgrade-summary-{year}/zslogin.net", "authentication-service/release-upgrade-summary-{year}"),
    ("Zscaler Cellular", "zscaler-cellular/release-upgrade-summary-{year}/admin.ztsim.com", "zscaler-cellular/release-upgrade-summary-{year}"),
    ("ZSDK", "zsdk/release-upgrade-summary-{year}/ZSDK", "zsdk/release-upgrade-summary-{year}"),
]

# ---- Product Updates tab sections (Tim's portfolio view, 2026-11-30) ----
SECTIONS = ["ZIA", "ZPA", "ZDX", "Client Connector", "Browser", "DLP", "SecOps", "Branch", "Cloud & Workloads",
            "AI Security", "Identity", "Other products"]
SECTION_GUIDE = {
    "ZIA": "Zscaler Internet Access: secure web gateway, firewall, DNS, SSL/TLS inspection, sandbox, URL filtering",
    "ZPA": "Zscaler Private Access, App Connector, Private Service Edge, Network Connector, Private Cloud Controller, Privileged Remote Access",
    "ZDX": "Zscaler Digital Experience and the ZDX module",
    "Client Connector": "Zscaler Client Connector on every platform, Client Connector portal",
    "Browser": "Zero Trust Browser, Cloud Browser Isolation",
    "DLP": "Data Loss Prevention, Endpoint DLP, DSPM, CASB, SSPM, data at rest scanning, Workflow Automation",
    "SecOps": "Agentic SOC, Exposure Management, Unified Vulnerability Management, Risk360, Deception, ITDR, Identity Protection",
    "Branch": "Zero Trust Branch",
    "Cloud & Workloads": "Zero Trust Cloud (Cloud Connector, Branch Connector), Microsegmentation, workload protection",
    "AI Security": "AI Security, Secure Access to AI Apps, Secure AI Apps & Infrastructure, AI Asset Management, AI Guard",
    "Identity": "Authentication Service (ZIdentity)",
    "Other products": "anything else (ZSDK, Zscaler Cellular, platform-wide items)",
}
# Default section for each release-note feed (triage can move an item, e.g. a DLP feature in the ZIA feed goes to DLP)
FEED_SECTION = {
    "ZIA": "ZIA", "Endpoint DLP": "DLP", "ZPA": "ZPA", "ZPA App Connector": "ZPA", "ZPA Private Service Edge": "ZPA",
    "ZPA Network Connector": "ZPA", "ZPA Private Cloud Controller": "ZPA", "ZDX": "ZDX", "ZDX Module": "ZDX",
    "Client Connector": "Client Connector", "Client Connector (Windows)": "Client Connector", "Client Connector (macOS)": "Client Connector",
    "Client Connector (iOS)": "Client Connector", "Client Connector (Android)": "Client Connector",
    "Client Connector (ChromeOS)": "Client Connector", "Client Connector (Linux)": "Client Connector",
    "Zero Trust Cloud": "Cloud & Workloads", "Zero Trust Cloud VDI": "Cloud & Workloads", "Microsegmentation": "Cloud & Workloads",
    "Zero Trust Branch": "Branch", "DSPM": "DLP", "Workflow Automation": "DLP", "Risk360": "SecOps", "Agentic SOC": "SecOps",
    "Exposure Management": "SecOps", "Unified Vulnerability Management": "SecOps", "Identity Protection": "SecOps",
    "ITDR": "SecOps", "Deception": "SecOps", "AI Asset Management": "AI Security", "Secure Access to AI Apps": "AI Security",
    "Secure AI Apps & Infrastructure": "AI Security", "Authentication Service": "Identity", "Zscaler Cellular": "Other products",
    "ZSDK": "Other products",
}

# Blog posts. Only these sections are read (Tim, 2026-12-01); the path decides the starting category.
# Weekly runs: Product Insights, Company News, Cybersecurity Best Practices, plus Security Research (ThreatLabz) for Threat Insights.
# Backfill: the same minus Security Research.
BLOG_FEED = "https://www.zscaler.com/blogs/feeds"
BLOG_PATH_CATEGORY = {
    "product-insights": "announcements",
    "company-news": "corporate",
    "cybersecurity-best-practices": "announcements",
    "security-research": "threatlabz",
}
BACKFILL_BLOG_SECTIONS = ("product-insights", "company-news", "cybersecurity-best-practices")
BLOG_SECTION_FEED = "https://www.zscaler.com/blogs/feeds/{section}"  # each section's own feed: its 50 latest posts
BLOG_PATH = "/blogs/"

IR_FEED = "https://ir.zscaler.com/rss/news-releases.xml"  # press releases (blocks cloud IPs with HTTP 403; kept as a backup)
# zscaler.com/press carries the same press releases and is readable; found through the public sitemap
SITEMAP = "https://www.zscaler.com/sitemap.xml"
PRESS_PATH = "/press/"
PRESS_MAX_PAGES = 40  # sitemap "lastmod" includes edits to old releases, so each page's own publish date is checked
BACKFILL_MAX_PAGES = 1500  # backfill reads every blog/press page edited since the window start (no AI cost)

# ---- Tim's customers' clouds and data centers (2026-11-30, data center rules 2026-12-01) ----
MY_CLOUDS = ("zscalertwo.net", "zscalerthree.net", "private.zscaler.com", "zpatwo.net")
# Primary: every qualifying event. Names verified on config.zscaler.com for zscalertwo.net and zscalerthree.net (2026-12-01).
PRIMARY_DATACENTERS = {
    "New York III": (r"\bNew\s+York\s+(?:III|3)\b", r"\bNYC3\b"),
    "New York IV": (r"\bNew\s+York\s+(?:IV|4)\b", r"\bNYC4\b"),
    "New York": (r"\bNew\s+York\b", r"\bNYC\d*\b"),  # a New York post that doesn't name III or IV
}
# Secondary: only big issues (unplanned outages with customer impact, or large maintenance with downtime).
SECONDARY_DATACENTERS = {
    "Chicago II": (r"\bChicago\s+(?:II|2)\b", r"\bCHI2\b"),
    "Chicago": (r"\bChicago(?:\s+(?:I|1))?\b", r"\bCHI1?\b"),
    "Washington DC IV": (r"\bWashington(?:\s+D\.?C\.?)?\s+(?:IV|4)\b", r"\bWAS4\b"),
    "Washington DC": (r"\bWashington(?:\s+D\.?C\.?)?(?:\s+(?:I|1))?\b", r"\bWAS1?\b"),
    "Boston I": (r"\bBoston(?:\s+(?:I|1))?\b", r"\bBOS1?\b"),
}
TRUST_ALL_FEED = "https://trust.zscaler.com/rss-feed"  # maintenance, incidents and advisories with start/end times and status
ADVISORY_DAYS = 30  # Trust advisories have no open/closed status; they stay this long after Zscaler posts them

# Latest release deployment per customer cloud (dates differ by cloud)
CLOUD_RELEASE_FEEDS = [
    ("ZIA", "zscalertwo.net", "zia/release-upgrade-summary-{year}/zscalertwo.net", "zia/release-upgrade-summary-{year}"),
    ("ZIA", "zscalerthree.net", "zia/release-upgrade-summary-{year}/zscalerthree.net", "zia/release-upgrade-summary-{year}"),
    ("ZPA", "private.zscaler.com", "zpa/release-upgrade-summary-{year}/private.zscaler.com", "zpa/release-upgrade-summary-{year}"),
    ("ZPA", "zpatwo.net", "zpa/release-upgrade-summary-{year}/zpatwo.net", "zpa/release-upgrade-summary-{year}"),
]

# ---- GovCloud is ignored (Tim's customers are not on GovCloud, 2026-11-30) ----
GOV_PATTERNS = (r"gov ?cloud", r"\bfedramp\b", r"zscalergov", r"zpagov", r"\bgovernment cloud\b")
GOV_HOSTS = ("zscaler.us",)  # help.zscaler.us is the GovCloud help portal

# Hosts a card's source link may point to. Anything else is rejected.
ZSCALER_HOSTS = ("zscaler.com",)


def host_allowed(host: str, allowed) -> bool:
    host = (host or "").lower().split(":")[0]
    return any(host == h or host.endswith("." + h) for h in allowed)


def is_gov(*texts: str) -> bool:
    import re
    t = " ".join(texts).lower()
    return any(re.search(p, t) for p in GOV_PATTERNS)


def clouds_in_title(title: str) -> list[str]:
    """Trust posts end with ' - cloud1, cloud2, ...'."""
    if " - " not in title:
        return []
    return [c.strip() for c in title.rsplit(" - ", 1)[1].split(",") if c.strip()]


def datacenter_of(text: str):
    """Return (name, tier) for the first Tim data center named in the text, else (None, None)."""
    import re
    for tier, table in (("primary", PRIMARY_DATACENTERS), ("secondary", SECONDARY_DATACENTERS)):
        for name, pats in table.items():
            if any(re.search(p, text) for p in pats):
                return name, tier
    return None, None
