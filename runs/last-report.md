# Zscaler News refresh · Dec 14, 2026

Window: **Nov 28 to Dec 14, 2026** · Model: Claude Opus 5.5 (effort: high) · Run `2026-12-14-1507`

**Headline:** NemesIIS IIS RCE exploited, AI agent security launch, PQC TLS inspection

| Cards | ⭐ Highlights | ✅ Verified | ⚪ Auto-checked | 📋 Digests | ⚠️ Held | Skipped | Est. cost |
|---|---|---|---|---|---|---|---|
| 37 | 17 | 19 | 18 | 7 | 0 | 10 | $1.84 |

**To publish:** review below, then **Merge** this pull request. To reject everything, close it without merging.

## Data Center tab

- ZIA on zscalertwo.net: latest release deployed 2026-12-14
- ZIA on zscalerthree.net: latest release deployed 2026-12-14
- ZPA on private.zscaler.com: latest release deployed 2026-12-11
- ZPA on zpatwo.net: latest release deployed 2026-12-11

**Events that matter (6)**

- 🟠 **Customer impact** · **Advisory** · ZIA Backup & Restore — Upcoming Change to Restore Window · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32776)
- 🟠 **Customer impact** · **Advisory** · Jira and Confluence - SSPM and API CASB scanning stopped working · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32931)
- 🟠 **Customer impact** · **Advisory** · Deprecation of Enrollment for Outdated Zscaler Client Connector Releases [Update] · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/33071)
- 🟠 **Customer impact** · **Advisory** · External Infrastructure Issue (Microsoft Azure) · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/33186)
- 🟠 **Customer impact** · **In Progress** · CASB scanning failures with Service Now · zscalertwo.net, zscalerthree.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/33191)
- 🟠 **Customer impact** · **Upcoming** · Trust Portal Scheduled Maintenance · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/33116)

**Security Trust Posts (3)**

- Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32751)
- Zscaler update on NGNIX CVEs - NGINX2Root Flaws · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/32841)
- Zscaler update on CVE-2026-142748 (NemesIIS) in ASP.NET Framework and CVE-2026-105519 in Microsoft IIS · zscalertwo.net, zscalerthree.net, private.zscaler.com, zpatwo.net · [Trust post](https://trust.zscaler.com/zscaler.net/posts/33111)

## Cards in this update

### ✅ Zscaler Accelerates the Transition to Post-Quantum Security
corporate · company · 2026-12-03 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/blogs/company-news/zscaler-accelerates-transition-post-quantum-security)

On December 3, 2026, Zscaler published a statement backing the call to accelerate post-quantum migration. It follows a December 2, 2026 joint statement from the Office of the National Cyber Director, the NSA and CISA, and outlines how Zscaler Quantum Shield and the Zero Trust Exchange support post-quantum readiness.

- On December 2, 2026, the Office of the National Cyber Director, the National Security Agency (NSA) and the Cybersecurity and Infrastructure Security Agency (CISA) issued a joint statement on recent advances in cryptographic and cybersecurity capabilities, and the NSA has called for an immediate acceleration of post-quantum migration.
- Cryptographic discovery and visibility: Zscaler Quantum Shield and the Zero Trust Exchange provide visibility into cryptography used across enterprise communications, identify quantum-vulnerable dependencies and inform migration priorities.
- Post-quantum protection: Zscaler uses hybrid post-quantum cryptography to protect communications against emerging cryptographic threats, including harvest now, decrypt later attacks.
- Cryptographic agility: cryptographic improvements are deployed centrally through Zscaler's cloud-delivered Zero Trust architecture, reducing dependence on individual application upgrades and hardware replacement cycles.
- Zscaler encourages organizations to accelerate adoption of NIST-standardized post-quantum cryptography and to make quantum readiness a fundamental requirement of their security architecture.

*How does this apply:* Example: A security team planning its post-quantum migration might use Quantum Shield's cryptographic discovery to see where quantum-vulnerable cryptography appears in its enterprise communications and decide which areas to prioritize.

<sub>Check: fact-checked because corporate news, high importance (likely highlight)</sub>

### ✅ Health360: The Answer to the Question, "What Is My Zscaler Operational Health?"
announcements · Health360 · 2026-12-02 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/blogs/product-insights/health360-how-healthy-is-my-zscaler-deployment)

Zscaler announced Health360, a new solution in its suite of platform analytics in Experience Center that shows customers their Zscaler operational health as a score, with trends and prescriptive remediation steps. It organizes operational health into three pillars: best practice health, connector health and service health.

- Health360 is included in Zscaler's platform analytics suite (alongside adoption analytics and cost savings analytics), which the source says are all available for free in Experience Center.
- Best practice health continuously evaluates tenant configurations, including a tunnel check of every GRE/IPSec location against redundancy, monitoring and capacity criteria, plus detection of double-tunneling and suboptimal load distribution; it also offers peer benchmarking and the option to exclude checks that don't apply.
- Connector health evaluates each connector type (GRE/IPSec tunnels, Client Connector, App Connector, Zero Trust Branch and Cloud Connectors) across availability, performance and capacity, with drill-downs.
- Service health shows which Zscaler service locations process your traffic, which traffic-steering mechanisms direct it there, and what latency Zscaler adds and whether it is within Zscaler's SLOs.
- Health360 is not a troubleshooting tool (ZDX) or a risk quantification tool (Risk360); to get started, customers contact their Zscaler Sales Engineer or Technical Success Manager.

*How does this apply:* Example: A network team forwarding branch traffic over GRE tunnels could use the Health360 tunnel best practice check to see which office locations fall short on tunnel redundancy or monitoring.

<sub>Check: fact-checked because availability, licensing or pricing language, high importance (likely highlight)</sub>

### ✅ Zscaler Extends AI Guard to Audio Workflows Using NVIDIA Nemotron
announcements · AI Guard · 2026-12-01 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/press/zscaler-extends-ai-guard-audio-workflows-using-nvidia-nemotron-speech)

On December 1, 2026, Zscaler announced that Zscaler AI Guard can now inspect uploaded and streamed audio files in real time using NVIDIA Nemotron 3.5 ASR, an open, multilingual speech recognition model. The integration into the Zscaler Zero Trust Exchange platform is intended to help prevent data leaks, prompt injection and data poisoning from audio before it reaches enterprise AI platforms.

- Zscaler AI Guard uses the NVIDIA Nemotron 3.5 ASR model to turn uploaded and streamed audio into text in real time, so audio can be inspected before AI platforms process it.
- Because Nemotron 3.5 ASR is an open model, Zscaler deploys it within its own infrastructure, so customer audio and transcripts are processed entirely inside the Zscaler platform.
- The stated aim is to apply Zero Trust and data protection policies to audio inputs and to help stop data leakage, prompt injection and data poisoning across enterprise AI platforms.

*How does this apply:* Example: An employee uploads a recorded meeting to an enterprise AI chatbot to get a transcript and action items, and AI Guard inspects the audio inline so data protection policies can be applied before the AI platform processes it.

<sub>Check: fact-checked because high importance (likely highlight), writer flagged low confidence · Changes: removed 1 unsupported bullet(s): The source says attackers embed instructions that bypass text-based safeguards and then access the content once it is transcribed. It does not say the instructions take effect on transcription, so the card misstates the mechanism. · Writer was unsure about: The release does not state an availability stage, such as general availability or preview, or any licensing requirements, so the card makes no availability claim beyond the announcement's statement that AI Guard 'can now' inspect audio.; The release refers to both 'uploaded and streamed audio files' and 'inline inspection of uploaded audio files'. How fully streamed audio is covered is not detailed.</sub>

### ✅ Direct Traffic Forwarding to Internet & SaaS from Zero Trust Browser
release-notes · Zero Trust Browser, ZIA · 2026-11-30 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-30&id=1546916)

Zero Trust Browser now supports direct traffic forwarding to Internet & SaaS (ZIA) from both the Enterprise Browser and the Browser Extension. The release note says this secures endpoints and closes security gaps where traditional kernel agents cannot be deployed.

- Zero Trust Browser supports direct traffic forwarding to Internet & SaaS (ZIA).
- Forwarding is supported from both the Enterprise Browser and the Browser Extension.
- Targeted at cases where traditional kernel agents cannot be deployed, such as unmanaged bring-your-own devices, contractors and third-party vendors.
- Published in the ZIA release notes (Browser section), deployed November 30, 2026.
- Details are in the help article "Forwarding Traffic to Internet & SaaS and Private Access from Zero Trust Browser".

*How does this apply:* Example: An organization whose contractors use their own unmanaged laptops, where a kernel agent cannot be deployed, could have those users work through the Zero Trust Browser so their traffic is forwarded to Internet & SaaS (ZIA).

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ Direct Traffic Forwarding to Private Access from Zero Trust Browser
release-notes · Zero Trust Browser, ZPA · 2026-11-30 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-30&id=1546917)

Zero Trust Browser now supports direct traffic forwarding to Private Access (ZPA) from the Enterprise Browser and Browser Extension. This is aimed at cases where traditional kernel agents cannot be deployed, such as unmanaged bring-your-own devices, contractors, and third-party vendors.

- Traffic can be forwarded directly to Private Access (ZPA) from the Zero Trust Browser's Enterprise Browser and Browser Extension.
- Intended for cases where traditional kernel agents cannot be deployed, such as unmanaged bring-your-own devices, contractors, and third-party vendors.
- Enterprise Browser and Browser Extension client types can be enabled in Access or Timeout policies.
- These client types are logged in both User Activity and User Status Diagnostics.
- Listed in the ZPA release notes (Browser section) with a deployment date of November 30, 2026.

*How does this apply:* Example: A company that gives a third-party vendor access to an internal application could have the vendor use the Enterprise Browser or Browser Extension to reach it through Private Access, then reference that client type in an Access policy.

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ ThreatLabz 2026 Report: Routers, Cameras, and Decade-Old Bugs – Inside the 2026 IoT/OT Threat Increase
threatlabz · ThreatLabz · 2026-11-30 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/blogs/security-research/threatlabz-2026-report-routers-cameras-and-decade-old-bugs-inside-2026-iot)

On November 30, 2026, Zscaler ThreatLabz published its 2026 IoT/OT threat findings, which replace the IoT/OT portion of what was previously the combined Mobile, IoT, & OT Threat Report. The findings show IoT malware activity rising, driven by the Mirai botnet, command injection against routers and cameras, and exploitation of old, unpatched vulnerabilities.

- ThreatLabz blocked over 7.4 million IoT malware transactions from September 2025 through August 2026, a 53.8% year-over-year increase in unique payload transactions.
- Mirai accounted for 92.9% of unique payloads. Routers made up 69.7% of device-targeted attacks and cameras 23.9%, with the camera share driven almost entirely by Hikvision exploitation (CVE-2021-36260).
- Command injection drives 95.4% of device-targeted exploitation. The oldest CVE in the dataset is CVE-2013-3307 (Linksys), at 13 years old, though Zscaler says those attempts are likely the result of scanning activity.
- Germany became the top target at 22.5% of IoT attack activity, a 78.8% increase over 2025. The US fell to second at 17.7%, down from 54% in 2025.
- Manufacturing and Technology together account for over 74% of observed IoT malware attacks, while Finance & Insurance rose 703.6% year over year.

*How does this apply:* Example: A manufacturing customer running older routers and IP cameras could use these findings to review its end-of-life device inventory and discuss segmenting devices it cannot patch.

<sub>Check: fact-checked because ThreatLabz research, high importance (likely highlight)</sub>

### ✅ Preparing For The Quantum Era: An Executive Roadmap For Post-Quantum Cryptography
threatlabz · ThreatLabz · 2026-12-04 · importance 3 · ⭐ highlight · [source](https://www.zscaler.com/blogs/security-research/preparing-quantum-era-executive-roadmap-post-quantum-cryptography)

A Zscaler blog by Deepen Desai and Satish Madiraju, published December 4, 2026, gives executives a roadmap for post-quantum cryptography (PQC) migration after recent government and browser announcements. It maps the NSA's six immediate PQC actions to Zscaler capabilities such as the PQC Visibility Report and hybrid post-quantum key exchange for TLS inspection.

- Drivers cited: the NSA issued an advisory on December 2, 2026 calling for an accelerated PQC transition, and the UK NCSC reinforced it the same day; Google Chrome announced on December 3 that it is moving to distrust ECC P-256 CA keys beginning in March 2027.
- The Zscaler PQC Visibility Report is a dashboard in the Zero Trust Exchange (Analytics > Interactive Reports > Web Activity > Post Quantum Cryptography Visibility); the same cryptographic details are in transaction logs and can be streamed through Nanolog Streaming Service (NSS) to support a Cryptographic Bill of Materials (CryptoBOM).
- Zscaler's inline TLS inspection uses hybrid key exchange that pairs ECDHE with ML-KEM (standardized under FIPS 203); admins can require hybrid key exchange on standard traffic and standalone ML-KEM where regional compliance requires it.
- Recommended program: name an executive sponsor and migration lead, then work in three tiers: crown-jewel apps and long-lived data, third-party/SaaS/API ecosystems, then legacy, IoT and OT (using ZPA user-to-app segmentation where TLS 1.3 with hybrid ML-KEM is not supported).
- Zscaler cloud telemetry: more than 50% of observed transactions offered PQC each month from January through November 2026, peaking at nearly 56% in June, and monthly PQC-secured transaction volume nearly doubled from June through November 2026.

*How does this apply:* Example: A security team preparing its response to the NSA advisory could use the PQC Visibility Report to see where classical key exchanges still appear, then put internet-facing applications first in its migration plan.

<sub>Check: fact-checked because ThreatLabz research</sub>

### ✅ Zero Trust Branch 8.3.0
release-notes · Zero Trust Branch · 2026-12-03 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zero-trust-branch/release-upgrade-summary-2026?applicable_category=goairgap.com&deployment_date=2026-12-03&id=1547383)

Zero Trust Branch 8.3.0, deployed December 3, 2026, adds SD-WAN enhancements including policy-based NAT, BGP/OSPF route sharing over the routed tunnel, and several Private Access options. It also adds a Dragos Platform integration, China Connection Proxy support, expanded SNMPv3 protocols and self-service appliance onboarding in the Zscaler Admin Console.

- Policy-based NAT: for any forwarding policy that uses a WAN interface as egress, admins can choose SNAT or No NAT, and these rules take precedence over site-level NAT (MASQUERADE) settings.
- Private Access M-Tunnel TCP idle timeout is now configurable, with a 10-minute default and a 90-minute maximum; the source advises consulting internal security teams before changing it.
- Custom synthetic IP address ranges for Private Access must use a /16 mask and fall within CGNAT or RFC 1918 IP address space.
- Routing Private Access traffic to a configured Private Service Edge broker, as an alternative to the default Public Service Edge, is in Preview.
- SNMPv3 now supports SHA-2 family authentication (SHA-224 through SHA-512/256) and AES-192/AES-256 privacy encryption, and SNMP polling via the WAN interface is disabled by default.

*How does this apply:* Example: A customer whose warehouse IoT devices lose Private Access sessions while moving between facility zones could work with its security team to raise the M-Tunnel TCP idle timeout above the 10-minute default, up to the 90-minute maximum.

<sub>Check: fact-checked because availability, licensing or pricing language</sub>

### ⚪ Support for Dedicated Geolocalized IP
release-notes · ZIA · 2026-12-01 · importance 3 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-01&id=1529358)

ZIA now supports Dedicated Geolocalized IP, which lets global organizations subscribe to dedicated geo IP addresses that are unique to the organization and mapped to the country of their choice. Users can then forward traffic through these dedicated source IP addresses to destinations that require that country's local source IP address for access.

- Dedicated Geolocalized IP uses Geo IP forwarding policies to forward traffic through the dedicated source IP addresses.
- In the Zscaler Admin Console, a new Geolocalized IP tab on the Infrastructure > Internet & SaaS > Dedicated IP page lists the dedicated geo IP addresses that Zscaler has provisioned for your organization for the countries you selected.
- The cloud service API adds a new endpoint, GET /geoLocalized, to the Forwarding Control Policy endpoint category; it retrieves a list of an organization's geolocalized IP addresses.
- This appears in the ZIA release notes with a deployment date of December 1, 2026.

*How does this apply:* Example: A global organization whose users must reach a destination that only accepts a specific country's local source IP address could subscribe to a dedicated geo IP for that country and use a Geo IP forwarding policy to send that traffic through it.

<sub>Check: Layer 1 code check</sub>

### ⚪ Support for New SSPM Controls for Microsoft 365
release-notes · SSPM · 2026-12-01 · importance 3 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-01&id=1547152)

Zscaler has increased the number of SaaS Security Posture Management (SSPM) controls for Microsoft 365 in Advanced SSPM, adding 44 new supported controls. Customers must add additional scopes and reauthorize their connector for the new controls to take effect.

- 44 new SSPM controls are supported for Microsoft 365 in Advanced SSPM.
- Additional scopes must be added for the new controls.
- The Zscaler defined or custom connector must be reauthorized so the scopes take effect on the controls.
- Related documentation: "Authorizing a Custom Zscaler Connector for Microsoft Applications" and "Permissions for Onboarding SaaS Apps for SSPM".
- Listed in the ZIA release notes (DLP section) with a deployment date of December 1, 2026, for zscalertwo.net.

*How does this apply:* Example: A security team using Advanced SSPM for Microsoft 365 could reauthorize its Zscaler connector with the additional scopes so the new controls can assess its tenant's posture.

<sub>Check: Layer 1 code check</sub>

### ⚪ Staying the Course on Post-Quantum Cryptography: Why Cryptographic Agility Matters
announcements · company · 2026-12-01 · importance 3 · [source](https://www.zscaler.com/blogs/product-insights/staying-course-post-quantum-cryptography-why-cryptographic-agility-matters)

A Zscaler blog post responds to Anthropic's research describing a new theoretical weakness in the mathematical foundations of certain post-quantum algorithms, including ML-KEM and ML-DSA. It says nothing is broken, there is no CVE and there is nothing to patch, and it advises organizations not to pause post-quantum migration but to keep using hybrid key exchange and prioritize cryptographic agility.

- Anthropic's research introduces a quantum algorithm with quasi-polynomial asymptotic complexity for certain structured-lattice problems, including variants of those underlying ML-KEM (FIPS 203) and ML-DSA (FIPS 204). Its computational requirements against current NIST standards are substantially higher than those of previously known attacks.
- On November 30, 2026, the Cryptography Incident Review Group (CIRG) published its initial assessment. CIRG recommends continuing the transition to post-quantum cryptography, using the highest security levels applications can reasonably support, and prioritizing cryptographic agility and algorithm diversity.
- Hybrid key exchange, combining classical cryptography with post-quantum algorithms, has been the default key exchange approach for customers using Zscaler Quantum Shield. Hybrid ML-KEM remains Zscaler's recommended approach for post-quantum key exchange.
- Zscaler customers using Quantum Shield can transition to future quantum-resistant algorithms within the service without requiring hardware replacement.
- NIST selected HQC, a key encapsulation mechanism based on error-correcting codes, for standardization as an alternative to ML-KEM.

*How does this apply:* Example: A security team that is reconsidering its post-quantum rollout after hearing about the Anthropic research could use this guidance to keep its hybrid ML-KEM plans on track while continuing cryptographic discovery of systems that may be difficult to upgrade.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector 5.0 Enhancements and Fixes
release-notes · Client Connector · 2026-11-30 · importance 3 · [source](https://help.zscaler.com/zscaler-client-connector/client-connector-app-release-summary-2026?applicable_category=Linux&applicable_version=5.0&deployment_date=2026-11-30&id=1547845)

Zscaler Client Connector 5.0 for Linux, with release notes dated November 30, 2026, introduces a modernized UI with natural-language status guidance, custom logo support, French and German localization, installation changes, Ubuntu 26 support, and updated libraries. It also excludes compromised eMudhra TLS intermediate certificates and two additional eMudhra root certificates from trust.

- Updates POCO C++ Libraries to version 1.14 and OpenSSL to version 3.5.7.
- RPM downloads now provide the standalone RPM package instead of a TAR archive, and Client Connector bundles its own Qt and Qt WebEngine, so these no longer must be installed through the system package manager.
- The modernized UI and pop-up notifications support a custom logo in place of the Zscaler logo, and French and German are supported based on the device's localization settings.
- Adds an option to allow Zscaler to retrieve and analyze Client Connector log bundles to expedite resolution of customer-reported issues; Zscaler recommends enabling this feature.
- Adds support for Ubuntu 26, and excludes compromised TLS intermediate certificates associated with eMudhra, plus two additional eMudhra root certificates, from the trusted certificate list.

*How does this apply:* Example: A Linux desktop team deploying Client Connector 5.0 on Ubuntu 26 could install the standalone RPM or package without separately installing Qt through the system package manager and show their own company logo in the client UI.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zero Trust Browser Integration with Authentication Service
release-notes · Authentication Service, Zero Trust Browser · 2026-12-04 · importance 2 · [source](https://help.zscaler.com/authentication-service/release-upgrade-summary-2026?applicable_category=zslogin.net&deployment_date=2026-12-04&id=1547865)

The Zero Trust Browser is now integrated with the Authentication Service, according to the December 4, 2026 Authentication Service release notes. Admins can enable single sign-on (SSO) to the Zero Trust Browser via Authentication Service and assign roles to users migrated to Authentication Service.

- Zero Trust Browser is now integrated with the Authentication Service.
- Admins can enable single sign-on (SSO) to the Zero Trust Browser via Authentication Service.
- Roles can be assigned to users migrated to Authentication Service from the Administrative Entitlements page.
- Related documentation: Assigning Entitlements to Users and User Groups, and Managing Entitlements.
- Published in the Authentication Service release notes (zslogin.net) on December 4, 2026.

*How does this apply:* Example: An admin team that has migrated its administrators to Authentication Service could enable SSO to the Zero Trust Browser and assign those users roles from the Administrative Entitlements page.

<sub>Check: Layer 1 code check</sub>

### ⚪ Microtenant Support for VPN (for Legacy Apps)
release-notes · ZPA · 2026-12-02 · importance 2 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-02&id=1542713)

ZPA release notes for December 2, 2026 announce that role-based administration control via a Microtenant is now supported for VPN (for Legacy Apps). Admins can also enable approval-based access without an authentication domain when adding a Microtenant.

- Role-based administration control via a Microtenant is supported for VPN (for Legacy Apps).
- Approval-based access can be enabled without an authentication domain when adding a Microtenant.
- Contact Zscaler Support to enable this feature for your organization.
- Related documentation: About Microtenants, Configuring Microtenants, and Moving Resources from a Microtenant.

*How does this apply:* Example: An organization that delegates ZPA administration to separate teams could use a Microtenant to scope which admins manage its VPN (for Legacy Apps) configuration.

<sub>Check: Layer 1 code check</sub>

### ✅ Enhancements to Non-RFC Compliant HTTP Traffic
release-notes · ZIA · 2026-12-01 · importance 2 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-01&id=1542174)

ZIA now lets administrators exempt URL categories, cloud applications, or cloud application categories from being blocked when their traffic is not compliant with RFC HTTP protocol standards. The Advanced Settings APIs gain matching new fields.

- Exemptions are configured on the Advanced Settings page using the URL Category Exemptions for Non-RFC HTTP and Exempted Cloud Applications for Non-RFC HTTP fields.
- Exemptions can cover URL categories, cloud applications, or cloud application categories, so that their non-RFC-compliant HTTP traffic is not blocked.
- New fields nonRfcHttpBypassUrlCategories and nonRfcHttpBypassWebApp are available for the AdvancedSettings model referenced by the /advancedSettings APIs.
- Listed in the ZIA release notes with a deployment date of December 1, 2026 (release note entry for the zscalertwo.net cloud).

<sub>Check: fact-checked because writer flagged low confidence · Changes: removed the example sentence: The claim that the setting can be applied 'to other tenants through the /advancedSettings API' adds a capability the source does not mention. The source only says new fields were added to the AdvancedSettings model. · Writer was unsure about: The cloud (zscalertwo.net) is taken from the applicable_category parameter in the source URL, not from the source text itself.; The source says the two fields apply 'respectively' to three item types; it does not explicitly state which field covers cloud application categories (presumably Exempted Cloud Applications for Non-RFC HTTP).</sub>

### ⚪ Privileged Remote Access (PRA) Portal Timeout Enhancement
release-notes · Privileged Remote Access · 2026-12-01 · importance 2 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-01&id=1546819)

A ZPA release note deployed December 1, 2026 lets administrators configure the portal idle timeout for user portals and privileged portals. This includes the idle timeout duration and when the timeout warning appears.

- Portal idle timeout can be configured for user portals and privileged portals, including the idle timeout duration and when the timeout warning appears.
- Users can delay timeout up to three times.
- The maximum portal session duration is 7 days, regardless of whether the portal is in use or is idle.
- Reauthentication is required when the portal expires and when the maximum portal session duration is reached.
- Related documentation: Configuring Privileged Portals, Editing Privileged Portals, Configuring User Portals and Editing User Portals.

*How does this apply:* Example: An administrator who manages privileged access for administrators could set a shorter idle timeout and an earlier warning on a privileged portal, so inactive sessions expire and users must reauthenticate.

<sub>Check: Layer 1 code check</sub>

### ⚪ Auto-Deploy ZDX Wizard
release-notes · ZDX · 2026-12-01 · importance 2 · [source](https://help.zscaler.com/zdx/release-upgrade-summary-2026?applicable_category=zdxcloud.net&deployment_date=2026-12-01&id=1547133)

Zscaler release notes dated December 1, 2026 describe the Auto-Deploy ZDX Wizard, which lets first-time Digital Experience (ZDX) admins deploy ZDX through a wizard to start monitoring applications and their Digital Experience.

- Eligibility: the organization must have never deployed ZDX and must have a ZDX Standard subscription.
- Access in the Zscaler Admin Console from Experience Center Landing Page > Learn More.
- Also accessible from Navigation Menu > Digital Experience > Overview or Learn More.
- Purpose: start monitoring Digital Experience for your users and their applications.
- Further details are in the help article "Using the Auto-Deploy ZDX Wizard".

*How does this apply:* Example: An admin at an organization with a ZDX Standard subscription that has never deployed ZDX could open the wizard from the Experience Center Landing Page to begin monitoring users' application experience.

<sub>Check: Layer 1 code check</sub>

### ✅ Fear No Block: The Zero-Downtime Guide to Enforcing Microsegmentation
announcements · Microsegmentation · 2026-12-01 · importance 2 · [source](https://www.zscaler.com/blogs/product-insights/fear-no-block-zero-downtime-guide-enforcing-microsegmentation)

A Zscaler blog by Principal Product Manager Malitha Thirumalai gives a runbook for moving Zscaler Microsegmentation (ZMS) rules from observation to enforcement through a three-stage policy lifecycle, ALLOW → SIM_BLOCK → BLOCK. Simulation Mode (SIM_BLOCK) lets teams test least-privilege rules against live production workloads before any packet is dropped.

- Policy states: ALLOW forwards traffic with sampled flow logs and connection telemetry. SIM_BLOCK forwards (permits) traffic and generates detailed SIMULATED_DENY security logs. BLOCK drops packets in-kernel and generates high-fidelity DENY alerts and SOC violation feeds.
- Suggested 4-week runbook: in week 1, deploy the ZMS agent in passive monitoring mode, group workloads into Resource Groups using metadata tags, and review the App Map. In week 2, draft least-privilege policies and set default catch-all perimeter rules to SIM_BLOCK.
- Run policies in SIM_BLOCK for a minimum of 7 to 14 days and triage logs weekly using the Flow Log Aggregation reports.
- Triage checklist for simulated denials: long-tail scheduled workloads (for example DR drills and month-end runs), legacy protocols (for example clear-text LDAP on port 389 instead of 636, or SMBv1 shares), and rule directionality.
- Promote a policy to BLOCK once simulated denials drop to zero unexplained events, monitor live drop counters during the initial 48 hours, and integrate ZMS drop events into a SIEM/SOAR platform.

*How does this apply:* Example: A team segmenting a billing application tier could keep its catch-all rules in SIM_BLOCK during the burn-in window to surface a scheduled batch database sync in the SIMULATED_DENY logs, then add a scoped service exception before promoting the policy to BLOCK.

<sub>Check: fact-checked because writer flagged low confidence · Writer was unsure about: The blog is a best-practice guide; it does not state that SIM_BLOCK or the lifecycle is a newly released feature, and it gives no availability stage.; The blog byline date (November 30, 2026) differs from the feed's published date (December 1, 2026), so the card states no date.</sub>

### ⚪ Business Continuity Insights Planner
release-notes · ZPA · 2026-11-30 · importance 2 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-30&id=1542165)

ZPA release notes dated November 30, 2026 introduce the Business Continuity Insights Planner, an infrastructure planning sizing tool for Private Cloud Controllers and Private Service Edges. It recommends vCPU, RAM, storage, and instance counts based on user load and throughput, and includes N+1 redundancy guidance.

- Infrastructure planning sizing tool for Private Cloud Controllers and Private Service Edges.
- Provides vCPU, RAM, storage, and instance count recommendations.
- Recommendations are based on user load and throughput.
- Includes N+1 redundancy guidance to support resilient failover deployments.
- Documented in the ZPA release notes deployed November 30, 2026; see "Viewing the Business Continuity Insights Planner" for details.

*How does this apply:* Example: A team planning a Private Service Edge deployment could enter its expected user load and throughput into the planner to estimate vCPU, RAM, storage, and instance counts, including N+1 redundancy for failover.

<sub>Check: Layer 1 code check</sub>

### ✅ CVE-2026-142748: Pre-Authentication Remote Code Execution in IIS and ASP.NET Framework
threatlabz · ThreatLabz · 2026-12-10 · importance 5 · ⭐ highlight · [source](https://www.zscaler.com/blogs/security-research/cve-2026-142748-pre-authentication-remote-code-execution-iis-and-asp-net)

Zscaler ThreatLabz is tracking active exploitation of CVE-2026-142748 (NemesIIS), a pre-authentication remote code execution vulnerability affecting Microsoft .NET Framework ASP.NET applications hosted on Internet Information Services (IIS). Microsoft publicly disclosed the vulnerability and released a patch on December 8, 2026.

- Microsoft rates CVE-2026-142748 Critical, with a CVSS 3.1 score of 9.8. An unauthenticated remote attacker can execute code inside the IIS worker process, w3wp.exe, by sending a crafted HTTP request.
- Exploitation requires a reachable .aspx page compiled as VB.NET. This includes pages that do not declare a language, because VB.NET is the default in that case.
- A public proof-of-concept exploit is reported to exist, and GreyNoise has reported in-the-wild exploitation attempts. Zscaler MDR has detected widespread exploitation activity across multiple customer environments.
- Zscaler's security team has ruled out any impact to Zscaler Cloud Platforms or to distributed software using Zscaler OS (ZSOS) or Red Hat Linux.

*How does this apply:* Example: A customer running internet-facing IIS servers that host ASP.NET Framework applications, such as Exchange Server (OWA) or SharePoint Server, might prioritize the Microsoft update and review IIS logs for the unusual URL path patterns the post describes.

<sub>Check: fact-checked because ThreatLabz research, high importance (likely highlight) · Changes: removed 1 unsupported bullet(s): The source lists rotating the ASP.NET machineKey and web.config credentials under 'Where patching is delayed.' It does not present this as a step to take after patching, and it does not tie it to the statement that patching won't revoke adversary access. The card invents that reason and changes the context of the advice.</sub>

### ✅ New Innovations For Securing AI Agents Everywhere
announcements · AI Security · 2026-12-09 · importance 5 · ⭐ highlight · [source](https://www.zscaler.com/blogs/product-insights/new-innovations-securing-ai-agents-everywhere)

On December 9, 2026, Zscaler announced updates across Zscaler Security for AI, applying policy that follows AI from permissions to prompts. The release makes Endpoint AI Security generally available and adds endpoint context to AI Access Graph, agent investigation tools, audio protection in AI Guard, and Exploit Paths using Anthropic and OpenAI frontier cyber models.

- Endpoint AI Security is now generally available. It delivers AI detection and response (AIDR) across discover, detect, enforce, investigate and respond, through the same Zscaler client, so current customers have no additional client to deploy.
- AI Access Graph, generally available since September 2026, now brings in endpoint AI context, including the agent skills and MCP servers seen on each device, and identifies over-scoped access and sensitive data within an agent's reach.
- Agent Time Machine replays an agent's actions step by step, ordered by risk. Data lineage for agents traces each action from prompt to data and extends to cloud sessions, with runtime policy for Claude Code, Claude Cowork, OpenAI Codex and Devin.
- AI Guard uses NVIDIA Nemotron 3.5 ASR to protect voice agents, customer calls and meeting audio sent to AI, blocking jailbreaking, data poisoning and data loss. AI Guard also adds expanded guardrails and bring your own detector.
- Exploit Paths applies Anthropic and OpenAI frontier cyber models to map exploitable attack paths, including a daily insights dashboard refreshed every 24 hours. Customers can turn the frontier model capability on or off.

*How does this apply:* Example: A security team whose developers run coding agents on their laptops could use Endpoint AI Security to discover those agents and set policy over what they can do, then use Agent Time Machine to replay a suspicious agent session step by step.

<sub>Check: fact-checked because availability, licensing or pricing language, high importance (likely highlight)</sub>

### ✅ Zscaler Innovations for Securing the Agentic Enterprise AI
announcements · AI Security · 2026-12-09 · importance 5 · ⭐ highlight · [source](https://www.zscaler.com/press/zscaler-unveils-new-innovations-secure-agentic-enterprise)

On December 9, 2026, Zscaler announced new AI security innovations to help organizations discover AI agents, understand their activity, control their actions and protect sensitive data, as part of its unified AI Security platform. The release does not give availability dates or release stages for the individual capabilities.

- Agent Time Machine reconstructs and plays back an AI agent's activity to accelerate investigations and better understand downstream impact.
- AI Detection and Response on the Endpoint discovers AI agents, detects threats and stops malicious actions on endpoints, including servers and containers; Unified AI and Data Protection controls agent actions, protects AI interactions and prevents sensitive data loss.
- Zscaler Access Graph enriched with Endpoint AI Context maps relationships among AI identities, data and tools across the enterprise to uncover exposure, access and data usage risk.
- Audio Attack Protection with Zscaler AI Guard integrates NVIDIA Nemotron 3.5 ASR to detect and block threats in audio streams in real time, aimed at preventing jailbreaking, data poisoning and data loss.
- Frontier Cyber Model Integrations with Zscaler AI Security apply Frontier AI Cyber models to risk indicators identified by Zscaler to uncover advanced attack paths and develop targeted remediation strategies; a quoted OpenAI leader states Zscaler leverages GPT cyber models through the OpenAI Daybreak Defense Network.

*How does this apply:* Example: A security team investigating unexpected actions by an AI agent running on a server could use Agent Time Machine to play back that agent's activity and assess what it affected downstream.

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ New Advanced Threat Protection Controls for MCP Servers and Agentic AI Communication
release-notes · ZIA, AI Security · 2026-12-11 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-11&id=1541618)

ZIA Advanced Threat Protection policies now include two new fields in the Unauthorized Communication Protection section, Rogue or Vulnerable MCP Servers and Agentic AI Downloads. Administrators can use them to detect and block outbound requests.

- New fields in the Unauthorized Communication Protection section of Advanced Threat Protection policies: Rogue or Vulnerable MCP Servers and Agentic AI Downloads.
- The fields let you detect and block outbound requests.
- Console path to block MCP servers and the use of Agentic AI tools: Cyberthreat Protection > Policy > Advanced Threat Protection > Unauthorized Communication Protection.
- Listed in the ZIA release notes under AI Security, deployed December 11, 2026.

*How does this apply:* Example: A security team concerned about employees connecting to untrusted MCP servers could enable the Rogue or Vulnerable MCP Servers field in their Advanced Threat Protection policy to block those outbound requests.

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ Support for SSL/TLS Inspection on PQC KEM Algorithms
release-notes · ZIA · 2026-12-11 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-11&id=1539536)

ZIA now supports real-time inline SSL/TLS inspection of Post-Quantum Cryptography (PQC) traffic that uses hybrid PQC Key Encapsulation Mechanism (KEM) algorithms in TLS 1.3. This was published in the ZIA release notes on December 11, 2026.

- Supports full SSL/TLS decryption and deep inspection in TLS 1.3 for these hybrid PQC KEM algorithms: SecP256r1MLKEM768, SecP384r1MLKEM1024 and X25519MLKEM768.
- Insights and logs for traffic that uses hybrid PQC KEM algorithms can be viewed on the Web Insights and Web Insights Logs pages.
- On those pages, results can be filtered to show whether that traffic was SSL/TLS inspected.
- Related documentation includes Understanding the Post-Quantum Cryptography Visibility Report, Viewing the Post-Quantum Cryptography Visibility Report, About Insights and About Insights Logs for Web.

*How does this apply:* Example: A security team could filter the Web Insights Logs page to check whether traffic negotiated with X25519MLKEM768 was SSL/TLS inspected.

<sub>Check: fact-checked because high importance (likely highlight)</sub>

### ✅ China-Nexus Threat Actor Weaponizes Cairn In Large-Scale AI-Assisted Attack
threatlabz · ThreatLabz · 2026-12-09 · importance 4 · ⭐ highlight · [source](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack)

On December 9, 2026, Zscaler ThreatLabz reported a campaign by an unidentified Chinese-speaking threat actor. The actor used Cairn, an open source agentic offensive framework (AOF), with the DeepSeek-Flash-Cyber AI model to target more than 50 organizations, primarily in Taiwan and Southeast Asia, and exploited at least one zero-day vulnerability.

- The campaign was active between September and November 2026, with dual objectives of cyber espionage and financial data theft. Targeted sectors included government, cryptocurrency, aviation, and religion.
- Cairn was configured with Claude Code as the harness and used the DeepSeek-Flash-Cyber model through the official DeepSeek API. The source says this model was not publicly available at the time of writing.
- A zero-day in a Power BI report server let the actor leak the ASP.NET machine key, after which Cairn forged a __VIEWSTATE payload to obtain RCE.
- Tooling included SNOWLIGHT, VSHELL, a custom builder called Shellcode Loader Pro Generator v1.9.1, and a customized Mimikatz designed to evade Windows Defender.
- Zscaler coverage detects related indicators as Shell.Downloader.Snowlight and Shell.Downloader.VShell. ThreatLabz notes overlapping TTPs with UNC5174 but does not attribute the campaign to a known intrusion set.

*How does this apply:* Example: A security team could check its logs for the published IOCs, such as 170.205.31[.]53 and asdqwe.faoiai68[.]xyz, and review its internet-facing web applications for the broken access control and unvalidated file-upload weaknesses described in the blog.

<sub>Check: fact-checked because ThreatLabz research, high importance (likely highlight), Layer 1 check failed · Layer 1 notes: "9.1" not found on the source page</sub>

### ⚪ Support for User Behavior Anomaly Detections in Log Types
release-notes · ZPA · 2026-12-11 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-11&id=1542209)

ZPA now supports forwarding User Behavior Anomaly detections and associated metadata to a SIEM via the Log Streaming Service (LSS). The log stream can be customized to include high-level alerts, detailed metadata, or both.

- User Behavior Anomaly detections and associated metadata can be forwarded to a SIEM via the Log Streaming Service (LSS).
- The log stream can be customized to include high-level alerts, detailed metadata, or both.
- The enhancement is intended to provide context to validate and respond to potential threats identified by user behavior analytics.
- Setup is documented under Configuring Log Receivers.
- Listed in the ZPA release notes with a deployment date of December 11, 2026.

*How does this apply:* Example: A security operations team using ZPA could configure an LSS log receiver to stream User Behavior Anomaly alerts with detailed metadata into its SIEM so analysts can review and respond to suspicious user activity alongside other logs.

<sub>Check: Layer 1 code check</sub>

### ⚪ Added SQL Support for Advanced Search
release-notes · Agentic SOC · 2026-12-09 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/agentic-soc/release-upgrade-summary-2026?applicable_category=Agentic-SOC&deployment_date=2026-12-09&id=1547908)

Agentic SOC now lets you write queries in PostgreSQL syntax using the advanced query builder on the Logs page. Support covers joins, nested queries, CTEs, aggregations, vetted PostgreSQL functions, and a view of the available tables and columns.

- Configured in the advanced query builder on the Logs page, which accepts PostgreSQL syntax.
- Supports joins, nested queries, Common Table Expressions (CTEs), and aggregations for more granular control over queried data.
- Data is read only: queries cannot write or update stored data.
- Vetted PostgreSQL functions can manipulate string and date values, perform statistical calculations, and use aggregate functions.
- Users can view the tables and columns available to query, including column names and their data types.

*How does this apply:* Example: A SOC analyst could use a Common Table Expression and an aggregation in the Logs page query builder to summarize log events by date, checking the displayed column names and data types instead of looking them up elsewhere.

<sub>Check: Layer 1 code check</sub>

### ⚪ Attack Path of Incidents
release-notes · Agentic SOC · 2026-12-08 · importance 3 · [source](https://help.zscaler.com/agentic-soc/release-upgrade-summary-2026?applicable_category=Agentic-SOC&deployment_date=2026-12-08&id=1547372)

Agentic SOC now lets you view the attack path of an incident in a graphical format, with MITRE ATT&CK tactics shown as columns and techniques as color-coded nodes. This release note was published on December 8, 2026.

- The attack path of an incident can be viewed in a graphical format.
- Columns in the graph represent MITRE ATT&CK tactics.
- Color-coded nodes in the graph represent MITRE ATT&CK techniques.
- The view is intended to help SOC analysts investigate the incident and take action to remediate the issue.
- Documentation reference: Viewing Incident Details.

*How does this apply:* Example: A SOC analyst reviewing an incident in Agentic SOC could open the attack path graph to see which MITRE ATT&CK tactics and techniques are involved before deciding on remediation steps.

<sub>Check: Layer 1 code check</sub>

### ⚪ Enforce Policies Based on FQDN and Server IP Address in Application Segments
release-notes · ZPA · 2026-12-07 · importance 3 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-12-07&id=1532455)

ZPA application segments now include an FQDN-to-IP Policy Evaluation option that forces all Microtunnels (M-Tunnels) to be evaluated twice, first for the FQDN and then for the resolved IP address, with the most relevant policy applied. This ZPA release note is dated December 7, 2026.

- The FQDN-to-IP Policy Evaluation option is set when adding or editing an application segment.
- When enabled, all M-Tunnels undergo dual evaluation (FQDN first, then resolved IP address) and the most relevant policy is applied; when disabled, the second evaluation for the resolved IP address is not performed.
- Requires the Segmentation add-on; contact the Zscaler Account team to learn more.
- The option is disabled by default.
- Enabling it can have a slight impact on performance and might result in longer access times for applications.

*How does this apply:* Example: A customer with the Segmentation add-on could enable FQDN-to-IP Policy Evaluation on an application segment so that access to an app reached by FQDN is also checked against policies for the resolved server IP address.

<sub>Check: Layer 1 code check</sub>

### ⚪ Configure Alerts for Suspicious Detections
release-notes · ZIA · 2026-12-11 · importance 2 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-11&id=1548002)

A ZIA release note dated December 11, 2026 announces that customers can enable alerts for traffic the service identifies as suspicious. A suspicious detection alert does not mean the traffic is confirmed malicious.

- Alerts can be enabled for traffic identified as suspicious.
- When a detection occurs, the service generates a detection event and records the configured action.
- A suspicious detection alert does not mean that the traffic is confirmed malicious.
- The release note refers readers to "Configuring the Advanced Threat Protection Policy" for more information.
- Listed in the ZIA release notes with a deployment date of December 11, 2026.

*How does this apply:* Example: A security team could enable suspicious-detection alerts so analysts can review detection events and the recorded action, treating each alert as a lead to investigate rather than a confirmed threat.

<sub>Check: Layer 1 code check</sub>

### ⚪ DLP Support for QR Code Dictionary
release-notes · Data Protection · 2026-12-11 · importance 2 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-11&id=1547812)

ZIA DLP now supports the QR Code predefined dictionary, which detects images of QR codes in supported file types such as JPEG and PNG. The change appears in the ZIA release notes dated December 11, 2026.

- Adds support for a QR Code predefined DLP dictionary in ZIA DLP.
- The dictionary detects images of QR codes in supported file types, such as JPEG and PNG.
- Listed in the ZIA release notes under the DLP section, deployed December 11, 2026.
- Zscaler points to the help article "Understanding Predefined DLP Dictionaries" for more detail.

*How does this apply:* Example: A security team could add the QR Code predefined dictionary to its DLP configuration to detect QR code images in JPEG or PNG files.

<sub>Check: Layer 1 code check</sub>

### ✅ The Frontier AI Readiness Gap: What Enterprises Need to Get Right in 2027
threatlabz · ThreatLabz · 2026-12-11 · importance 2 · [source](https://www.zscaler.com/blogs/product-insights/enterprise-frontier-ai-readiness)

A Zscaler blog published December 11, 2026 says enterprises assessed for the ThreatLabz 2026 Frontier AI Readiness Report averaged a frontier AI readiness score of just 37 out of 100. The post attributes the gap mainly to architecture rather than underinvestment, and it lays out four predictions for 2027 and a 90-day roadmap to close the gap.

- Findings from the ThreatLabz 2026 Frontier AI Readiness Report: every assessed organization lacked identity-based authentication for its AI systems, and 91% had publicly exposed AI endpoints.
- More report findings: 64% of assessed organizations had wildcard-heavy segmentation configurations, and on average enterprises inspected just 36% of their encrypted traffic.
- The score was measured against five weighted pillars: Hide from Attack (25%), Limit Blast Radius (25%), Govern AI Use (20%), Protect the Data (20%), and Deception and Decoys (10%).
- The 90-day roadmap has three phases. Days 1–30: discover shadow AI and secure exposed AI endpoints with identity-based access. Days 31–60: expand encrypted traffic inspection and add inline prompt inspection and DLP. Days 61–90: tighten least-privilege policies and application-level segmentation for non-human identities.
- The report suggests that moving from the average score of 37 to a target score of between 73 and 98 is achievable within 90 days, largely by optimizing existing security capabilities.

*How does this apply:* Example: A security team could work through the post's readiness questions, such as what percentage of its AI endpoints and agents are governed by identity-based access controls, to set priorities for the first 30 days of the roadmap.

<sub>Check: fact-checked because ThreatLabz research</sub>

### ⚪ Support for New SSPM Controls for Docusign
release-notes · SSPM · 2026-12-10 · importance 2 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-10&id=1547148)

Zscaler increased the number of SaaS Security Posture Management (SSPM) controls for Docusign in Advanced SSPM, adding 17 new controls. The update appears in the ZIA release notes with a deployment date of December 10, 2026.

- 17 new SSPM controls are supported for Docusign in Advanced SSPM.
- Existing tenants must reauthenticate the Docusign connector to get the additional posture controls.
- Listed in the ZIA release notes under the DLP product section, with a deployment date of December 10, 2026.

*How does this apply:* Example: A security team that already uses Advanced SSPM with a Docusign connector could reauthenticate the connector so that its posture checks include the 17 new Docusign controls.

<sub>Check: Layer 1 code check</sub>

### ⚪ ZDX Module 4.9.1.24 Enhancements and Fixes
release-notes · ZDX · 2026-12-09 · importance 2 · [source](https://help.zscaler.com/zscaler-client-connector/zdx-module-release-summary-2026?applicable_category=Windows&applicable_version=4.9.1.24&deployment_date=2026-12-09&id=1547896)

ZDX Module 4.9.1.24, released December 9, 2026, adds support for Unified Gateway, enabling Cloud Path visualization and hop-by-hop traceroute metrics. It also upgrades to OpenSSL 3.x to improve security posture and add FIPS-140-3 support.

- Adds support for Unified Gateway, enabling Cloud Path visualization and hop-by-hop traceroute metrics.
- ZDX requires Zscaler Client Connector version 4.4 or higher to ensure compatibility with legacy modules.
- Upgrades to OpenSSL 3.x to improve security posture and add FIPS-140-3 support.
- Published as a ZDX Module release note dated December 9, 2026.

*How does this apply:* Example: An IT team troubleshooting slow application performance could review Cloud Path visualization and hop-by-hop traceroute metrics in ZDX after confirming its endpoints run Zscaler Client Connector version 4.4 or higher.

<sub>Check: Layer 1 code check</sub>

### ⚪ Triage Agent Review Summary for Alerts
release-notes · Agentic SOC · 2026-12-08 · importance 2 · [source](https://help.zscaler.com/agentic-soc/release-upgrade-summary-2026?applicable_category=Agentic-SOC&deployment_date=2026-12-08&id=1547888)

Zscaler's Agentic SOC release notes for December 8, 2026 describe a Triage Agent review summary for alerts. The Triage Agent summarizes how it evaluated the artifacts and activities associated with an alert, to help SOC analysts investigate findings and take action to remediate the issue.

- Feature: Triage Agent review summary for alerts in Agentic SOC (SecOps).
- The Triage Agent summarizes how the agent evaluated artifacts and activities associated with an alert.
- Intended to help SOC analysts investigate findings and take action to remediate the issue.
- Published in the Agentic SOC release notes with a deployment date of December 8, 2026.
- Related documentation: Viewing Alert Details.

*How does this apply:* Example: A SOC analyst opening an alert in Agentic SOC could read the Triage Agent's summary of how it evaluated the alert's artifacts and activities before deciding on remediation steps.

<sub>Check: Layer 1 code check</sub>

### ✅ Introducing the Threat Hunting Program Maturity Model
announcements · Threat Hunting · 2026-12-08 · importance 2 · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/introducing-threat-hunting-program-maturity-model)

Zscaler announced the Threat Hunting Program Maturity Model (THPMM), a practitioner-built diagnostic framework from the Zscaler Threat Hunting team for assessing, building, and scaling threat hunting programs. It was published on December 8, 2026, with companion resources available in a dedicated ThreatLabz GitHub repository.

- THPMM evaluates a threat hunting program across seven interdependent dimensions: Visibility & Data, Tooling & Automation, Detection & Analytics, Operations & Process, People & Capability, Strategy & Governance, and Outcomes & Impact.
- The dimensions are grouped into four core program areas: Enable, Execute, Sustain, and Measure.
- Companion resources in the dedicated ThreatLabz GitHub repository include the Framework, an Assessment Workbook, and a Calculator. The Assessment Workbook includes scoring rules, a 63-question questionnaire, assessment steps, and a gap analysis template. The Calculator produces profiles, flags, interdependency warnings, and summary scores.
- The model scores each dimension independently and validates dependencies between them.
- Level 5 maturity is not treated as a universal requirement; the goal is a maturity level tailored to the organization's risk profile, operating model, and strategic objectives.

*How does this apply:* Example: A security operations team could complete the 63-question Assessment Workbook and run the Calculator to see which dimension is holding back its hunting program before planning its next roadmap.

<sub>Check: fact-checked because availability, licensing or pricing language</sub>

### ✅ Virtual Service Edge Support for KVM
release-notes · ZIA · 2026-12-14 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-12-14&id=1547347)

Zscaler Virtual Service Edge support now extends to KVM-based hypervisors, including Red Hat OpenShift and Proxmox VE. The change appears in the ZIA release notes with a deployment date of December 14, 2026.

- Virtual Service Edges can be deployed on KVM-based hypervisors, including Red Hat OpenShift and Proxmox VE.
- According to the source, deployment on KVM is supported in both cluster and standalone modes.
- The KVM VM image can be downloaded from the Virtual Service Edges page.
- Setup guidance is in the help article "Configuring Virtual Service Edge for Internet & SaaS: KVM".

*How does this apply:* Example: A customer that runs its on-premises virtualization on Proxmox VE could download the KVM VM image from the Virtual Service Edges page and deploy a Virtual Service Edge on that platform instead of on a different hypervisor.

<sub>Check: fact-checked because writer flagged low confidence · Writer was unsure about: The source says Virtual Service Edges can be deployed on KVM "including Red Hat OpenShift and Proxmox VE in both cluster and standalone modes"; it is not entirely clear whether "cluster and standalone modes" refers to the Virtual Service Edge deployment modes or to those platforms.</sub>

<details><summary>Skipped items</summary>

- NSPM-19: Accelerating Cybersecurity in the Era of Super Intelligence · Federal policy commentary · [source](https://www.zscaler.com/blogs/product-insights/nspm-19-accelerating-cybersecurity-era-super-intelligence)
- Accidental Trust: What CISA's Agentic Attack Alert Means for Agency Zero Trust Programs · Federal agency opinion · [source](https://www.zscaler.com/blogs/product-insights/accidental-trust-what-cisa-s-agentic-attack-alert-means-agency-zero-trust)
- Agent Skills Gone Wrong: Spot the Risks Before your Agents Do · Opinion post · [source](https://www.zscaler.com/blogs/product-insights/agent-skills-gone-wrong-spot-risks-your-agents-do)
- NSA, CISA, and ONCD Just Accelerated the PQC Clock. Federal Agencies Should Already Be Moving. · Federal agency opinion · [source](https://www.zscaler.com/blogs/product-insights/nsa-cisa-and-oncd-just-accelerated-pqc-clock-federal-agencies-should-already)
- CISA's Agentic AI Alert: Why Your Branch Networks Need Zero Trust Now · Thought leadership · [source](https://www.zscaler.com/blogs/product-insights/cisa-s-agentic-ai-alert-why-your-branch-networks-need-zero-trust-now)
- Beyond PAC Files: Modernising Proxy Configuration with RFC 10088 · Thought leadership · [source](https://www.zscaler.com/blogs/product-insights/beyond-pac-files-modernising-proxy-configuration-rfc-10088)
- ARTEX: The Latest Proof that AI Attacks Demand Deception · Opinion post · [source](https://www.zscaler.com/blogs/product-insights/artex-latest-proof-ai-attacks-demand-deception)
- When the Protocol Layer Breaks: What the NGINX HTTP/2 Disclosure Means for Enterprise Risk · Opinion post · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/nginx-http2)
- Zscaler Unveils New Innovations to Secure the Agentic Enterprise · duplicate · [source](https://ir.zscaler.com/news-releases/news-release-details/zscaler-unveils-new-innovations-secure-agentic-enterprise)
- Zscaler Extends AI Guard to Audio Workflows Using NVIDIA Nemotron Speech · duplicate · [source](https://ir.zscaler.com/news-releases/news-release-details/zscaler-extends-ai-guard-audio-workflows-using-nvidia-nemotron)

</details>

<details><summary>Source coverage</summary>

- ZIA release notes 2026: 13 new
- Endpoint DLP release notes 2026: 0 new
- ZPA release notes 2026: 9 new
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
- ZDX Module release notes 2026: 1 new
- Zero Trust Cloud release notes 2026: 0 new
- Zero Trust Cloud VDI release notes 2026: 1 new
- Zero Trust Branch release notes 2026: 1 new
- Microsegmentation release notes 2026: 0 new
- DSPM release notes 2026: 0 new
- Risk360 release notes 2026: 0 new
- Agentic SOC release notes 2026: 3 new
- Exposure Management release notes 2026: 0 new
- Unified Vulnerability Management release notes 2026: 0 new
- Identity Protection release notes 2026: 0 new
- ITDR release notes 2026: 0 new
- Deception release notes 2026: 0 new
- AI Asset Management release notes 2026: 0 new
- Secure Access to AI Apps release notes 2026: 0 new
- Secure AI Apps & Infrastructure release notes 2026: 0 new
- Workflow Automation release notes 2026: 1 new
- Authentication Service release notes 2026: 1 new
- Zscaler Cellular release notes 2026: 0 new
- ZSDK release notes 2026: 0 new
- Zscaler blogs: 19 new
- Press releases (zscaler.com/press): 2 new (5 recently edited pages checked)
- Press releases (ir.zscaler.com): 2 new
- GovCloud items ignored: 0
- Trust portal: 9 open posts for your clouds and data centers, 9 kept on the Data Center tab

</details>

<details><summary>Cost by step (estimate)</summary>

- data_center_rules: $0.05
- triage: $0.28
- write_cards: $0.99
- fact_check: $0.53
- API calls: 59

</details>