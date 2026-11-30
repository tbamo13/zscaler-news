# Zscaler News & Updates

A weekly briefing on Zscaler release notes, product announcements, ThreatLabz research, corporate news and service advisories, with competitive highlights against Palo Alto Networks and a callout for the clouds and data centers Tim's customers use.

Live site: **https://news.timzscaler.com**

## What's on the site

- **This week** (navy panel) and **Competitive edge** (Palo Alto callouts) sit above four tabs:
  1. **Product Updates**, in sections: ZIA, ZPA, ZDX, Client Connector, Browser, DLP, SecOps, Branch, Cloud & Workloads, AI Security, Identity, Other products
  2. **Corporate News**
  3. **Threat Insights** (ThreatLabz)
  4. **Data Center Alerts and Updates**: your clouds (zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net) and New York data centers from the Trust portal, the latest release deployed to each cloud, and service advisory cards
- Links straight to a tab: `#product`, `#corporate`, `#threats`, `#datacenters`.

## How it works

1. **Every Sunday at 8:00 PM Eastern** (or when you press **Refresh now** on the site), the `Weekly refresh` job:
   - reads Zscaler's own sources: help.zscaler.com release notes for every product, zscaler.com blogs, zscaler.com press releases (found through the site's sitemap, because ir.zscaler.com blocks automated access) and trust.zscaler.com advisories;
   - **ignores GovCloud and FedRAMP items** (customers are not on GovCloud);
   - asks Claude Opus 5.5 (high effort) to decide which items get their own card, which roll into a per-product digest, and which to skip;
   - writes each card from the full source text only (summary, technical bullets, "How does this apply", and a competitive line on bigger updates);
   - checks every card in code (links, dates, every number, version and CVE must appear on the source page), and runs a separate AI fact-check when a trigger applies (competitive, corporate, ThreatLabz, availability/licensing/pricing language, weekly highlights, a failed code check, or the writer's own low confidence);
   - refreshes the **Your clouds & New York data centers** callout straight from Zscaler's Trust portal (no AI).
2. It opens a **pull request** with a readable report. Nothing goes live until you **Merge** it. Close it without merging to reject the week.
3. Merging publishes the site through the `Publish site` job.

## Authentication

No API key is stored anywhere. Each run exchanges GitHub's short-lived identity token for short-lived Claude API access through Anthropic Workload Identity Federation. The rule `zscaler-news-main` in the Claude Console only accepts runs from `tbamo13/zscaler-news` on the `main` branch.

## Settings you might change

| What | Where |
|---|---|
| Your clouds and data centers | `MY_CLOUDS`, `MY_DATACENTER_PATTERNS` in `scripts/sources.py` |
| GovCloud filter | `GOV_PATTERNS` in `scripts/sources.py` |
| Release-note feeds | `RELEASE_NOTE_FEEDS` in `scripts/sources.py` |
| Product sections and what goes in each | `SECTIONS`, `SECTION_GUIDE`, `FEED_SECTION` in `scripts/sources.py` |
| Model, effort, weekly card limit | top of `scripts/refresh.py` |
| Schedule | `.github/workflows/refresh.yml` |

## Refresh options

On the **Run workflow** page (the site's Refresh now button):
- **Fact-check every card**: ignores the trigger rules for that run.
- **Effort comparison**: also writes the week's cards at medium effort and saves a side-by-side report in `runs/` (one-time cost check).
- **Look back N days**: rebuild from further back than the last run.

## Email digest

After you merge a weekly pull request and the site publishes, `.github/workflows/digest.yml` emails the week's digest (highlights, competitive edge vs. Palo Alto, your clouds and New York data centers). It's built by `scripts/digest.py` from the approved `news.json` only, with no AI step. It sends only when the publish brought in a new weekly run, so design changes and re-publishes don't send anything. Run **Email digest** by hand to resend this week's.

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
