# Zscaler News refresh · Dec 07, 2026

Window: **Nov 28 to Dec 07, 2026** · Model: Claude Opus 5.5 (effort: high) · Run `2026-12-07-0918`

**Headline:** ThreatLabz IoT/OT report, Zero Trust Browser agentless forwarding, post-quantum push

| Cards | ⭐ Highlights | ✅ Verified | ⚪ Auto-checked | 📋 Digests | ⚠️ Held | Skipped | Est. cost |
|---|---|---|---|---|---|---|---|
| 25 | 8 | 13 | 12 | 2 | 0 | 1 | $1.34 |

**To publish:** review below, then **Merge** this pull request. To reject everything, close it without merging.

## Data Center tab

- ZIA on zscalertwo.net: latest release deployed 2026-12-01
- ZIA on zscalerthree.net: latest release deployed 2026-12-01
- ZPA on private.zscaler.com: latest release deployed 2026-12-02
- ZPA on zpatwo.net: latest release deployed 2026-12-02

**Events that matter (4)**

- 🟠 **Customer impact** · **Advisory** · Ownership variable posture evaluation fails on iOS after ZCC 4.5.1 to 5.0.0 upgrade during ZPA re-auth or login with Modern UI · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32666)
- 🟠 **Customer impact** · **Advisory** · Microsoft 365 Service Disruption - Impact on Zscaler Email DLP · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32681)
- 🟠 **Customer impact** · **Advisory** · ZIA Backup & Restore — Upcoming Change to Restore Window · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32776)
- 🟠 **Customer impact** · **Advisory** · Jira and Confluence - SSPM and API CASB scanning stopped working · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32931)

**Security Trust Posts (3)**

- Zscaler Update on CVE-2026-98432 Linux Kernel IPv4 TCP RCE · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32611)
- Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32751)
- Zscaler update on NGNIX CVEs - NGINX2Root Flaws · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32841)

## Cards in this update

### ✅ ThreatLabz 2026 Report: Routers, Cameras, and Decade-Old Bugs – Inside the 2026 IoT/OT Threat Increase
threatlabz · ThreatLabz · 2026-11-30 · importance 5 · ⭐ highlight · [source](https://www.zscaler.com/blogs/security-research/threatlabz-2026-report-routers-cameras-and-decade-old-bugs-inside-2026-iot)

On November 30, 2026, Zscaler ThreatLabz published its 2026 IoT/OT threat findings covering September 2025 through August 2026, reporting over 7.4 million blocked IoT malware transactions, a 53.8% year over year increase in unique payload transactions. The post covers the IoT/OT portion of the Zscaler ThreatLabz 2026 Mobile, IoT, & OT Threat Report, with cellular and mobile-focused posts to be published separately.

- Mirai accounted for 92.9% of unique payloads, which the post says translates to 5,304,260 blocked IoT attacks.
- Routers made up 69.7% of device-targeted attacks; cameras rose to 23.9%, driven almost entirely by Hikvision exploitation (CVE-2021-36260, 22.07% of blocked traffic).
- Command injection drove 95.4% of device-targeted exploitation; the oldest CVE observed, CVE-2013-3307 (Linksys), is 13 years old.
- Germany was the top target at 22.5% of IoT attack activity (a 78.8% increase over 2025); the US fell to 17.7%, down from 54% in 2025.
- Manufacturing and Technology together accounted for over 74% of observed IoT malware attacks; Finance & Insurance rose 703.6% year over year.

*How does this apply:* Example: A manufacturer with internet-connected cameras on a flat network might use these findings to inventory its camera and router fleet, lock down exposed management interfaces, and isolate cameras from sensitive network segments, as the report's checklist recommends.

<sub>Check: fact-checked because ThreatLabz research, high importance (likely highlight)</sub>

### ✅ Preparing For The Quantum Era: An Executive Roadmap For Post-Quantum Cryptography
threatlabz · ThreatLabz · 2026-12-04 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/blogs/security-research/preparing-quantum-era-executive-roadmap-post-quantum-cryptography)

Zscaler published an executive roadmap for post-quantum cryptography (PQC) migration after the NSA's December 2, 2026 advisory calling for an accelerated transition. It maps the NSA's six immediate actions to Zscaler capabilities such as the PQC Visibility Report and quantum-safe TLS inspection, and states there is no immediate security threat and current PQC standards remain secure.

- On December 2, 2026, the NSA issued an advisory calling for an accelerated transition to PQC, and the UK's NCSC reinforced the need for urgent migration the same day; the blog also says Google Chrome announced it is moving to distrust ECC P-256 CA keys beginning in March 2027.
- The Zscaler PQC Visibility Report is a dashboard in the Zero Trust Exchange (Analytics > Interactive Reports > Web Activity > Post Quantum Cryptography Visibility) showing users and sessions negotiating post-quantum key exchange, legacy TLS dependencies and remaining classical key exchanges; transaction logs can be streamed via Nanolog Streaming Service (NSS) to support a Cryptographic Bill of Materials (CryptoBOM).
- Zscaler's TLS inspection uses hybrid key exchange pairing classical ECDHE with ML-KEM (FIPS 203), and admins can require hybrid key exchange for standard traffic or standalone ML-KEM for environments with regional compliance requirements.
- The recommended program has three tiers; for systems that cannot natively support TLS 1.3 with hybrid ML-KEM key exchange, it recommends Zero Trust compensating controls via ZPA user-to-app segmentation.
- Zscaler cloud telemetry: more than 50% of observed transactions offered PQC each month from January through November 2026, peaking at nearly 56% in June, and monthly PQC-secured transaction volume nearly doubled from June through November 2026.

*How does this apply:* Example: A security team could review the PQC Visibility Report to find traffic still using classical key exchanges and use it to prioritize internet-facing applications for PQC migration.

<sub>Check: fact-checked because ThreatLabz research, high importance (likely highlight), writer flagged low confidence · Writer was unsure about: The blog says Google Chrome announced the P-256 CA key distrust 'Today' without giving a separate date, so the card does not state an announcement date.</sub>

### ✅ Zscaler Accelerates the Transition to Post-Quantum Security
corporate · company · 2026-12-03 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/blogs/company-news/zscaler-accelerates-transition-post-quantum-security)

Zscaler announced its support for the call to accelerate post-quantum migration, following a December 2, 2026 joint statement from the Office of the National Cyber Director, the NSA, and CISA on recent advances in cryptographic and cybersecurity capabilities. The post outlines how Zscaler Quantum Shield and the Zero Trust Exchange help organizations advance post-quantum readiness.

- Cryptographic discovery and visibility: provides visibility into cryptography used across enterprise communications, identifies quantum-vulnerable dependencies, and informs migration priorities.
- Post-quantum protection: uses hybrid post-quantum cryptography to protect communications against emerging cryptographic threats, including harvest now, decrypt later attacks.
- Cryptographic agility: cryptographic improvements are deployed centrally through Zscaler's cloud-delivered Zero Trust architecture, reducing dependence on individual application upgrades and hardware replacement cycles.
- The NSA has called for an immediate acceleration of post-quantum migration, a call supported by a joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle.
- Zscaler encourages organizations to accelerate adoption of NIST-standardized post-quantum cryptography, prioritize cryptographic agility, and make quantum readiness a fundamental requirement of their security architecture.

*How does this apply:* Example: A security team reviewing the December 2, 2026 government joint statement might use Zscaler Quantum Shield's cryptographic discovery and visibility to identify quantum-vulnerable dependencies and set migration priorities.

<sub>Check: fact-checked because corporate news, high importance (likely highlight)</sub>

### ✅ Health360: The Answer to the Question, "What Is My Zscaler Operational Health?"
announcements · Health360 · 2026-12-02 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/blogs/product-insights/health360-how-healthy-is-my-zscaler-deployment)

In a blog post dated December 2, 2026, Zscaler announced Health360, a new solution in its suite of platform analytics in Experience Center that shows customers their Zscaler operational health as a score, with trends and prescriptive remediation steps. It organizes operational health into three pillars: best practice health, connector health and service health.

- Health360 is included as part of Zscaler's suite of platform analytics, along with adoption analytics and cost savings analytics, which the source says are all available for free in Experience Center.
- Best practice health continuously evaluates tenant configurations, for example checking every GRE/IPSec location against redundancy, monitoring and capacity criteria, and detecting double-tunneling and suboptimal load distribution; it also includes peer benchmarking and lets customers exclude checks that don't apply.
- Connector health evaluates each connector type (GRE/IPSec tunnels, Client Connector, App Connector, Zero Trust Branch and Cloud Connectors) across availability, performance and capacity, with drill-downs.
- Service health shows which Zscaler service locations are processing your traffic, which traffic-steering mechanisms direct traffic to them, and what latency Zscaler adds and whether it is within SLOs.
- Health360 is not a troubleshooting tool (ZDX) or a risk quantification tool (Risk360); to get started, customers contact their Zscaler Sales Engineer or Technical Success Manager.

*How does this apply:* Example: A network team forwarding branch traffic over GRE or IPSec could use the Health360 tunnel best practice check to find which sites lack a redundant pair of tunnels or health monitoring.

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ Support for Dedicated Geolocalized IP
release-notes · ZIA · 2026-12-01 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-01&id=1529358)

ZIA adds support for Dedicated Geolocalized IP, deployed December 1, 2026. Organizations can subscribe to dedicated geo IP addresses that are unique to them and mapped to a country they choose, then forward traffic through those source IPs to destinations that require a local source IP from that country.

- Dedicated geo IP addresses are unique to the organization and mapped to the country of its choice.
- The feature uses Geo IP forwarding policies to forward traffic through the dedicated source IP addresses.
- A new Geolocalized IP tab on the Infrastructure > Internet & SaaS > Dedicated IP page of the Zscaler Admin Console lists the dedicated geo IP addresses Zscaler has provisioned for the organization's selected countries.
- The Forwarding Control Policy endpoint category in the cloud service API adds a new endpoint, GET /geoLocalized, which retrieves an organization's list of geolocalized IP addresses.

*How does this apply:* Example: A global organization whose users need a destination that only accepts source IPs from a particular country could subscribe to a dedicated geo IP for that country and use a Geo IP forwarding policy to send that traffic through it.

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ Zscaler Extends AI Guard to Audio Workflows Using NVIDIA Nemotron
announcements · AI Guard, AI Security · 2026-12-01 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/press/zscaler-extends-ai-guard-audio-workflows-using-nvidia-nemotron-speech)

On December 1, 2026, Zscaler announced that Zscaler AI Guard can now inspect uploaded and streamed audio files in real time, using NVIDIA Nemotron 3.5 ASR to transcribe the audio. The goal is to find sensitive content and audio-borne threats before the audio reaches enterprise AI applications.

- Zscaler AI Guard uses NVIDIA Nemotron 3.5 ASR, which the source describes as an open, multilingual speech recognition model, to convert uploaded and streamed audio into text in real time for inspection.
- Nemotron 3.5 ASR is integrated into the Zscaler Zero Trust Exchange platform, giving customers inline inspection of uploaded audio files.
- Because the model is open, Zscaler deploys it within its own infrastructure, so customer audio and transcripts are processed entirely inside the Zscaler platform.
- The inspection is intended to help prevent data leaks, prompt injection and data poisoning across enterprise AI platforms.
- The source says this lets organizations apply Zero Trust and data protection policies to audio inputs used by AI, alongside text and documents.

*How does this apply:* Example: An organization whose employees upload recorded meetings to an enterprise AI chatbot to get transcripts or action items could use AI Guard to inspect that audio for sensitive content or embedded instructions before the AI platform processes it.

<sub>Check: fact-checked because high importance (likely highlight), writer flagged low confidence · Writer was unsure about: The source says AI Guard inspects both uploaded and streamed audio in real time, but its sentence about inline inspection mentions only uploaded audio files, so it is not fully clear whether inline policy enforcement covers streamed audio.; The source does not state an availability stage (for example, general availability or preview), licensing or configuration details, so none are included.</sub>

### ✅ Direct Traffic Forwarding to Internet & SaaS from Zero Trust Browser
release-notes · Zero Trust Browser, ZIA · 2026-11-30 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-30&id=1546916)

Zero Trust Browser now supports direct traffic forwarding to Internet & SaaS (ZIA) from the Enterprise Browser and the Browser Extension. This secures endpoints where traditional kernel agents cannot be deployed.

- Zero Trust Browser supports direct traffic forwarding to Internet & SaaS (ZIA).
- Forwarding works from both the Enterprise Browser and the Browser Extension.
- Targets cases where traditional kernel agents cannot be deployed, such as unmanaged bring-your-own devices, contractors, and third-party vendors.
- Listed in the ZIA release notes with a deployment date of November 30, 2026.
- Setup details are in the help article "Forwarding Traffic to Internet & SaaS and Private Access from Zero Trust Browser".

*How does this apply:* Example: An organization that works with contractors whose devices cannot run a kernel agent could have them use the Enterprise Browser or Browser Extension, so their traffic is forwarded to Internet & SaaS (ZIA).

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ Direct Traffic Forwarding to Private Access from Zero Trust Browser
release-notes · Zero Trust Browser, ZPA · 2026-11-30 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-30&id=1546917)

Zero Trust Browser now supports direct traffic forwarding to Private Access (ZPA) from the Enterprise Browser and Browser Extension. Zscaler positions this as a way to secure endpoints and close security gaps where traditional kernel agents cannot be deployed. This ZPA release note was deployed November 30, 2026.

- Traffic can be forwarded directly to Private Access (ZPA) from both the Enterprise Browser and the Browser Extension of Zero Trust Browser.
- The source lists cases where traditional kernel agents cannot be deployed: unmanaged bring-your-own devices, contractors, and third-party vendors.
- Enterprise Browser and Browser Extension client types can be enabled in Access or Timeout policies.
- These client types are logged in both User Activity and User Status Diagnostics.
- Further details are in the help article "Forwarding Traffic to Internet & SaaS and Private Access from Zero Trust Browser."

*How does this apply:* Example: An organization that cannot install a kernel agent on contractor laptops might have those contractors reach private applications through the Enterprise Browser, with Access policies scoped to the Enterprise Browser client type.

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ⚪ Zero Trust Browser Integration with Authentication Service
release-notes · Authentication Service, Zero Trust Browser · 2026-12-04 · importance 3 · [source](https://help.zscaler.com/authentication-service/release-upgrade-summary-2026?applicable_category=zslogin.net&deployment_date=2026-12-04&id=1547865)

The Zero Trust Browser is now integrated with the Authentication Service. Admins can enable single sign-on (SSO) to the Zero Trust Browser via Authentication Service and assign roles to users migrated to Authentication Service.

- Zero Trust Browser is now integrated with the Authentication Service.
- Admins can enable single sign-on (SSO) to the Zero Trust Browser via Authentication Service.
- Roles can be assigned to users migrated to Authentication Service from the Administrative Entitlements page.
- Related documentation: Assigning Entitlements to Users and User Groups, and Managing Entitlements.
- Published in the Authentication Service release notes on December 4, 2026.

*How does this apply:* Example: An admin whose users have been migrated to Authentication Service could enable SSO to the Zero Trust Browser and assign those users roles from the Administrative Entitlements page.

<sub>Check: Layer 1 code check</sub>

### ✅ CISA's Agentic AI Alert: Why Your Branch Networks Need Zero Trust Now
announcements · Zero Trust Branch · 2026-12-04 · importance 3 · [source](https://www.zscaler.com/blogs/product-insights/cisa-s-agentic-ai-alert-why-your-branch-networks-need-zero-trust-now)

A Zscaler blog post explains CISA's November 30, 2026 alert on agentic offensive frameworks (AOFs), which it describes as LLM-driven tools that automate stages of a cyberattack. The post maps Zscaler Zero Trust Branch (ZTB) to three of CISA's five core "Reduce Exposure" recommendations: limiting internet-facing assets, enforcing least privilege and segmenting networks.

- CISA's alert names five AOFs observed in real incidents: ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI. CISA says AOFs do not create new attack techniques or target new vulnerabilities.
- To limit internet-facing assets, Zero Trust Branch uses outbound-only connections to the Zscaler Zero Trust Exchange, with no inbound ports and no public IPs.
- To enforce least privilege, ZTB can assign each branch device a /32 netmask, creating a "network of one" where every connection must be explicitly authorized through the ZTB gateway.
- For network segmentation, the blog states ZTB applies agentless zero trust segmentation without requiring agents on endpoints, so a compromised branch device cannot scan the local network or pivot to adjacent systems.
- The post cites Zscaler ThreatLabz research showing ransomware data exfiltration volumes increased 275.8% year over year, with attackers stealing 896.2 terabytes of data.

*How does this apply:* Example: An organization with branch offices and factories that still run flat LANs and expose appliances with public IPs could use this post to compare its branch design against CISA's recommendations to limit internet-facing assets, enforce least privilege and segment networks.

<sub>Check: fact-checked because writer flagged low confidence · Writer was unsure about: Publication date: the blog byline reads December 03, 2026, but the feed metadata lists December 4, 2026, so the summary avoids giving a specific publish date.; The claims that a compromised device "cannot scan the local network or pivot to adjacent systems" are Zscaler's own statements in the blog, not independent findings.</sub>

### ✅ Zero Trust Branch 8.3.0
release-notes · Zero Trust Branch · 2026-12-03 · importance 3 · [source](https://help.zscaler.com/zero-trust-branch/release-upgrade-summary-2026?applicable_category=goairgap.com&deployment_date=2026-12-03&id=1547383)

Zscaler released Zero Trust Branch 8.3.0 (deployed December 3, 2026), adding SD-WAN, Device Segmentation, Platform and Usability enhancements. Highlights include policy-based NAT, a configurable TCP idle timeout for the Private Access M-Tunnel, Dragos Platform integration and China Connection Proxy support for appliance management.

- Policy-based NAT: for any forwarding policy using a WAN interface as the egress, admins can choose SNAT or No NAT, and these rules take precedence over site-level NAT (MASQUERADE) settings.
- Private Access Microtunnel (M-Tunnel) TCP idle timeout is now configurable. The default is 10min and the maximum is 90 minutes, and Zscaler advises consulting internal security teams before changing it.
- Custom Synthetic IP Address for Private Access: custom ranges must use a /16 mask and fall within CGNAT or RFC 1918 IP address space.
- Zscaler Private Service Edge (PSE) support (Preview) routes Zero Trust Branch Private Access traffic to a configured PSE broker as an alternative to the default Public Service Edge.
- SNMPv3 now supports the SHA-2 family for authentication and AES-192/AES-256 for privacy, and polling the appliance via the WAN interface is disabled by default.

*How does this apply:* Example: A warehouse team whose IoT devices drop Private Access sessions while moving between facility zones could, after consulting its security team, raise the M-Tunnel TCP idle timeout up to the 90-minute maximum.

<sub>Check: fact-checked because availability, licensing or pricing language</sub>

### ⚪ Microtenant Support for VPN (for Legacy Apps)
release-notes · ZPA · 2026-12-02 · importance 3 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-02&id=1542713)

ZPA now supports role-based administration control via a Microtenant for VPN (for Legacy Apps). Administrators can also enable approval-based access without an authentication domain when adding a Microtenant.

- Role-based administration control via a Microtenant is supported for VPN (for Legacy Apps).
- Approval-based access can be enabled without an authentication domain when adding a Microtenant.
- Contact Zscaler Support to enable this feature for your organization.
- Deployed in the ZPA release notes on December 2, 2026.

*How does this apply:* Example: An organization that delegates ZPA administration to separate teams could use a Microtenant to give one team role-based control over its VPN (for Legacy Apps) configuration without granting access to the rest of the tenant.

<sub>Check: Layer 1 code check</sub>

### ⚪ ARTEX: The Latest Proof that AI Attacks Demand Deception
announcements · Deception · 2026-12-02 · importance 3 · [source](https://www.zscaler.com/blogs/product-insights/artex-latest-proof-ai-attacks-demand-deception)

A Zscaler blog post published December 2, 2026 argues that ARTEX, an AI-driven attack framework flagged by the FBI, shows that deception is now required to defend against agentic AI attacks. It cites Cloud Security Alliance (CSA) guidance that names deception as an immediate control and points readers to Zscaler Deception.

- On November 13, 2026, the FBI issued a FLASH alert on ARTEX, an open-source, LLM-driven, multi-agent penetration-testing framework that adversaries have repurposed to automate intrusions.
- The CSA briefing "The Third Wave: ARTEX and Agentic Offensive Frameworks (AOFs)" names deception in its "Top Three Risks and Controls" framework ("Deploy deception. Plant decoys where an AOF will look, and treat every activation as urgent.") and places it in the "this week" category.
- According to the blog, the CSA briefing says canaries slowed or stopped a team of agents in real-world attacks, and that "routing ARTEX to an isolated shadow copy cut successful compromises from 50% to 0%."
- The blog quotes the CSA recommendation to "put canary cloud keys and fake AI service keys in repositories, and add a decoy administrator account."
- The blog recommends a deception program that covers the paths agents are likely to explore, makes the signal unambiguous, connects deception to response, and keeps decoys believable; existing Zscaler customers are told to contact their account manager to deploy Zscaler Deception.

*How does this apply:* Example: A security operations team could plant canary cloud keys in its developer repositories and add a decoy administrator account, then route any activation for immediate review as the CSA guidance describes.

<sub>Check: Layer 1 code check</sub>

### ✅ When the Protocol Layer Breaks: What the NGINX HTTP/2 Disclosure Means for Enterprise Risk
announcements · company · 2026-12-02 · importance 3 · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/nginx-http2)

A Zscaler blog post published December 2, 2026 discusses the disclosure of five critical remote code execution (RCE) vulnerabilities in NGINX, tied to a flaw in NGINX's HTTP/2 protocol code that went unnoticed for more than a decade. The post argues that organizations can't patch their way out of an architectural problem, and it maps the Zscaler Zero Trust Exchange to four pillars: Hide, Segment, Shield and Deceive.

- The disclosures are led by CVE-2026-123007 and CVE-2026-123633, and exploitation occurs in the protocol-processing layer before a request reaches application logic or the authentication gateway.
- Proof-of-concept exploits succeeded against standard NGINX servers serving only static web content, with zero backend code or third-party modules enabled.
- By pairing the flaw with common operating system exploits, researchers demonstrated complete container breakout to full root control over underlying cloud hosts.
- Five independent research teams found the flaws concurrently using frontier AI reasoning models, and public commit messages tipped off observers days before official advisories were released.
- The Zscaler pillars cited are ZPA (App Connectors make outbound-only connections to the cloud broker), Autonomous User-to-App Segmentation, ZPA Autonomous Application Shield (inline protection signatures deployed at the broker), and Zscaler Deception (decoys that alert the SOC).

*How does this apply:* Example: A customer running NGINX-based API gateways or remote-access portals while waiting for vendor patches might review moving administrative consoles and private API gateways behind ZPA's outbound-only App Connectors, as the post's action plan recommends.

<sub>Check: fact-checked because writer flagged low confidence · Writer was unsure about: The source describes both 'five critical remote code execution (RCE) vulnerabilities' and a single 'decade-old NGINX flaw' found by five teams, so the exact count of distinct vulnerabilities versus one underlying flaw is ambiguous in the source.; The source does not explicitly state that ZPA Autonomous Application Shield has signatures specific to CVE-2026-123007 or CVE-2026-123633, so the card does not claim it.</sub>

### ⚪ Support for New SSPM Controls for Microsoft 365
release-notes · SSPM, Data Protection · 2026-12-01 · importance 3 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-01&id=1547152)

Zscaler has increased the number of SaaS Security Posture Management (SSPM) controls for Microsoft 365 in Advanced SSPM, adding 44 new controls. This ZIA release note was deployed on December 1, 2026.

- 44 new SSPM controls are supported for Microsoft 365 in Advanced SSPM.
- Additional scopes must be added for the new controls.
- The Zscaler defined or custom connector must be reauthorized so the scopes take effect on the controls.
- Related documentation: "Authorizing a Custom Zscaler Connector for Microsoft Applications" and "Permissions for Onboarding SaaS Apps for SSPM".
- Listed in the ZIA release notes under DLP for the zscalertwo.net cloud, deployed December 1, 2026.

*How does this apply:* Example: A security team using Advanced SSPM for Microsoft 365 could reauthorize its Microsoft 365 connector with the added scopes so the 44 new controls take effect on its posture checks.

<sub>Check: Layer 1 code check</sub>

### ⚪ Privileged Remote Access (PRA) Portal Timeout Enhancement
release-notes · ZPA, Privileged Remote Access · 2026-12-01 · importance 3 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-01&id=1546819)

ZPA release notes deployed December 1, 2026 state that admins can now configure portal idle timeout for user portals and privileged portals, including the idle timeout duration and when the timeout warning appears. Users can delay the timeout up to three times, and portal sessions have a maximum duration of 7 days.

- Portal idle timeout can be configured for both user portals and privileged portals, including the idle timeout duration and when the timeout warning appears.
- Users can delay the timeout up to three times.
- The maximum portal session duration is 7 days, whether the portal is in use or idle.
- Reauthentication is required when the portal expires and when the maximum portal session duration is reached.
- Configuration is documented in the Configuring Privileged Portals, Editing Privileged Portals, Configuring User Portals and Editing User Portals help articles.

*How does this apply:* Example: An admin could set a shorter idle timeout and an earlier warning on a privileged portal used for server administration, so idle sessions expire and users must reauthenticate.

<sub>Check: Layer 1 code check</sub>

### ⚪ Auto-Deploy ZDX Wizard
release-notes · ZDX · 2026-12-01 · importance 3 · [source](https://help.zscaler.com/zdx/release-upgrade-summary-2026?applicable_category=zdxcloud.net&deployment_date=2026-12-01&id=1547133)

A new Auto-Deploy ZDX Wizard lets first-time Digital Experience (ZDX) admins deploy ZDX through a wizard to start monitoring applications and their Digital Experience. This item appears in the ZDX release notes dated December 1, 2026.

- Eligibility: admins who have never deployed ZDX and have a ZDX Standard subscription.
- Access in the Zscaler Admin Console from Experience Center Landing Page > Learn More.
- Also accessible from Navigation Menu > Digital Experience > Overview or Learn More.
- Purpose: start monitoring Digital Experience for your users and their applications.
- Further details are in the help article "Using the Auto-Deploy ZDX Wizard".

*How does this apply:* Example: An admin with a ZDX Standard subscription who has never deployed ZDX could open the wizard from the Experience Center Landing Page to begin monitoring Digital Experience for their users' applications.

<sub>Check: Layer 1 code check</sub>

### ⚪ Staying the Course on Post-Quantum Cryptography: Why Cryptographic Agility Matters
announcements · company · 2026-12-01 · importance 3 · [source](https://www.zscaler.com/blogs/product-insights/staying-course-post-quantum-cryptography-why-cryptographic-agility-matters)

A Zscaler blog post responds to Anthropic research describing a new theoretical weakness in the mathematical foundations of certain post-quantum algorithms, including ML-KEM and ML-DSA. Zscaler states that nothing is broken, there is no CVE and there is nothing to patch, and it recommends that organizations continue post-quantum migration while prioritizing cryptographic agility.

- Anthropic's research introduces a quantum algorithm with quasi-polynomial asymptotic complexity for certain structured-lattice problems, including variants of the problems underlying ML-KEM (FIPS 203) and ML-DSA (FIPS 204); the source says its computational requirements against current NIST standards are substantially higher than those of previously known attacks.
- On November 30, 2026, the Cryptography Incident Review Group (CIRG) published an initial assessment recommending continued transition to post-quantum cryptography, the highest security levels applications can reasonably support, and a priority on cryptographic agility and algorithm diversity.
- Hybrid key exchange has been the default approach for Zscaler Quantum Shield customers, and Hybrid ML-KEM, which combines ML-KEM with classical elliptic curve Diffie-Hellman, remains Zscaler's recommended approach for post-quantum key exchange.
- Zscaler says Quantum Shield customers can transition to future quantum-resistant algorithms within the service without requiring hardware replacement.
- NIST selected HQC, a key encapsulation mechanism based on error-correcting codes, for standardization as an alternative to ML-KEM.

*How does this apply:* Example: A security team that is considering pausing its post-quantum rollout after hearing about the Anthropic research could use this post to keep its hybrid ML-KEM migration on track and to continue cryptographic discovery with Zscaler's PQC visibility capabilities.

<sub>Check: Layer 1 code check</sub>

### ✅ Fear No Block: The Zero-Downtime Guide to Enforcing Microsegmentation
announcements · Microsegmentation · 2026-12-01 · importance 3 · [source](https://www.zscaler.com/blogs/product-insights/fear-no-block-zero-downtime-guide-enforcing-microsegmentation)

A Zscaler blog post published December 1, 2026 by Principal Product Manager Malitha Thirumalai describes how to move Zscaler Microsegmentation (ZMS) rules from observation to strict enforcement using a three-stage lifecycle: ALLOW → SIM_BLOCK → BLOCK. It includes a triage checklist for simulated violations and a 4-week runbook toward zero-downtime enforcement.

- Lifecycle stages per the source: ALLOW forwards packets and generates sampled flow logs and connection telemetry. SIM_BLOCK (Simulation Mode) forwards packets and generates detailed SIMULATED_DENY security logs. BLOCK drops packets in-kernel and generates high-fidelity DENY alerts and SOC violation feeds.
- The triage checklist for simulated violations has three steps. First, identify infrequent and long-tail workloads such as DR drills, month-end/quarter-end financial runs and monthly patch deployments. Second, isolate shadow protocols such as clear-text LDAP (port 389 instead of 636) and internal SMBv1 shares. Third, validate directionality.
- Weeks 1–2 of the runbook: deploy the ZMS agent in passive monitoring mode, group workloads into Resource Groups (RGs) using metadata tags, and review the App Map. Then draft least-privilege policies and set default catch-all perimeter rules to SIM_BLOCK.
- Week 3 of the runbook: run policies in SIM_BLOCK for a minimum of 7 to 14 days and conduct weekly log triage using the Flow Log Aggregation reports.
- Week 4 of the runbook: promote to BLOCK once simulated denials drop to zero unexplained events. Monitor live drop counters during the initial 48 hours and integrate ZMS drop events into your SIEM/SOAR platform.

*How does this apply:* Example: A team segmenting a billing application tier could set its catch-all rules to SIM_BLOCK and review the SIMULATED_DENY logs to spot a month-end batch database sync before promoting the policy to BLOCK.

<sub>Check: fact-checked because writer flagged low confidence · Writer was unsure about: The post byline is dated November 30, 2026, while the feed metadata gives a publish date of December 1, 2026; the card uses the metadata date.; The feed categorizes this as an announcement, but the post reads as a how-to guide and does not explicitly say SIM_BLOCK or any capability is newly released, so the card does not describe it as new.</sub>

### ⚪ Business Continuity Insights Planner
release-notes · ZPA · 2026-11-30 · importance 3 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-30&id=1542165)

Zscaler's ZPA release notes for November 30, 2026 introduce the Business Continuity Insights Planner, an infrastructure planning sizing tool for Private Cloud Controllers and Private Service Edges. It recommends vCPU, RAM, storage, and instance count based on user load and throughput, with N+1 redundancy guidance.

- Infrastructure planning sizing tool for Private Cloud Controllers and Private Service Edges.
- Provides vCPU, RAM, storage, and instance count recommendations.
- Recommendations are based on user load and throughput.
- Includes N+1 redundancy guidance to support resilient failover deployments.
- Listed in the ZPA release notes with a deployment date of November 30, 2026; see "Viewing the Business Continuity Insights Planner" for details.

*How does this apply:* Example: An infrastructure team planning a Private Service Edge deployment could enter its expected user load and throughput into the planner to get vCPU, RAM, storage, and instance count recommendations, including N+1 redundancy guidance for failover.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector 5.0.0.1320 Enhancements and Fixes
release-notes · Client Connector · 2026-11-30 · importance 3 · [source](https://help.zscaler.com/zscaler-client-connector/client-connector-app-release-summary-2026?applicable_category=Windows&applicable_version=5.0.0.1320&deployment_date=2026-11-30&id=1547401)

Zscaler Client Connector 5.0.0.1320 for Windows, published November 30, 2026, excludes two additional eMudhra root certificates from its trusted certificate list. It also fixes a range of issues, including Microsoft Teams call drops, Disaster Recovery activation over VPN, and Private Access stability.

- Updates Zscaler Client Connector to exclude two additional eMudhra root certificates from its trusted certificate list.
- Fixes Microsoft Teams calls disconnecting after about 30 seconds under these conditions: multiple Windows QoS policies prioritized Teams traffic on a device with a Wi-Fi 7 network adapter connected to a mesh Wi-Fi network. The cause was how Client Connector applied transmit checksum offload settings.
- Fixes Internet & SaaS Disaster Recovery not activating while connected to a VPN when another configured DNS server responded with the required Disaster Recovery TXT record before the VPN DNS server did.
- Fixes an issue where logged-out users could uninstall the app without the configured password if Client Connector was installed using a policy token for an app profile with the Machine Tunnel enabled.
- Removes service status notifications for connections and disconnections of Internet Security, Private Access, and a Private Access Partner Tenant from both end user notifications and the notification history page in the app.

*How does this apply:* Example: An IT team whose Windows users report Microsoft Teams calls dropping after about 30 seconds on Wi-Fi 7 laptops connected to mesh Wi-Fi, with QoS policies prioritizing Teams, could review this release when planning their Client Connector upgrade.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector 4.10.0.73 Enhancements and Fixes
release-notes · Client Connector, AI Security · 2026-11-30 · importance 3 · [source](https://help.zscaler.com/zscaler-client-connector/client-connector-app-release-summary-2026?applicable_category=macOS&applicable_version=4.10.0.73&deployment_date=2026-11-30&id=1547820)

Zscaler Client Connector 4.10.0.73 for macOS, deployed November 30, 2026, adds wildcard-based VPN Gateway Bypass domains, restarts Z-Tunnel immediately after wake, and can automatically install the Endpoint AI Security module. It also excludes two more eMudhra root certificates from its trusted list, restores the Drop IPv6 in Dual Stack Network setting in Transparent Proxy-based Interception mode, and fixes a Kerberos ticket refresh issue.

- Excludes two additional eMudhra root certificates from Zscaler Client Connector's trusted certificate list (see the trust post).
- Supports wildcard-based domain bypasses using VPN Gateway Bypass in App Profiles.
- Restarts Zscaler Tunnel (Z-Tunnel) immediately after a device wakes from sleep, regardless of the Reconnect Tunnel on System Wakeup setting in the user's app profile.
- Automatically installs the Endpoint AI Security module through Zscaler Client Connector for Authentication Service users when the Endpoint AI Security service entitlement is enabled.
- Reverts behavior in only versions 4.5.2.386, 4.7.0.393, 4.8.0.295, 4.10.0.54, and 5.0.0.963 that ignored the Drop IPv6 in Dual Stack Network setting in Transparent Proxy-based Interception mode; the forwarding profile setting is applied again.

*How does this apply:* Example: A macOS admin could replace a long list of individual VPN Gateway Bypass domains in an App Profile with a single wildcard entry after upgrading users to 4.10.0.73.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector 5.0 Enhancements and Fixes
release-notes · Client Connector · 2026-11-30 · importance 3 · [source](https://help.zscaler.com/zscaler-client-connector/client-connector-app-release-summary-2026?applicable_category=Linux&applicable_version=5.0&deployment_date=2026-11-30&id=1547845)

Zscaler Client Connector 5.0 for Linux, deployed November 30, 2026, modernizes the app to show clear status and actionable, natural-language guidance. It also adds TLS 1.3 support, Ubuntu 26 support, installation changes and certificate trust updates.

- Supports TLS 1.3: Client Connector automatically connects using TLS 1.3 and falls back to TLS 1.2 if the server doesn't support TLS 1.3; it also updates OpenSSL to version 3.5.7 and POCO C++ Libraries to version 1.14.
- Installation changes: Red Hat Package Manager (RPM) downloads now provide the standalone RPM package instead of a TAR archive, and Client Connector bundles its own Qt and Qt WebEngine, so these no longer must be installed through the system package manager.
- Supports Ubuntu 26, adds French and German based on the device's localization settings, and supports a custom logo in place of the Zscaler logo in the new UI screens and pop-up notifications.
- Excludes compromised TLS intermediate certificates associated with digital certificate provider eMudhra when loading root certificates, and excludes two additional eMudhra root certificates from its trusted certificate list.
- Adds an option to allow Zscaler to retrieve and analyze Client Connector log bundles to expedite resolution of customer-reported issues; Zscaler recommends enabling this feature.

*How does this apply:* Example: An IT team managing RPM-based Linux endpoints could deploy the standalone RPM package for Client Connector 5.0 without separately installing Qt and Qt WebEngine through the system package manager.

<sub>Check: Layer 1 code check</sub>

### ⚪ Beyond PAC Files: Modernising Proxy Configuration with RFC 10088
announcements · ZIA · 2026-12-03 · importance 2 · [source](https://www.zscaler.com/blogs/product-insights/beyond-pac-files-modernising-proxy-configuration-rfc-10088)

A Zscaler blog post by Chief Scientist Yaroslav Rosomakho explains RFC 10088, "Communicating Proxy Configurations in Provisioning Domains," a standard Zscaler contributed to. It replaces JavaScript-based PAC files with declarative, structured JSON proxy configuration. The post describes the standard itself and does not announce any Zscaler product feature or availability.

- Proxy configuration is expressed as structured JSON built on the IETF Provisioning Domain (PvD) architecture. It has two main elements: "proxies" (endpoints, protocols, properties) and "proxy-match" (ordered rules matching DNS names, IP addresses and subnets, and TCP or UDP port ranges).
- RFC 10088 defines a registry of proxy protocol types, initially covering SOCKS5, HTTP CONNECT, HTTPS CONNECT, CONNECT-UDP, CONNECT-IP, and CONNECT-TCP, which is relevant to MASQUE for UDP and IP traffic.
- Clients that already know a proxy hostname can retrieve configuration over HTTPS from a well-known endpoint (for example https://proxy.example.org/.well-known/pvd). A new DNS HTTPS/SVCB service parameter, pvd, can advertise that this information is available.
- Destination rules can only narrow, never expand, the traffic a client is already permitted to send through a proxy. Proxies discovered through network provisioning are not trusted unless clients are explicitly provisioned to trust them.
- Real-world adoption depends on support from operating systems, applications, endpoint software, and proxy implementations, and existing PAC deployments will not disappear overnight.

*How does this apply:* Example: A customer that maintains complex PAC files might use this post to understand how a declarative RFC 10088 configuration could send traffic for internal application domains to a private proxy and all other traffic to an internet proxy, as in the blog's sample configuration.

<sub>Check: Layer 1 code check</sub>

### ✅ Enhancements to Non-RFC Compliant HTTP Traffic
release-notes · ZIA · 2026-12-01 · importance 2 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-01&id=1542174)

ZIA now lets admins exempt URL categories, cloud applications, or cloud application categories from being blocked when their traffic is not compliant with RFC HTTP protocol standards. Matching new fields were added to the Advanced Settings APIs (ZIA release notes, December 1, 2026).

- Configured on the Advanced Settings page using the URL Category Exemptions for Non-RFC HTTP and Exempted Cloud Applications for Non-RFC HTTP fields.
- Exemptions can apply to URL categories, cloud applications, or cloud application categories.
- New API fields nonRfcHttpBypassUrlCategories and nonRfcHttpBypassWebApp are available in the AdvancedSettings model referenced by the /advancedSettings APIs.
- Source documentation: Configuring Advanced Settings (UI) and Advanced Settings (API).

*How does this apply:* Example: An admin whose users rely on a business cloud application that is being blocked for non-RFC compliant HTTP traffic could add that application to the Exempted Cloud Applications for Non-RFC HTTP field, or set it through the /advancedSettings API.

<sub>Check: fact-checked because availability, licensing or pricing language, writer flagged low confidence · Writer was unsure about: The mapping of cloud application categories to the Exempted Cloud Applications for Non-RFC HTTP field is inferred from the source's use of "respectively"; the source does not state this mapping explicitly.</sub>

<details><summary>Skipped items</summary>

- Support for Microtenants in VPN (for Legacy Apps) · duplicate · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-02&id=1542978)

</details>

<details><summary>Source coverage</summary>

- ZIA release notes 2026: 4 new
- Endpoint DLP release notes 2026: 0 new
- ZPA release notes 2026: 5 new
- ZPA App Connector release notes 2026: 0 new
- ZPA Private Service Edge release notes 2026: 0 new
- ZPA Network Connector release notes 2026: 0 new
- ZPA Private Cloud Controller release notes 2026: 0 new
- ZDX release notes 2026: 2 new
- Client Connector release notes 2026: 1 new
- Client Connector (Windows) release notes 2026: 2 new
- Client Connector (macOS) release notes 2026: 5 new
- Client Connector (iOS) release notes 2026: 1 new
- Client Connector (Android) release notes 2026: 1 new
- Client Connector (ChromeOS) release notes 2026: 1 new
- Client Connector (Linux) release notes 2026: 1 new
- ZDX Module release notes 2026: 0 new
- Zero Trust Cloud release notes 2026: 0 new
- Zero Trust Cloud VDI release notes 2026: 0 new
- Zero Trust Branch release notes 2026: 1 new
- Microsegmentation release notes 2026: 0 new
- DSPM release notes 2026: 0 new
- Risk360 release notes 2026: 0 new
- Agentic SOC release notes 2026: 0 new
- Exposure Management release notes 2026: 0 new
- Unified Vulnerability Management release notes 2026: 0 new
- Identity Protection release notes 2026: 0 new
- ITDR release notes 2026: 0 new
- Deception release notes 2026: 0 new
- AI Asset Management release notes 2026: 0 new
- Secure Access to AI Apps release notes 2026: 0 new
- Secure AI Apps & Infrastructure release notes 2026: 0 new
- Workflow Automation release notes 2026: 0 new
- Authentication Service release notes 2026: 1 new
- Zscaler Cellular release notes 2026: 0 new
- ZSDK release notes 2026: 0 new
- Zscaler blogs: 10 new
- Press releases (zscaler.com/press): 1 new (3 recently edited pages checked)
- Press releases (ir.zscaler.com): not read (HTTP 403)
- GovCloud items ignored: 0
- Trust portal: 7 open posts for your clouds and data centers, 7 kept on the Data Center tab

</details>

<details><summary>Cost by step (estimate)</summary>

- data_center_rules: $0.04
- triage: $0.16
- write_cards: $0.79
- fact_check: $0.35
- API calls: 40

</details>