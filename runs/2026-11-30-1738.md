# Zscaler News refresh · Nov 30, 2026

Window: **Nov 16 to Nov 30, 2026** · Model: Claude Opus 5.5 (effort: high) · Run `2026-11-30-1738`

**Headline:** Outlook DLP add-in, Endpoint Context, Java4Shell response, ZIA restore window change

| Cards | ✅ Verified | ⚪ Auto-checked | 📋 Digests | ⚠️ Held | Skipped | Est. cost |
|---|---|---|---|---|---|---|
| 12 | 9 | 3 | 7 | 4 | 14 | $2.41 |

**To publish:** review below, then **Merge** this pull request. To reject everything, close it without merging.

## Your clouds & New York data centers

- ZIA on zscalertwo.net: last release deployed 2026-11-26
- ZIA on zscalerthree.net: last release deployed 2026-11-26
- ZPA on private.zscaler.com: last release deployed 2026-11-25
- ZPA on zpatwo.net: last release deployed 2026-11-25
- **In Progress** · Bitbucket Scan Failures Affecting SSPM and/or Out-of-Band DLP · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32861)
- **Upcoming** · Scheduled maintenance of Cloud Browser Isolation · zscalertwo.net, zscalerthree.net, private.zscaler.com · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32936)
- **Resolved** · Experience Center Issue · zscalerthree.net · [Trust post](https://trust.zscaler.com/zscalerthree.net/posts/32926)
- **Advisory** · Jira and Confluence - SSPM and API CASB scanning stopped working · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32931)
- **Resolved** · Administration UI and User Authentication Issues · zscalertwo.net · [Trust post](https://trust.zscaler.com/zscalertwo.net/posts/32846)
- **Advisory** · Zscaler update on NGNIX CVEs - NGINX2Root Flaws · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32841)
- **Completed** · Addition to Global ZIA Service Edge IP Addresses · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32811)
- **Resolved** · Zscaler Cloud Connector Administration UI Issue · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32801)
- **Resolved** · Reporting and Logging Issue · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32791)
- **Completed** · Additions to Zscaler Aggregate & Hub IP Address Ranges · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32766)
- **Advisory** · ZIA Backup & Restore — Upcoming Change to Restore Window · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32776)
- **Advisory** · Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32751)

## ⚠️ Held for your decision (not in this update)

- **CVE-2026-114938: OpenJDK Base64 Decoder Vulnerable To Pre-Authentication RCE (Java4Shell)** (Nov 19) · Summary not supported by the source: The source never names 'ThreatLabz'. It is a Zscaler Blog security research post by Rubin Azad, so attributing it to Zscaler ThreatLabz goes beyond the source. The rest of the summary is supported. · [source](https://www.zscaler.com/blogs/security-research/cve-2026-114938-openjdk-base64-decoder-vulnerable-pre-authentication-rce)
- **MTLS Inspection Policy Enhancement** (Nov 26) · Summary not supported by the source: The source text never names the product 'ZIA'; that attribution goes beyond the source. · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-26&id=1541958)
- **Additional Predefined Applications** (Nov 18) · Summary not supported by the source: The source text gives no date; the claim that the update appears in a ZDX release summary dated 2026-11-18 is not in the source. · [source](https://help.zscaler.com/zdx/release-upgrade-summary-2026?applicable_category=zdxcloud.net&deployment_date=2026-11-18&id=1547141)
- **Support for VPN (For Legacy Apps) Border Gateway Protocol Configuration** (Nov 17) · Summary not supported by the source: The source does not mention ZPA or 'VPN (For Legacy Apps)'. It only describes enhanced BGP routing options in general. · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-17&id=1541401)

Held items are saved in `runs/held.json`. Ask Claude to add any you want after you've checked them.

## Cards in this update

### ✅ Zscaler Data Security Add-in for Outlook
release-notes · Data Protection · 2026-11-20 · 🟣 competitive (Palo Alto source linked) · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-20&id=1546835)

Zscaler has introduced the Zscaler Data Security Add-in for Outlook (aka Zscaler Outlook Add-in). It is a SaaS-based add-in that identifies sensitive content and enforces Outbound Email Data Loss Prevention (DLP) policies in real time, before messages ever leave a user's inbox.

- Supports the Outlook Windows application and Exchange Online; users receive real-time feedback about policy violations in the Outlook app or Exchange Online.
- Enablement requires contacting Zscaler Support, which provides an XML manifest file for configuring the Exchange server and an installation file for Zscaler Client Connector with the specific Zscaler Endpoint DLP version needed on endpoints.
- Admins create a separate Exchange email tenant in the Zscaler Admin Console, then configure Outbound Email DLP policy rules that apply to that tenant.
- Email DLP Insights Logs add the filters Outlook Addin Logs and Justification Reason, plus a Justification Reason column.

*How does this apply:* Example: A customer could deploy the add-in so that a user composing an outbound message with sensitive content in the Outlook Windows application gets real-time policy-violation feedback before the message leaves their inbox.

*Competitive:* The Zscaler Outlook Add-in enforces Outbound Email DLP policies inline within Outlook and Exchange Online, with real-time feedback to users before messages leave the inbox. Palo Alto's Enterprise DLP, by contrast, inspects outbound emails that are forwarded through a smart host. ([Palo Alto source](https://docs.paloaltonetworks.com/enterprise-dlp/administration/configure-enterprise-dlp/email-dlp))

<sub>Check: fact-checked because competitive card, weekly highlight, writer flagged low confidence</sub>

### ✅ Closing the Process-to-Packet Chasm: Why We Built Zscaler Endpoint Context (And Why Your EDR Loves It)
announcements · Client Connector, ZIA · 2026-11-20 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/blogs/product-insights/closing-process-packet-chasm-why-we-built-zscaler-endpoint-context-and-why)

A Zscaler blog post describes Zscaler Endpoint Context, which uses Zscaler Client Connector to collect process and application telemetry on the device and attach it to ZIA network transactions for process-aware policy enforcement and logging. Zscaler positions it as complementary to, not a replacement for, existing EDR tools.

- Client Connector captures process lineage and inventory, including PID, parent/child process relationships, command-line arguments, cryptographic hashes (MD5/SHA), code-signing status, and browser extensions and plugins.
- Application or process identity, threat score, code-signing status, and CVE properties can be used as criteria in ZIA SSL/TLS Inspection, DNS, and Advanced Firewall policies.
- Requires Zscaler Client Connector (v4.8+ with Z-Tunnel 2.0); the blog says no new kernel sensor is needed.
- The Endpoint Sandbox integration intercepts unknown .exe files from sources such as USB drives, Bluetooth or AirDrop prior to execution and submits them to the Zscaler Cloud Sandbox.
- Unified process-plus-network metadata is streamed to Zscaler Insight Logs and Nanolog Streaming Service (NSS).

*How does this apply:* Example: A security team could allow SSL inspection bypass only for signed, vendor-verified developer tools such as git or npm, while blocking outbound access for unsanctioned desktop AI agents.

*Competitive:* Endpoint Context lets Zscaler apply process identity, code-signing status and CVE properties directly in inline ZIA SSL/TLS Inspection, DNS and Advanced Firewall policy using the Client Connector customers already run, with no new kernel sensor to deploy.

<sub>Check: fact-checked because competitive card, weekly highlight, writer flagged low confidence</sub>

### ✅ ZIA Backup & Restore — Upcoming Change to Restore Window - zscaler.net, zscalerone.net, zscalertwo.net, zscloud.net, zscalerthree.net
advisories · ZIA · 2026-11-18 · [source](https://trust.zscaler.com/zscaler.net/posts/32776)

Zscaler is introducing a 31-day rolling restore window for ZIA Backup & Restore, effective Jan 4th, 2027, after which restore points older than 31 days, including the Golden Restore Point, will no longer be available for restore. The 12 total restore point limit is unchanged, and day-to-day ZIA policy configuration, traffic inspection and security enforcement are not affected.

- Restore will only be possible from restore points created within the last 31 days; this applies to manual, weekly scheduled, monthly scheduled and golden restore points with no exception by type.
- Any restore point older than 31 days as of the effective date (Jan 4th, 2027) will no longer be available for restore, including points that predate this change.
- Unchanged: maximum of 12 restore points per organization (manual and scheduled combined), only one restore point can be marked as golden, and scheduled backups auto-rotate out the oldest non-golden restore point.
- Scheduled backups are available only for customers for whom the capability has been enabled upon request; only weekly and monthly scheduled backup options remain available.
- Restore points are managed in the Experience Center via Internet & SaaS → Administration → Backup & Restore; Zscaler suggests creating needed restore points, including a new Golden Restore Point, at least 2 weeks before the effective date.

*How does this apply:* Example: An admin team whose Golden Restore Point was set months ago creates a new restore point and marks it as Golden before Jan 4th, 2027, so they still have a restorable baseline configuration after enforcement begins.

<sub>Check: fact-checked because weekly highlight</sub>

### ✅ What's New with ZDX: Feed AIOps Tools, Prioritize VIPs, and Monitor Modern Web Performance
announcements · ZDX · 2026-11-17 · [source](https://www.zscaler.com/blogs/product-insights/what-s-new-zdx-feed-aiops-tools-prioritize-vips-and-monitor-modern-web)

The October 2026 ZDX release adds three capabilities: a GraphQL API for bulk telemetry extraction, VIP Users for prioritizing executive and critical user cohorts, and Real User Monitoring (RUM) for Single-Page Applications (SPA). All three features are available for ZDX Advanced Plus customers.

- GraphQL API: extracts aggregated telemetry across devices, users, and applications in a single API call, with query windows up to 48 hours and a 14-day historical lookback; accessible at api.zdxcloud.net/graphql and through Zscaler OneAPI (api.zsapi.net/zins/graphql).
- VIP Users: define and manage up to 5,000 priority users via CSV upload or IdP directory group mapping under ZDX Admin > VIP Management; a VIP filter applies across ZDX Incidents, User Overview, CloudPath, and administrative APIs.
- VIP Users prerequisites: administrator roles with VIP Admin or VIP Viewer privileges; automated directory sync requires an active SCIM/IdP integration (Okta or Microsoft Entra ID).
- RUM for SPA: captures soft navigations, route changes, and user interactions in React, Angular, and Vue applications, and measures client-side render times, asynchronous API calls, and third-party script execution.
- RUM for SPA is enabled under ZDX Configuration > Applications and requires configured application monitoring definitions and the ZDX browser extension deployed to endpoints.

*How does this apply:* Example: A service desk could add its executive team to a ZDX VIP Users cohort via Microsoft Entra ID group mapping so that it can filter ZDX Incidents and CloudPath views to those users when one of them reports a poor video call.

<sub>Check: fact-checked because weekly highlight</sub>

### ✅ Jira and Confluence - SSPM and API CASB scanning stopped working - zscaler.net, zscalerone.net, zscalertwo.net, zscloud.net, zscalerthree.net
advisories · Data Protection · 2026-11-26 · [source](https://trust.zscaler.com/zscaler.net/posts/32931)

API CASB and SSPM scans for Jira and Confluence have failed and been interrupted since November 23, 2026, due to an upstream Atlassian authentication service outage. Atlassian has resolved its incident, but affected integrations remain in a "Reauthorization Required" state, and customers must re-authorize them to restore scanning.

- Root cause: on November 23, 2026, from 15:19 UTC to 20:39 UTC, an upstream authentication service degradation affected Atlassian's OAuth server. During this 5-hour and 20-minute window, some token requests failed or timed out.
- Existing SSPM and API CASB (Data at rest scanning) integrations built on Jira and Confluence connectors failed to refresh their authentication tokens. Active DLP and SSPM scans were interrupted.
- To check whether you are affected, go to ZIA>Data Security>DSPM>Saas application tenants. A Jira or Confluence app status of "Reauthorization required" means the tenant might be affected.
- Action required: reauthorize the tenant. This applies both to deployments with DLP and Malware scanning enabled, where connectors are re-authorized in the ZIA portal, and to deployments with SSPM enabled.

*How does this apply:* Example: an admin who onboarded Confluence for DLP scanning checks the Saas application tenants page, sees "Reauthorization required", and re-authorizes the connector to restore scanning.

<sub>Check: fact-checked because writer flagged low confidence · Changes: removed 1 unsupported bullet(s): The source text contains no advisory title and lists no clouds (zscaler.net, zscalerone.net, zscalertwo.net, zscloud.net, zscalerthree.net).</sub>

### ✅ Beyond the Alert: Compare, Correlate, and Optimize Digital Experience with ZDX Data Explorer
announcements · ZDX · 2026-11-23 · [source](https://www.zscaler.com/blogs/product-insights/beyond-alert-compare-correlate-and-optimize-digital-experience-zdx-data)

Zscaler published an overview of ZDX Data Explorer, a multi-dimensional data analysis and reporting tool in ZDX that correlates and compares network and application metrics across locations, ISPs and user cohorts. The post highlights new capabilities: metric-based threshold filtering, filtering by egress and intermediate ISP hop IP address, and ranking with Top/Worst 10 special filters.

- Console path: log in to the Zscaler Experience Center, go to Digital Experience > Reports > Data Explorer, then Create a New View.
- New filters: Metric-based thresholds (for example, Page Fetch Time (PFT) exceeds 1000 ms or ZDX Score drops below 65) and IP filtering across egress and intermediate ISPs, correlated by app, region and user cohorts.
- Sorting: Grouped entities can be ranked High-to-Low or Low-to-High. "Special Filters" surface the Top 10 or Worst 10 Geolocations and Zscaler Locations.
- Tier limits: ZDX Advanced allows one application and one metric; ZDX Advanced Plus allows four applications and four metrics. Both include Metric-Based Filters (multi-condition AND logic), Intermediate ISP Filters, Egress IP Filters, User Group Filters, Directional Sort Order and Special Filters (Top/Worst 10).
- Query options: Choose an evaluation window between 2 Hours and 24 Hours (when applying advanced multi-filter grouping combinations) within the last 30 days. Group by Intermediate ISP, Geolocation or Egress IP, view results in graph or table view, and save the view.

*How does this apply:* Example: A network team could filter collaboration-app sessions by MOS < 4 and Packet Loss >= 1%, group them by Intermediate ISP, then rerun the same saved view after a carrier routing change to compare results.

<sub>Check: fact-checked because availability, licensing or pricing language, writer flagged low confidence</sub>

### ✅ Zscaler update on NGNIX CVEs - NGINX2Root Flaws - zscaler.net, zscalerone.net, zscalertwo.net, zscloud.net, zscalerthree.net, private.zscaler.com, zdxcloud.net, zpatwo.net, app.zsdpc.net, app.eu.zsdpc.net, zpabeta.net, zsdkone.net, zscalerrisk.net, admin.zscaleranalytics.net, zslogin.net, app.avalor.io, app.eu.avalor.io, app.aps.avalor.io, ztb-us-m2, ztb-us-m3 (beta), ztb-us-m4, ztb-us-m7, ztb-euc-m1, ztb-in-m1, pulsar, quasar, prod3, prod4, prod5, prod6, zseclipse.net, zsaiguard.net, app.in.zsdpc.net, ai-console.zscaler.com
advisories · company · 2026-11-21 · [source](https://trust.zscaler.com/zscaler.net/posts/32841)

Zscaler says it is aware of five CVEs, the NGINX2Root Flaws in NGINX, and its Security and Engineering teams are investigating potential impact. Separately, Zscaler recommends that customers who run NGINX in their own environments patch those installations to the latest vendor provided version.

- CVEs covered: CVE-2026-123007, CVE-2026-123633, CVE-2026-121810, CVE-2026-123634 and CVE-2026-113425 (NGINX2Root Flaws in NGINX).
- Zscaler Security and Engineering teams are investigating the potential impact of NGINX2Root and associated downstream dependencies.
- Zscaler says it will update the post as new information emerges.
- Customer action: patch NGINX installations in your own environments to the latest vendor provided version.

*How does this apply:* Example: A customer that runs NGINX on its own web servers could use this advisory as a prompt to patch those installations to the latest vendor provided version while watching the Zscaler post for updates.

<sub>Check: fact-checked because Layer 1 check failed · Layer 1 notes: "11" not found on the source page; "21" not found on the source page · Changes: removed 1 unsupported bullet(s): The source text gives no publication date (2026-11-21) and no list of clouds (zscaler.net, zscalerone.net, etc.), so neither detail can be verified.</sub>

### ✅ Attackers Exploit Optimizely Flaw To Inject Malicious JavaScript
threatlabz · ThreatLabz · 2026-11-19 · [source](https://www.zscaler.com/blogs/security-research/attackers-exploit-optimizely-flaw-inject-malicious-javascript)

ThreatLabz reports that on November 16, 2026, an attacker exploited a vulnerability in Optimizely's Web Experimentation account signup flow to inject malicious JavaScript into customer projects' Project JavaScript (projectJS) field, which was then delivered to website visitors through Optimizely snippets, including from Optimizely's CDN. ThreatLabz identified more than 450 unique domains and more than 3,000 URLs serving the malicious script.

- The injected code typically loaded a second-stage payload, track.js, from attacker infrastructure such as 1688360[.]cc; it replaced cryptocurrency wallet addresses, skimmed payment card details, stole cookies, captured page screenshots and attempted iOS exploit delivery.
- For iPhone and iPad visitors, the malware reportedly attempted to load the Coruna and DarkSword exploit kits, and in some cases injected a hidden iframe on devices it identified as running iOS 18.6 or earlier.
- Most script activity is limited to the browser context of the affected website; the skimmer could not read payment details entered inside secure cross-origin payment iframes such as hosted fields from Stripe or Adyen.
- Optimizely reported that it blocked the vulnerable path, deployed a fix, removed the injected code, ended active sessions, revoked tokens, reset access for affected accounts and notified impacted customers.
- Zscaler Advanced Threat Protection detections include JS.PWS.Optimizely, HTML.Malurl.OPZ and HTML.Phish.Gen.LV, among others.

*How does this apply:* Example: A customer that runs Optimizely on its public websites might audit all Project JavaScript fields, rotate Optimizely API and session tokens, and deploy Content Security Policy in enforcement mode, as the blog recommends.

<sub>Check: fact-checked because ThreatLabz research</sub>

### ⚪ Support for Multiple Notification Channels in Custom Workflows
release-notes · Workflow Automation · 2026-11-18 · [source](https://help.zscaler.com/workflow-automation/release-upgrade-summary-2026?applicable_category=Zscaler-Automation&deployment_date=2026-11-18&id=1542719)

Workflow Automation now lets you specify one or more notification channels (Email, Slack, or Teams) when configuring a Notify tile for a user notification or an escalation notification on the custom email builder page. When multiple channels are selected, a notification template can be specified for each channel.

- Configured on the custom email builder page when setting up a Notify tile.
- Applies to both user notifications and escalation notifications.
- Supported channels: Email, Slack, or Teams; one or more can be selected.
- Recipients can be the user, manager, or approver.
- If multiple channels are selected, a notification template can be specified for each channel.

*How does this apply:* Example: An admin configuring an escalation notification could select both Email and Teams on the Notify tile so an approver receives the notification through both channels, each using its own template.

<sub>Check: auto-checked (no trigger applied)</sub>

### ⚪ Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK - zscaler.net, zscalerone.net, zscalertwo.net, zscloud.net, zscalerthree.net, private.zscaler.com, zdxcloud.net, zpatwo.net, app.zsdpc.net, app.eu.zsdpc.net, zpabeta.net, zsdkone.net, zscalerrisk.net, admin.zscaleranalytics.net, zslogin.net, app.avalor.io, app.eu.avalor.io, app.aps.avalor.io, ztb-us-m2, ztb-us-m3 (beta), ztb-us-m4, ztb-us-m7, ztb-euc-m1, ztb-in-m1, pulsar, quasar, prod3, prod4, prod5, prod6, zseclipse.net, zsaiguard.net, app.in.zsdpc.net, ai-console.zscaler.com
advisories · company · 2026-11-17 · [source](https://trust.zscaler.com/zscaler.net/posts/32751)

Zscaler posted an advisory on CVE-2026-114938, the Java4Shell flaw in OpenJDK, and recommends that customers patch affected OpenJDK installations. As of Update 3 (Sat, 21 Nov 2026 04:27:42 UTC), Zscaler has patched all systems, and its Security team confirms there is no evidence of abuse of this vulnerability in its cloud environments.

- Update 2 (Thu, 19 Nov 2026 23:20:09 UTC): This vulnerability does not impact ZIA or ZPA clouds, or Zscaler's distributed components.
- Update 3 (Sat, 21 Nov 2026 04:27:42 UTC): Zscaler has patched all systems, and its Security team confirms no evidence of abuse in its cloud environments.
- Zscaler recommends that customers patch affected OpenJDK installations to the latest vendor provided version.
- Zscaler ThreatLabz published a research post titled "CVE-2026-114938: OpenJDK Base64 Decoder Vulnerable To Pre-Authentication RCE (Java4Shell)". It covers technical analysis, vulnerability scope, and recommended customer mitigations for self-managed workloads.

*How does this apply:* Example: A customer running self-managed Java applications on OpenJDK could use the ThreatLabz post to scope affected workloads and update those installations to the latest vendor provided version.

<sub>Check: auto-checked (no trigger applied)</sub>

### ✅ Go Dark or Go Unprotected? Why Your Workloads Need a Better Business Continuity Plan
announcements · Zero Trust Cloud · 2026-11-16 · [source](https://www.zscaler.com/blogs/product-insights/go-dark-or-go-unprotected-why-your-workloads-need-better-business-continuity)

Zscaler announced that Business Continuity Cloud, its existing business continuity and disaster-recovery capability for users, is now available for workloads. It adds a private data plane and control plane so workload traffic stays connected and inspected even when the Zscaler Public Service Edge is unavailable or unreachable.

- Data plane outage: workload traffic sent through Cloud Connector fails over automatically to a dedicated, geographically separate standby cloud instance that enforces the same policies defined in the Zscaler Public Service Edge.
- Failover target options: the Zscaler-managed Business Continuity Cloud (BCC), or a Zscaler Virtual/Private Service Edge deployed in the customer's own data centers.
- Control plane outage: customers can pre-configure a DNS TXT record that Cloud Connector polls periodically, giving them an external switch to trigger failover when the admin portal is unreachable.
- Traffic moves back from the private service edge automatically when the Zscaler Public Service Edge is healthy, and customers can run self-service fire drills on a defined subset of traffic without redirecting all production traffic.
- Provisioning uses existing licensing, and configuration lives in one place rather than being repeated across each gateway.

*How does this apply:* Example: A team running production workloads behind Cloud Connector could pre-configure a DNS TXT record and run a scheduled fire drill on a subset of traffic to confirm that failover to the Business Continuity Cloud works before an outage occurs.

<sub>Check: fact-checked because availability, licensing or pricing language</sub>

### ⚪ From App Access to Infrastructure Control: Extending Zero Trust to Privileged Systems
announcements · ZPA, Privileged Remote Access · 2026-11-16 · [source](https://www.zscaler.com/blogs/product-insights/app-access-infrastructure-control-extending-zero-trust-privileged-systems)

A Zscaler blog describes Zscaler Privileged Remote Access (PRA), an add-on capability delivered natively on the existing Zscaler platform that extends zero trust from ZPA application access to full privileged session governance. PRA provides governed, monitored and recorded access for administrators, contractors and third-party vendors working on critical systems over SSH, RDP and VNC.

- PRA is described as a cloud-native add-on on the Zscaler Zero Trust Exchange that delivers clientless access over SSH, RDP and VNC, with zero new servers to build or manage.
- Just-In-Time (JIT) access: designated administrators review and grant time-bound access on demand, and access automatically expires when the maintenance or operational window closes.
- Credentials (domain credentials, private SSH keys or administrative passwords) are retrieved from a central Credential Vault and injected into the target session without the user seeing, copying or storing them.
- In-session controls include clipboard controls, sandboxed file transfer with anti-virus scanning, inline DLP, and session proctoring and sharing with immediate termination.
- Every keystroke, command and interaction is captured in a tamper-proof session recording, and AI-powered risk scoring flags elevated-risk sessions to prioritize review.

*How does this apply:* Example: A manufacturer could let a third-party vendor service an OT controller through the PRA secure browser portal during an approved, time-bound maintenance window, with credentials injected and the session recorded for later review.

<sub>Check: auto-checked (no trigger applied)</sub>

<details><summary>Skipped items</summary>

- Canada Isolation Region Updated to Montreal · Duplicate of ZIA isolation region item · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-19&id=1546912)
- Zero Trust for AWS Landing Zones: A Complete Architecture Guide · Architecture guide, no news · [source](https://www.zscaler.com/blogs/product-insights/zero-trust-aws-landing-zones)
- Occam's Razor in Cyber · Opinion post · [source](https://www.zscaler.com/blogs/cxo-insights/occams-razor-in-cyber)
- How SASE Vendors Design their Solution - Part 6: Series Conclusion · Thought leadership series · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-6-series-conclusion)
- The Governance Dead Zone: Why Your Private Apps Are the One Estate Nobody Audits · Opinion, no clear news · [source](https://www.zscaler.com/blogs/product-insights/governance-dead-zone-why-your-private-apps-are-one-estate-nobody-audits)
- A Field Guide to OT Microsegmentation: Principles Before the How · Best-practices post · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/field-guide-ot-microsegmentation-principles-how)
- How SASE Vendors Design their Solution - Part 5: Outage Survival—Does SASE Work When the Platform Dies? · Thought leadership series · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-5-outage-survival)
- The Cost of an OT Outage Depends on How Much of the Plant You Have to Stop · Opinion, OT manufacturing · [source](https://www.zscaler.com/blogs/customer-stories/cost-ot-outage-depends-how-much-plant-you-have-stop)
- How to Stop Prompt Injection: 6 AI Security Tools to Block Attacks · Educational listicle · [source](https://www.zscaler.com/blogs/product-insights/how-to-stop-prompt-injection-with-6-ai-security-tools)
- How SASE Vendors Design their Solution - Part 4: The Performance Illusion—Why Your ICMP Ping is Lying to You · Thought leadership series · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-4-performance)
- The VPN Gatekeeper's Dilemma: Why VPNs are Always in the Crosshairs · Opinion post · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/vpn-gatekeepers-dilemma)
- How SASE Vendors Design Their Solution - Part 3: Not Everything Belongs in the Cloud (The Self-Hosted Necessity) · Thought leadership series · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-3-not-everything)
- NYDFS Part 500: Your AI Evidence Must Exist by December 31 · Financial compliance opinion · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/nydfs-part-500-your-ai-evidence-must-exist-december-31)
- When Cloud Services Fail, Security Is Still On The Clock · Outage commentary · [source](https://www.zscaler.com/blogs/product-insights/when-cloud-services-fail-security-still-clock)

</details>

<details><summary>Source coverage</summary>

- ZIA release notes 2026: 3 new
- Endpoint DLP release notes 2026: 0 new
- ZPA release notes 2026: 4 new
- ZPA App Connector release notes 2026: 1 new
- ZPA Private Service Edge release notes 2026: 1 new
- ZPA Network Connector release notes 2026: 1 new
- ZPA Private Cloud Controller release notes 2026: 1 new
- ZDX release notes 2026: 2 new
- Client Connector release notes 2026: 0 new
- Client Connector (Windows) release notes 2026: 2 new
- Client Connector (macOS) release notes 2026: 0 new
- Client Connector (iOS) release notes 2026: 1 new
- Client Connector (Android) release notes 2026: 0 new
- Client Connector (ChromeOS) release notes 2026: 0 new
- Client Connector (Linux) release notes 2026: 0 new
- ZDX Module release notes 2026: 0 new
- Zero Trust Cloud release notes 2026: 0 new
- Zero Trust Cloud VDI release notes 2026: 0 new
- Zero Trust Branch release notes 2026: 0 new
- Microsegmentation release notes 2026: 4 new
- DSPM release notes 2026: 0 new
- Risk360 release notes 2026: 0 new
- Agentic SOC release notes 2026: 0 new
- Exposure Management release notes 2026: 0 new
- Unified Vulnerability Management release notes 2026: 0 new
- Identity Protection release notes 2026: 0 new
- ITDR release notes 2026: 0 new
- Deception release notes 2026: 7 new
- AI Asset Management release notes 2026: 0 new
- Secure Access to AI Apps release notes 2026: 0 new
- Secure AI Apps & Infrastructure release notes 2026: 0 new
- Workflow Automation release notes 2026: 6 new
- Authentication Service release notes 2026: 0 new
- Zscaler Cellular release notes 2026: 0 new
- ZSDK release notes 2026: 0 new
- Zscaler blogs: 20 new
- Press releases (ir.zscaler.com): not read (HTTP 403)
- Trust advisories: 4 new
- GovCloud items ignored: 1
- Trust portal (your clouds + New York): 16 posts in the callout

</details>

<details><summary>Cost by step (estimate)</summary>

- triage: $0.22
- palo_alto_research: $0.77
- write_cards: $0.57
- write_cards_medium: $0.47
- fact_check: $0.38
- web searches (Palo Alto only): 6
- API calls: 48

</details>