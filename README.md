# Zscaler News & Updates

A weekly briefing on Zscaler release notes, product announcements, ThreatLabz research and corporate news, plus a Data Center tab for the clouds and data centers Tim's customers use. Zscaler-authored sources only.

Live site: **https://news.timzscaler.com**

## What's on the site

- **Highlights from the last 4 weeks** (top panel): the latest week as boxes, the 3 weeks before it as compact rows. 8 highlights per Sunday-to-Saturday week (two rows of 4), by Zscaler's publish date.
- **Competitive notes**: only where Zscaler's own post compares vendors or approaches. No outside research.
- Four tabs:
  1. **Product Updates**, in sections: ZIA, ZPA, ZDX, Client Connector, Browser, DLP, SecOps, Branch, Cloud & Workloads, AI Security, Identity, Other products
  2. **Corporate News**
  3. **Threat Insights** (ThreatLabz / Security Research blogs)
  4. **Data Center Alerts and Updates**, from the Trust portal:
     - latest release deployed to zscalertwo.net, zscalerthree.net, private.zscaler.com and zpatwo.net
     - **Events that matter**: New York III and IV (downtime maintenance, performance and capacity updates, anything that could affect customers); Chicago, Chicago II, Washington DC, Washington DC IV and Boston I (major issues only); cloud-wide issues that could affect customers; IP range additions. Customer-impacting events get a coral **Customer impact** badge. Closed posts drop off at each run; open posts stay until Zscaler closes them.
     - **Security Trust Posts**: Zscaler's security advisories for your clouds from the last 30 days.
- Links straight to a tab: `#product`, `#corporate`, `#threats`, `#datacenters`.

## How it works

1. **Every Sunday at 8:00 PM Eastern** (or when you press **Refresh now** on the site), the `Weekly refresh` job:
   - reads Zscaler's own sources: help.zscaler.com release notes for every product; zscaler.com blogs (Product Insights, Company News, Cybersecurity Best Practices, Security Research); zscaler.com press releases (found through the sitemap, because ir.zscaler.com blocks automated access); and the trust.zscaler.com feed for the Data Center tab;
   - **ignores GovCloud and FedRAMP items** (customers are not on GovCloud);
   - asks Claude Opus 5.5 (high effort) to sort each item (card, release-note digest line or skip), place it in a product section and rate its importance 1–5;
   - keeps at most **25 cards per week** (all tabs together), most important first;
   - **estimates the cost; if it's over $5, it stops before writing anything and opens an issue** asking you to approve (Run workflow → tick *Approve this week's cost estimate*);
   - writes each card from the source text only (summary, technical bullets, "How does this apply", and a competitive line only when the source itself compares vendors);
   - checks every card in code (links, dates, every number, version and CVE must appear on the source page), and runs a separate AI fact-check when a trigger applies (competitive line, corporate, ThreatLabz, availability/licensing/pricing language, high importance, a failed code check, or the writer's own low confidence);
   - marks the top 8 cards per week as highlights;
   - rebuilds the Data Center tab (code applies the cloud, location and open/closed rules; Claude judges impact and size from Zscaler's wording).
2. It opens a **pull request** with a readable report. Nothing goes live until you **Merge** it. Close it without merging to reject the week.
3. Merging publishes the site through the `Publish site` job.

## Backfill (September 1 to November 15, 2026)

`Backfill` workflow, one window at a time (September, October, November 1–15), in two steps:
1. **estimate**: collects release notes, the three blog sections above (no ThreatLabz) and press releases for the window, sorts them through the Batch API (half price) and opens a draft pull request with the card count and cost estimate. Nothing is written.
2. **write** (after you approve): writes the planned cards through the Batch API, 25 per week at most, with the code check only (no AI fact-check; a card that fails the code check is held for you). The cards land in `site/data/backfill-<month>.json` on the same pull request. Merge to publish.

Backfilled cards show their dates, never show as "new since last visit", and don't trigger the email digest.

## Authentication

No API key is stored anywhere. Each run exchanges GitHub's short-lived identity token for short-lived Claude API access through Anthropic Workload Identity Federation. The rule `zscaler-news-main` in the Claude Console only accepts runs from `tbamo13/zscaler-news` on the `main` branch.

## Settings you might change

| What | Where |
|---|---|
| Your clouds and data centers | `MY_CLOUDS`, `PRIMARY_DATACENTERS`, `SECONDARY_DATACENTERS`, `ADVISORY_DAYS` in `scripts/sources.py` |
| Blog sections read | `BLOG_PATH_CATEGORY`, `BACKFILL_BLOG_SECTIONS` in `scripts/sources.py` |
| GovCloud filter | `GOV_PATTERNS` in `scripts/sources.py` |
| Release-note feeds | `RELEASE_NOTE_FEEDS` in `scripts/sources.py` |
| Product sections and what goes in each | `SECTIONS`, `SECTION_GUIDE`, `FEED_SECTION` in `scripts/sources.py` |
| Model, effort, cards per week, highlights per week, $5 cost cap | top of `scripts/refresh.py` |
| Schedule | `.github/workflows/refresh.yml` |

## Refresh options

On the **Run workflow** page (the site's Refresh now button):
- **Approve this week's cost estimate**: use after a run stopped over the $5 cap.
- **Only rebuild the Data Center tab**: no new cards.
- **Fact-check every card**: ignores the trigger rules for that run.
- **Look back N days**: rebuild from further back than the last run.

## Email digest

After you merge a weekly pull request and the site publishes, `.github/workflows/digest.yml` emails the week's digest (the latest week's highlights, competitive notes, your clouds and data centers). It's built by `scripts/digest.py` from the approved `news.json` only, with no AI step. It sends only when the publish brought in a new weekly run, so design changes and re-publishes don't send anything. Run **Email digest** by hand to resend this week's.

It sends from Gmail to the same address over `smtp.gmail.com:465` using two repository secrets (the address is kept out of this public repo):
- `DIGEST_GMAIL_ADDRESS`: the Gmail address.
- `DIGEST_GMAIL_APP_PASSWORD`: a Google app password (needs 2-Step Verification). Changing your Google password revokes it, so make a new one if that happens.

Without the secrets, the workflow skips sending and leaves a warning.

## Good to know

- **Held cards** (couldn't be confirmed) are listed in the pull request and saved in `runs/held.json`. They are never published automatically.
- **Cost** per run is estimated in each pull request; the Claude Console shows actual usage for the `zscaler-news` service account.
- **GitHub pauses scheduled jobs in public repos after 60 days without repository activity.** Merging the weekly update counts as activity. If it ever pauses, open Actions → Weekly refresh → Enable workflow.
- **Bookmarks and notes** sync to the private repo `tbamo13/zscaler-news-notes` using a fine-grained token you paste into the site on each device (Contents: Read and write on that repo only).

## Testing

`python3 tests/test_offline.py` runs the whole weekly job offline with saved feeds and a stand-in for Claude.
