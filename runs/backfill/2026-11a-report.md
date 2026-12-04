# Backfill · November 01 to November 15, 2026

**Step 2 of 2: cards written.** Review below, then **Merge** to publish. Backfilled cards show their dates and never show as "new". No email is sent.

| Cards | ⭐ Highlights | 📋 Digests | ⚠️ Held | Skipped | Cost (collect + write) |
|---|---|---|---|---|---|
| 24 | 16 | 8 | 5 | 7 | $0.55 |

Highlights are saved for every week, but the site only shows highlights from the latest 4 weeks.

## ⚠️ Held for your decision (not in this update)

- **API Support for Risk360 Reports** (Nov 05) · Layer 1 check: "360" not found on the source page · [source](https://help.zscaler.com/risk360/release-upgrade-summary-2026?applicable_category=zscalerrisk.net&deployment_date=2026-11-05&id=1547216)
- **When Freezers Become Ovens: Why OT Needs Zero Trust Now** (Nov 04) · Layer 1 check: "800" not found on the source page; "82" not found on the source page · [source](https://www.zscaler.com/blogs/product-insights/when-freezers-become-ovens-why-ot-needs-zero-trust-now)
- **Future-Proofing Enterprise Traffic: How to Govern and Inspect Post-Quantum Traffic Without Hardware Refreshes** (Nov 12) · Layer 1 check: "1024" not found on the source page; "25519" not found on the source page; "256" not found on the source page; "384" not found on the source page; "512" not found on the source page; "768" not found on the source page · [source](https://www.zscaler.com/blogs/product-insights/future-proofing-enterprise-traffic-how-govern-and-inspect-post-quantum)
- **ZDX Module 4.9.0.51 Enhancements and Fixes** (Nov 09) · Layer 1 check: "86" not found on the source page · [source](https://help.zscaler.com/zscaler-client-connector/zdx-module-release-summary-2026?applicable_category=Windows&applicable_version=4.9&deployment_date=2026-11-09&id=1545475)
- **SAP November 2026 Patch Day: Four CVSS 10.0 Flaws, and Why Exposure Matters More Than Patch Speed** (Nov 11) · Layer 1 check: "33" not found on the source page · [source](https://www.zscaler.com/blogs/product-insights/sap-november-2026-patch-day-four-cvss-10-0-flaws-and-why-exposure-matters)

Held items are saved with this run's files in `runs/`. Ask Claude to add any you want after you've checked them.

## Cards in this update

### ⚪ Replace VDI with Zero Trust Browser: Even Thick-Client Apps Can Now Be Streamed
announcements · Zero Trust Browser · 2026-11-04 · importance 4 · ⭐ highlight · 🟣 competitive (from the source) · [source](https://www.zscaler.com/blogs/product-insights/replace-vdi-zero-trust-browser-even-thick-client-apps-can-now-be-streamed)

In a Zscaler blog post published November 4, 2026, Zscaler announced that the Zero Trust Browser now supports thick-client application delivery through a capability called Application Isolation. Thick-client applications such as SAP GUI, developer IDEs and database utilities run in Zscaler-managed cloud environments and are rendered inside the Zero Trust Browser.

- Thick-client applications execute inside isolated, ephemeral cloud environments managed by Zscaler. They are launched from the same Zero Trust Browser landing page as web and private applications, with no dedicated VDI client or customer-managed infrastructure required.
- Administrators define which applications are available and assign them to user groups through access policies.
- Every Application Isolation session routes through the Zscaler Zero Trust Exchange: internet and SaaS traffic flows through ZIA for inline inspection, and private application traffic flows through ZPA.
- Clipboard restrictions, file transfer controls, dynamic watermarking and anti-screenshot protection apply at the browser layer from the same console. Existing Zero Trust Browser DLP policies for web applications extend to thick-client sessions without additional configuration.
- Session persistence is enabled by default, so users can reconnect with unsaved work intact. Configurable session persistence policies, including an ephemeral mode that self-destructs on disconnect, are planned for future releases.

*How does this apply:* Example: An organization whose offshore contractors work from personal laptops could deliver a database utility to them through the Zero Trust Browser instead of a VDI desktop, with copy/paste and file downloads governed by policy.

*Competitive:* The source positions Application Isolation as a replacement for VDI, arguing that VDI costs up to $1,800 per user annually, requires dedicated infrastructure such as brokers, gateways, golden images and GPU pools, and is network-centric, with lateral movement paths and gateways that expose a public attack surface.

<sub>Check: Layer 1 code check · Writer was unsure about: The source says the Zero Trust Browser 'now supports' Application Isolation but does not state an availability stage (e.g., GA or limited availability) or licensing requirements; the card should not be read as confirming either.; The source describes the environments as 'ephemeral' while also stating session persistence is enabled by default; both are reported as written without reconciling them.</sub>

### ⚪ Autonomous Application Shield
release-notes · ZPA · 2026-11-02 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-02&id=1546761)

ZPA introduces Autonomous Application Shield, a feature that scans private applications for vulnerabilities that you can apply AppProtection controls to. Scans can be scheduled by frequency and intensity, and results are reviewed in the Zscaler Admin Console.

- Autonomous Application Shield scans private applications for vulnerabilities that you can apply AppProtection controls to.
- Scans can be scheduled based on frequency and intensity.
- Protection analytics and scan specifics are reviewed in the Zscaler Admin Console.
- Listed in the ZPA release notes with a deployment date of November 2, 2026.

*How does this apply:* Example: A security team could schedule recurring scans of its internal web applications published through ZPA, then review the scan specifics in the Zscaler Admin Console to decide which AppProtection controls to apply.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector 5.0.0.344 Enhancements and Fixes
release-notes · Client Connector · 2026-11-06 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zscaler-client-connector/client-connector-app-release-summary-2026?applicable_category=Android&applicable_version=5.0.0.344&deployment_date=2026-11-06&id=1547209)

Zscaler Client Connector 5.0.0.344 for Android, deployed November 6, 2026, adds remote feature configuration through mobile device management (MDM), battery and CPU performance improvements, and Japanese language support. It also excludes compromised TLS intermediate certificates associated with eMudhra when loading root certificates.

- Adds support for remotely configuring Zscaler Client Connector features, including administrator-set overrides, through mobile device management (MDM).
- Improves battery and CPU performance on Android devices by eliminating unnecessary background activity and pausing Digital Experience (ZDX) after 10 minutes of inactivity.
- Adds support for the Japanese language based on localization settings on the device.
- Excludes compromised TLS intermediate certificates associated with digital certificate provider eMudhra when loading root certificates; Zscaler refers readers to a trust post for details.
- Release note for Client Connector (Android) version 5.0.0.344, deployed November 6, 2026.

*How does this apply:* Example: An IT team that manages Android devices through MDM could use this release to push Zscaler Client Connector settings and administrator-set overrides remotely instead of configuring each device by hand.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector for VDI 1.8.0.2 Enhancements and Fixes
release-notes · Data Protection, Zero Trust Cloud · 2026-11-06 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zero-trust-cloud/zscaler-client-connector-vdi-release-summary-2026?applicable_category=Windows&applicable_version=1.8.0.2&deployment_date=2026-11-06&id=1547105)

Zscaler Client Connector for VDI 1.8.0.2, deployed November 6, 2026, enables Zscaler Endpoint Data Loss Prevention (DLP) capabilities in multi-user Zscaler Client Connector for VDI environments by leveraging DLP policies.

- Release: Zscaler Client Connector for VDI 1.8.0.2, deployed November 6, 2026.
- Enables Zscaler Endpoint Data Loss Prevention (DLP) capabilities in multi-user Zscaler Client Connector for VDI environments.
- The capability works by leveraging DLP policies.
- Listed in the DLP section of Zscaler's Zero Trust Cloud VDI release notes.

*How does this apply:* Example: An organization running multi-user VDI environments with Zscaler Client Connector for VDI could apply its existing DLP policies to bring Endpoint DLP capabilities to those shared sessions.

<sub>Check: Layer 1 code check</sub>

### ⚪ API Client Enhancements
release-notes · Authentication Service · 2026-11-06 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/authentication-service/release-upgrade-summary-2026?applicable_category=zslogin.net&deployment_date=2026-11-06&id=1547112)

Authentication Service release notes dated November 6, 2026 describe API client enhancements. API clients now support the OAuth 2.1 Authorization Code flow, and AI agents can be configured to access Zscaler APIs on behalf of authenticated administrators.

- API clients now support the OAuth 2.1 Authorization Code flow and grant type, so applications can access Zscaler APIs on behalf of authenticated admins. This includes Proof Key for Code Exchange (PKCE) and Client Identity Metadata Documents (CIMD) for client registration.
- The Authorization Code support adds refresh tokens with rotation during refresh grant, a configurable authorization grant duration, and OAuth authorization server metadata discovery through the .well-known endpoint.
- Authorization grants are managed centrally, including the ability to view and revoke active grants.
- The existing Client Credentials grant type remains supported, and an API client can be configured to use either the Authorization Code or Client Credentials grant type.
- AI agents can be configured to access Zscaler APIs on behalf of authenticated administrators, with predefined AI client configurations for Claude Code and ChatGPT, user consent-based authorization with role-based access control (RBAC), and audit logging for client management and authorization activities.

*How does this apply:* Example: An admin team might set up the predefined Claude Code client so an AI agent can call Zscaler APIs under an administrator's consent and RBAC permissions, then review that activity in the audit logs.

<sub>Check: Layer 1 code check</sub>

### ⚪ Smaller Hardware Appliances for App Connectors
release-notes · ZPA · 2026-11-05 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-05&id=1546008)

Zscaler's ZPA release notes for November 5, 2026 announce smaller form factor ZPA hardware appliances for App Connectors with 1G throughput. The appliance can be rack mounted or wall mounted; the source marks this "available upon request."

- Smaller form factor ZPA appliances are available for App Connectors.
- The appliances support 1G throughput.
- Mounting options are rack mounted or wall mounted; the source labels this "available upon request."
- Related documentation: Understanding ZPA Appliances, ZPA Appliance Wall and Rack Mount Instruction Manual, and ZPA Appliance Physical Port Mapping.
- Listed in the ZPA release notes with a deployment date of November 5, 2026.

*How does this apply:* Example: A customer that needs an App Connector at a small site without rack space might request the smaller appliance and wall mount it.

<sub>Check: Layer 1 code check · Writer was unsure about: The source does not make clear whether "available upon request" applies only to wall mounting or to the appliance in general, so the card repeats the source's wording without resolving it.</sub>

### ⚪ Support for Nested Criteria, NOT Operators, and Bulk Actions in Global Rules and Policy Groups
release-notes · ZPA · 2026-11-02 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-02&id=1546976)

Private Access (ZPA) added updates to global rules and policy groups to simplify management of application access policies, including nested criteria sets, AND NOT and OR NOT logic operators, and bulk move and delete of rules within policy groups. The update appears in the ZPA release notes deployed November 2, 2026.

- Nested criteria sets can now be built when configuring rules with SAML or SCIM Attributes or Client Connector Posture Profiles.
- AND NOT and OR NOT logic operators can now be applied when configuring rules with SAML or SCIM Attributes or Client Connector Posture Profiles.
- Rules within policy groups now support bulk move and bulk delete.
- These updates apply to global rules and policy groups for application access policies in Private Access (ZPA).
- Related documentation: About Access Policies for Global Rules, About Access Policies for Policy Groups, and Configuring Access Policies for Global Rules and Policy Groups.

*How does this apply:* Example: An admin could write a single access rule that grants an application to users with a given SAML attribute AND NOT a specific Client Connector Posture Profile, then bulk move related rules within a policy group instead of reordering them one at a time.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector 5.0.0.1135 Enhancements and Fixes
release-notes · Client Connector · 2026-11-02 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zscaler-client-connector/client-connector-app-release-summary-2026?applicable_category=Windows&applicable_version=5.0.0.1135&deployment_date=2026-11-02&id=1547009)

Zscaler Client Connector 5.0.0.1135 for Windows, deployed November 2, 2026, now excludes compromised TLS intermediate certificates associated with digital certificate provider eMudhra when loading root certificates, and updates the ZEP (Zscaler Endpoint Protection) anti-tampering module. The release also fixes a number of tunnel, captive portal, login and Private Access issues.

- Client Connector now excludes compromised TLS intermediate certificates associated with digital certificate provider eMudhra when loading root certificates.
- The ZEP (Zscaler Endpoint Protection) module used for anti-tampering protection is updated to version 26.08.1.10.
- Fixes a failure to detect a captive portal that replied with a non-standard HTTP response, which left users blocked from network access, and fixes a TLS handshake error that caused captive portal authentication to fail.
- Fixes an extra one to two minute delay in connecting the Internet & SaaS and Private Access tunnels on networks that block UDP traffic on port 443.
- Fixes a ZSATrayManager crash during Machine Tunnel enrollment when required Windows machine registration data was missing or malformed in the registry.

*How does this apply:* Example: A Windows user who connects through hotel Wi-Fi with a captive portal, and who previously stayed blocked from network access, could be moved to Client Connector 5.0.0.1135, which includes the captive portal detection and authentication fixes.

<sub>Check: Layer 1 code check · Writer was unsure about: Bullet 4 rewords the source's phrase "networks that block traffic UDP for port 443" as "networks that block UDP traffic on port 443".</sub>

### ⚪ Automation Rules
release-notes · Identity Protection · 2026-11-02 · importance 3 · [source](https://help.zscaler.com/identity-protection/release-upgrade-summary-2026?applicable_category=app.avalor.io&deployment_date=2026-11-02&id=1543177)

Identity Protection includes automation rules as part of its Security Orchestration, Automation, and Response (SOAR) capability. The rules automatically trigger the appropriate playbook based on specific conditions, which removes the need to manually respond to and remediate recurring or similar security incidents.

- Automation rules are part of Identity Protection's Security Orchestration, Automation, and Response (SOAR) capability.
- A rule automatically triggers the appropriate playbook when its specific conditions are met.
- Conditions can include event severity, entity types such as users and identity findings, or threat category.
- The stated purpose is to eliminate manual response and remediation of recurring or similar security incidents.
- Listed in the Identity Protection release notes under SecOps, dated November 2, 2026.

*How does this apply:* Example: A security team could set an automation rule so that identity findings matching a chosen severity and threat category automatically trigger a remediation playbook, instead of an analyst handling each recurring incident by hand.

<sub>Check: Layer 1 code check</sub>

### ⚪ Playbooks
release-notes · Identity Protection · 2026-11-02 · importance 3 · [source](https://help.zscaler.com/identity-protection/release-upgrade-summary-2026?applicable_category=app.avalor.io&deployment_date=2026-11-02&id=1541984)

Identity Protection includes playbooks as part of its Security Orchestration, Automation, and Response (SOAR) capability, letting you configure a sequence of automated remediation actions for entities such as users and identity findings. This was announced in the Identity Protection release notes deployed November 2, 2026.

- Playbooks are part of the Identity Protection Security Orchestration, Automation, and Response (SOAR) capability.
- Playbooks let you configure a sequence of automated remediation actions for entities such as users and identity findings.
- Example remediation actions include enabling multi-factor authentication (MFA), clearing user sessions, and suspending users.
- Playbooks can be run manually or through automation rules.
- Deployed November 2, 2026 per the Identity Protection release notes; see the "About Playbooks" help article for details.

*How does this apply:* Example: A security team could set up an automation rule that runs a playbook to clear a user's sessions and enable MFA when an identity finding is raised for that user, instead of performing each step by hand.

<sub>Check: Layer 1 code check</sub>

### ⚪ Enhancements for End User Isolation Experience
release-notes · Cloud Browser Isolation · 2026-11-06 · importance 2 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-06&id=1545421)

Zscaler has enhanced several features of the end user isolation experience, available from the Zero Trust Mode menu during an isolated session depending on isolation profile settings. This ZIA release note is dated November 6, 2026.

- Features in the Zero Trust Mode menu during an isolated session depend on your isolation profile settings.
- Clipboard: use clipboard functions (e.g., copy and paste) and view notifications about clipboard restrictions.
- Translate: translate the entire web page or selected text from the web page into your preferred language.
- Find: search text within the web page.
- Troubleshoot: view network latency and export isolation session logs.

*How does this apply:* Example: An isolated user who hits a clipboard restriction could see the notification in the Zero Trust Mode menu, and an admin troubleshooting a slow session could ask the user to check network latency and export the isolation session logs.

<sub>Check: Layer 1 code check</sub>

### ⚪ Support for Source IP Addresses and CIDR Ranges in API Client Access Policy
release-notes · Authentication Service · 2026-11-06 · importance 2 · [source](https://help.zscaler.com/authentication-service/release-upgrade-summary-2026?applicable_category=zslogin.net&deployment_date=2026-11-06&id=1547220)

The OneAPI API client access policy framework now supports source IP addresses and Classless Inter-Domain Routing (CIDR) ranges as policy criteria. Administrators can restrict specific OneAPI API clients so they only accept API requests from approved source IP addresses or CIDR ranges.

- Applies to the OneAPI API client access policy framework (Authentication Service release, deployed November 6, 2026).
- New policy criteria: source IP addresses and CIDR ranges.
- When configuring an API client access policy rule, administrators can select pre-configured trusted IP locations or trusted IP location groups as criteria.
- OneAPI enforces the policy when an assigned API client invokes a Zscaler API.

*How does this apply:* Example: An administrator could add a trusted IP location group to an API client access policy rule so that a specific OneAPI API client only accepts API requests originating from that group's approved source IP addresses or CIDR ranges.

<sub>Check: Layer 1 code check</sub>

### ⚪ How to Secure GenAI Usage in the Enterprise
announcements · AI Security · 2026-11-05 · importance 2 · [source](https://www.zscaler.com/blogs/product-insights/secure-generative-ai-usage-in-enterprise)

A Zscaler blog post published November 5, 2026 explains how Zscaler applies a zero trust approach to securing employee GenAI usage. It covers inline SSL inspection, context-aware DLP, Cloud Browser Isolation, and microsegmentation, and cites findings from the Zscaler ThreatLabz 2026 AI Security Report.

- The Zscaler ThreatLabz 2026 AI Security Report found enterprise AI and ML transactions rose 91% year over year in 2025, reaching 989.3 billion across the Zscaler Zero Trust Exchange, with 18,033 TB of corporate data sent to AI and ML applications (a 93% increase).
- Inline SSL inspection decrypts GenAI traffic, which then passes through DLP engines in the same pass. Context-aware DLP weighs the user, the destination app and the data type, then allows, redacts or blocks the prompt, including file uploads and copy-paste events.
- Cloud Browser Isolation runs the AI session in a secure cloud container and streams only a live image of the page to the device. It blocks clipboard transfers and enterprise file uploads while still letting employees read and research with the model.
- For custom-built LLMs and multiagent systems built with the Model Context Protocol (MCP), microsegmentation gives each agent, model and data store its own boundary. Strict API controls limit which tools and endpoints an agent can call.
- The post states that Zscaler provides built-in compliance mapping for frameworks such as the EU AI Act and NIST AI RMF.

*How does this apply:* Example: A security team could let developers ask a public LLM to explain a public algorithm while context-aware DLP stops any prompt that contains an internal API key.

<sub>Check: Layer 1 code check</sub>

### ⚪ Configuring Outbound Email DLP Policy Rules to Match Only Specified Engines
release-notes · Data Protection · 2026-11-03 · importance 2 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-03&id=1542660)

Zscaler Internet Access (ZIA) Outbound Email Data Loss Prevention (DLP) policy rules now support a Match Only option. The option controls whether the Zscaler service acts on sensitive content based only on the engines in a single rule or also on multiple overlapping rules. This appeared in the ZIA release notes deployed November 3, 2026.

- The Match Only option is available in the Zscaler Outbound Email Data Loss Prevention (DLP) policy.
- When enabled, the Zscaler service takes action on message content only when it contains sensitive data that exclusively matches the engines selected for the rule.
- When disabled, the Zscaler service acts based on the engines associated with the rule. It can also consider additional content that matches engines in other rules, so more or less restrictive policies can take effect.
- This is listed in the DLP section of the ZIA release notes, deployed November 3, 2026.
- Related documentation: Configuring Outbound Email Policy Rules and DLP Policy Configuration Example: Match Only.

*How does this apply:* Example: An administrator could enable Match Only on an outbound email DLP rule so the rule acts on a message only when its sensitive content exclusively matches that rule's selected engines, not engines from other overlapping rules.

<sub>Check: Layer 1 code check</sub>

### ⚪ Entitlement Orchestration for Private Applications
release-notes · ZPA · 2026-11-12 · importance 4 · ⭐ highlight · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-12&id=1546048)

Zscaler Private Access (ZPA) now supports Entitlement Orchestration, which enables Just-in-Time (JIT) access to private applications. An external, customer-managed orchestration client or workflow can grant and revoke user access by calling Private Access APIs. This was noted in the ZPA release notes dated November 12, 2026.

- An external, customer-managed orchestration client or workflow dynamically grants and revokes user access by calling Private Access APIs.
- Access is provisioned by programmatically updating user memberships in Authentication Service local user groups that are referenced by Private Access access policies.
- Temporary access is provisioned without modifying core Private Access access policies or application segments.
- The workflow covers request, approval and API-based provisioning of access, and access permissions are controlled based on Authentication Service local user group criteria.
- Use cases named in the source are time-bound or event-driven scenarios such as contractor onboarding, break-glass administration and temporary project assignments.

*How does this apply:* Example: A security team could have its own approval workflow call Private Access APIs to add a contractor to an Authentication Service local user group for a project and remove them when it ends, without editing access policies or application segments.

<sub>Check: Layer 1 code check</sub>

### ⚪ How SASE Vendors Design Their Solution - Part 2: The Peering Truth—What Does a Good Strategy Look Like?
announcements · company · 2026-11-13 · importance 3 · ⭐ highlight · 🟣 competitive (from the source) · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-2-peering-truth-what)

A Zscaler blog post by Joe Arra and Julian Weinberger, published November 13, 2026 as Part 2 of the "How SASE Vendors Design Their Solution" series, argues that SASE performance depends on the quality of a provider's peering and interconnections, not its point-of-presence (POP) count. It compares dense, multi-homed hubs in carrier-neutral Internet Exchange Points (IXPs) with dispersed mini-POPs and enforcement hosted inside public clouds.

- The post calls POP count a "vanity metric." It says shallow, virtualized mini-POPs are frequently single-homed to a local ISP with zero direct peering to critical SaaS applications, so traffic is backhauled across congested public transit.
- It says hosting enforcement inside Cloud Service Providers (CSPs) such as AWS, Google Cloud, or Microsoft Azure brings public cloud routing limitations and latency-inducing "hairpins." It adds that egress costs push vendors toward the cheapest egress path rather than the fastest.
- The recommended model is dedicated edge deployments within major carrier-neutral IXPs (such as Equinix, CoreSite, and DE-CIX), operating under dedicated Autonomous System Numbers (ASNs) with a symmetric peering strategy.
- The post lists three advantages of this model. First, direct SaaS cross-connects hand off inspected traffic to Microsoft 365, Google Workspace, or AWS in under two milliseconds. Second, dense BGP multi-homing across multiple Tier 1 backbones and local eyeball ISPs shifts paths without dropping active sessions. Third, routing stays deterministic and symmetric.

*How does this apply:* Example: A network team comparing SASE providers could ask each one how its POPs peer with SaaS providers and carriers, rather than comparing advertised POP counts.

*Competitive:* The post contrasts carrier-neutral IXP hubs with two other approaches: "alternative SASE architectures" built on single-homed mini-POPs, and "first-generation cloud security vendors" that host enforcement inside CSPs. It argues these suffer routing hairpins, asymmetric routing and egress-cost-driven path choices, but it names no specific vendor.

<sub>Check: Layer 1 code check · Writer was unsure about: The source describes the IXP hub model as what "a mature, high-performance SASE architecture" looks like, but it does not explicitly say that Zscaler's own platform uses it. This card therefore does not attribute the model to Zscaler, and readers should not either.</sub>

### ⚪ 50% of the Fortune 500 Replaced Their VPN with Zscaler. What’s Holding Back the Rest?
announcements · ZPA · 2026-11-10 · importance 3 · ⭐ highlight · 🟣 competitive (from the source) · [source](https://www.zscaler.com/blogs/product-insights/50-fortune-500-replaced-their-vpn-zscaler-what-s-holding-back-rest)

A Zscaler blog published November 10, 2026 lays out a three-phase path from VPN to ZPA: replace the VPN gateway with "VPN for Legacy Apps," move applications onto ZPA App Connectors incrementally, then let Autonomous User-to-App Segmentation generate least-privilege policies. The blog states that 50% of the Fortune 500 replaced their VPN with Zscaler.

- Phase 1: a Network Connector, a virtual instance deployed in the data center, replaces the VPN gateway with an outbound-only tunnel to the Zero Trust Exchange; routing policies stay CIDR-based and security policy carries over unchanged.
- VPN for Legacy Apps supports server-initiated traffic and real (non-NATed) IP binding for protocols such as VoIP (SIP/H.323), SCCM pushes and Active FTP; standard ZPA App Connectors support only user-initiated (user → app) connections.
- Phase 2: the Network Connector and App Connector can coexist on the same network segment, pointing at the same Zero Trust Exchange, so applications can be migrated one at a time into per-app ZPA Application Segments.
- Phase 3: Autonomous User-to-App Segmentation splits wildcard segments (such as *.company.com) into per-app least-privilege policies, can integrate data from ServiceNow CMDB, Qualys, or Tenable, and lets each policy be deployed with a single click alongside an attack-surface reduction metric.
- Recently introduced capabilities named for lift-and-shift migration: user group-based access controls, wildcard FQDN support, static user IP assignments, micro-tenancy, and BGP route summarization.

*How does this apply:* Example: an organization that keeps its VPN mainly for VoIP and SCCM traffic could swap the gateway for VPN for Legacy Apps, then move its most sensitive applications onto ZPA App Connectors one at a time.

*Competitive:* The blog contrasts traditional VPN gateways, which sit in the DMZ with public IP addresses, keep inbound ports open, and place users on the internal network, with ZPA's outbound-only connectors; it also claims ZPA stands apart from other Zero Trust solutions by automatically breaking broad wildcard segments into per-app policies.

<sub>Check: Layer 1 code check · Writer was unsure about: The 50% of the Fortune 500 figure is Zscaler's own claim in the blog, and the source gives no supporting detail.; The source does not state availability stage, licensing or cloud availability for VPN for Legacy Apps, Autonomous User-to-App Segmentation or the listed recently introduced capabilities.</sub>

### ⚪ How SASE Vendors Design Their Solution - Part 1: The Pillars of SASE Architecture
announcements · company · 2026-11-09 · importance 3 · ⭐ highlight · 🟣 competitive (from the source) · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-1-pillars-sase)

A Zscaler blog post published November 9, 2026, titled "How SASE Vendors Design Their Solution - Part 1: The Pillars of SASE Architecture," explains SASE architecture choices. It contrasts multi-tenant, Single-Scan Multi-Action (SSMA) designs with service-chained designs built from separate virtual appliances.

- Multi-tenant cloud architecture is described as a single, unified software stack that serves all tenants simultaneously. It does not need dedicated virtual appliances for each customer or each discrete security function.
- With an SSMA engine, the data stream is inspected in memory in a single pass. Secure Web Gateway (SWG), Cloud Access Security Broker (CASB), Data Loss Prevention (DLP) and threat prevention policies are applied at once.
- In service chaining, each security function (firewall, DLP, sandboxing) runs as a separate VM or container, and traffic passes sequentially from one virtual appliance to the next. The post says some vendors use the Internet Content Adaptation Protocol (ICAP) to redirect traffic between services.
- The post's trade-off table compares SSL/TLS handling: "decrypt-once, inspect-many" for SSMA versus "multiple decryption/re-encryption cycles" for service chaining.
- The post is authored by Julian Weinberger and Joe Arra.

*How does this apply:* Example: An architecture team evaluating SASE vendors could use the post's trade-off table to ask each vendor whether traffic is inspected in a single pass or passed through separate virtual appliances for each security function.

*Competitive:* The post argues that a multi-tenant, single-pass SSMA design avoids the added latency, repeated decryption and per-appliance scaling it attributes to the service-chaining approach of many legacy SASE providers, calling the former "purpose-built for the cloud" and the latter "merely cloud-hosted"; it names no specific competitor.

<sub>Check: Layer 1 code check</sub>

### ⚪ The Microsoft 365 Outage Is A Wake-Up Call to Prioritize Business Continuity
announcements · ZDX · 2026-11-14 · importance 3 · ⭐ highlight · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/microsoft-365-outage-wake-call-prioritize-business-continuity)

A Zscaler blog by Misha Kuperman and Joby Menon uses the Microsoft 365 and Exchange Online outage to argue for business continuity planning and an architecturally independent continuity cloud. It describes the Zscaler Business Continuity Cloud, a separate private cloud that endpoints fail over to when the Zero Trust Exchange is unreachable.

- The blog says the Microsoft 365 and Exchange Online outage impacted 430+ million users across 74 countries for 18+ hours, and that Microsoft Defender for Office 365, Intune and Purview were also impacted; a Zscaler Digital Experience (ZDX) screenshot shows downtime of Outlook Online.
- Business Continuity Cloud is a dedicated, time and fault gapped private cloud not connected to Zscaler's standard production cloud, with separate private data planes, private control planes, isolated DNS services and distinct Autonomous System Numbers (ASNs).
- Code releases and security updates on BCC are intentionally offset from the primary cloud, and BCC is a parallel, read-only environment that continuously synchronizes active zero trust policies (delayed continuous policy sync).
- When the Zero Trust Exchange is unreachable or unavailable, Zscaler Connectors automatically connect endpoints to BCC with no manual intervention or re-logins; the blog says the same policies and inspection engines apply and logs keep streaming.
- Deployment options are a Zscaler-managed service across 9+ global data centers, customer-hosted, or hybrid, and customers can test it in peacetime.

*How does this apply:* Example: An IT team reviewing its continuity plan for regulations such as DORA could schedule a peacetime test of Business Continuity Cloud failover so that its first activation is not during a real incident.

<sub>Check: Layer 1 code check · Writer was unsure about: Date: the metadata gives a publish date of November 14, 2026, but the blog byline reads November 13, 2026; the source does not give the outage's calendar date, saying only 'yesterday'.; The outage figures (430+ million users, 74 countries, 18+ hours) and the impact on Defender for Office 365, Intune and Purview are the blog's own claims; the card repeats them as written.</sub>

### ⚪ Partial Configuration Handling Mechanism
release-notes · ZIA · 2026-11-13 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-13&id=1541799)

A ZIA release note deployed November 13, 2026 adds a new Behavior When Partial Configuration Available setting in Advanced Settings. It defines how security policies are enforced in the rare case that a Service Edge for Internet & SaaS (ZIA) is operating with incomplete or cached tenant, user, or location configurations during transient network disruptions.

- Configured in Advanced Settings via the new Behavior When Partial Configuration Available setting; the source says a Service Edge having only partial configurations is extremely unlikely under normal operating conditions.
- Fail Open (default): policy evaluation is skipped and traffic is allowed through when complete configurations are not available.
- Fail Close: blocks traffic unless a complete configuration is available to apply; sessions may occasionally be blocked.
- Best Effort Policies: applies the most specific policy rules available by falling back to a predefined user (Miscellaneous Unauthenticated Transactions), a location (a new Org Default location is added), or both.
- The selected mode applies to both secure web gateway and firewall traffic and is recorded in Firewall and Web logs; in Best Effort Policies mode, a new Web log Configuration field shows Partial or Full and is also available as a filter.

*How does this apply:* Example: A security team that prefers strict enforcement over connectivity could change the setting from the default Fail Open to Fail Close, or choose Best Effort Policies and use the Web log Configuration field filter to review any transactions marked Partial.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zscaler Client Connector 5.0 Enhancements and Fixes
release-notes · Client Connector · 2026-11-10 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zscaler-client-connector/client-connector-app-release-summary-2026?applicable_category=iOS&applicable_version=5.0&deployment_date=2026-11-10&id=1546965)

Zscaler Client Connector 5.0 for iOS, released November 10, 2026, introduces a modernized UI with natural-language status guidance, French and German language support, new trusted-network, DNS, IPv6 and Private Access capabilities, and fixes for Private Access authentication and unexpected logouts.

- Supports Wi-Fi Name (SSID) as a condition for trusted network criteria.
- Automatic search domain appending for Private Access (ZPA) is disabled, with the MatchDomainsNoSearch parameter enabled by default to reduce DNS traffic; set MatchDomainsNoSearch to 0 to restore automatic search.
- Adds native end-to-end IPv6 from IPv6-only iOS devices to Internet & SaaS and Private Access when Enable IPv6 resolution for Zscaler Domains is selected in Platform Settings.
- Adds support to block LAN access via Zscaler Tunnel (Z-Tunnel) using a mobile device management (MDM)-delivered custom VPN profile.
- Supports configuring Zscaler Client Connector to use the system DNS to resolve DNS queries by enabling the Prioritize System DNS option in App Profiles.

*How does this apply:* Example: An organization whose iOS users reach Private Access apps by short hostnames might review the new MatchDomainsNoSearch default after upgrading and set it to 0 if they need automatic search domain appending restored.

<sub>Check: Layer 1 code check</sub>

### ⚪ Business Continuity Cloud and Disaster Recovery Gateway Support
release-notes · Zero Trust Cloud · 2026-11-09 · importance 3 · ⭐ highlight · [source](https://help.zscaler.com/zero-trust-cloud/release-upgrade-summary-2026?applicable_category=connector.zscalertwo.net&deployment_date=2026-11-09&id=1546688)

Zscaler Cloud Connector now supports Business Continuity Cloud and Disaster Recovery (DR) for Zscaler Internet & SaaS (ZIA) workloads, according to Zero Trust Cloud release notes deployed November 9, 2026. Disaster Recovery provides resilience against both control plane and data plane failures.

- Zscaler Cloud Connector supports Business Continuity Cloud and Disaster Recovery (DR) for Zscaler Internet & SaaS (ZIA) workloads.
- Control Plane Resilience: ensures continuity during control plane disruptions.
- Data Plane Resilience: uses redundant service locations to reroute traffic if an Internet & SaaS failure occurs in an existing Zscaler cloud.
- The capability is enabled within Internet & SaaS gateway settings; related documentation includes About Global Profiles, About Disaster Recovery Gateways, and Understanding Disaster Recovery.
- Listed in the Zero Trust Cloud release notes (Cloud & Workloads section), deployed November 9, 2026.

*How does this apply:* Example: A team running ZIA workloads through Zscaler Cloud Connector could enable Disaster Recovery in its Internet & SaaS gateway settings so that traffic can be rerouted through redundant service locations if an Internet & SaaS failure occurs.

<sub>Check: Layer 1 code check</sub>

### ⚪ Zero Trust Branch 8.1.2-P2a
release-notes · Zero Trust Branch · 2026-11-13 · importance 2 · [source](https://help.zscaler.com/zero-trust-branch/release-upgrade-summary-2026?applicable_category=goairgap.com&deployment_date=2026-11-13&id=1547265)

Zero Trust Branch 8.1.2-P2a (November 13, 2026) adds optimized load balancing between the Private Access (ZPA) cloud and App Connectors, new ZCLI commands for WANMon fast convergence, traffic log export from management VRF, and a renamed log throttling setting. It also resolves a set of SD-WAN, platform, and usability/RASS issues.

- Zero Trust Branch appliances now send more entropy information so the Private Access (ZPA) cloud can distribute traffic over multiple App Connectors; previously, private application traffic from multiple appliances converged on a single App Connector.
- New ZCLI commands: config wanmon fast-convergence enable, config wanmon fast-convergence disable, and show wanmon status; add the optional --restart flag to apply the change immediately.
- Appliance traffic logs can now be exported from management Virtual Routing and Forwarding (VRF); previously they were exported only from WAN interfaces.
- The "Disable Log Throttling" setting in the Add Policy drawer on the Security Policy page is renamed "Log Throttling"; choose Enabled to turn on log throttling.
- Resolved issues include RMA replacements now retaining NAT configuration, PBR and security rules, and DTLS resource mapping, plus a fix for WANMon scores not triggering main route table route changes in version 8.1.2-P1.

*How does this apply:* Example: A customer whose private application traffic from several Zero Trust Branch appliances was converging on a single App Connector might review this release for the optimized load balancing across multiple App Connectors.

<sub>Check: Layer 1 code check</sub>

### ⚪ Wildcard Support for Network Segments
release-notes · ZPA · 2026-11-09 · importance 2 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-09&id=1541533)

ZPA now lets administrators define Network segments in VPN (for Legacy Apps) using wildcard entries such as *.domain.com. Zscaler says this streamlines configuration for environments with FQDNs.

- Network segments in VPN (for Legacy Apps) can be defined with wildcard entries (e.g., *.domain.com).
- Supported only on Zscaler Client Connector version 5.0 and later for Windows.
- Released in ZPA release notes deployed November 9, 2026.
- Configuration details are in the Configuring Network Segments help article.

*How does this apply:* Example: An admin supporting legacy apps over VPN on Windows endpoints running Zscaler Client Connector 5.0 or later could enter a single wildcard such as *.domain.com instead of listing each FQDN individually.

<sub>Check: Layer 1 code check</sub>

<details><summary>Skipped items</summary>

- Enhancements for End User Isolation Experience · duplicate · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-06&id=1546676)
- Deception Is a Zero Trust Sensor, Not a Science Project · DoW/federal-focused · [source](https://www.zscaler.com/blogs/product-insights/deception-zero-trust-sensor-not-science-project)
- Strengthening Operational Resilience and Security for APRA CPS 230 and CPS 234 · Australian finance compliance · [source](https://www.zscaler.com/blogs/product-insights/apra-cps-230-cps-234-operational-resilience-security)
- When AI and Multicloud Broke the Financial Services Compliance Playbook · Financial services thought leadership · [source](https://www.zscaler.com/blogs/product-insights/when-ai-and-multicloud-broke-financial-services-compliance-playbook)
- Defending Federal Internal Applications in the Age of Frontier AI: Lessons from PHP2Shell · Federal-focused · [source](https://www.zscaler.com/blogs/product-insights/defending-federal-internal-applications-age-frontier-ai-lessons-php2shell)
- High-Fidelity Threat Hunting Starts with Your Data Pipeline · Thought leadership · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/high-fidelity-threat-hunting-starts-your-data-pipeline)
- How to Build an AI Governance Framework for Manufacturing · Manufacturing thought leadership · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-build-ai-governance-framework-manufacturing)

</details>

<details><summary>Source coverage</summary>

- ZIA release notes 2026: 6 in the window
- Endpoint DLP release notes 2026: 0 in the window
- ZPA release notes 2026: 7 in the window
- ZPA App Connector release notes 2026: 0 in the window
- ZPA Private Service Edge release notes 2026: 0 in the window
- ZPA Network Connector release notes 2026: 0 in the window
- ZPA Private Cloud Controller release notes 2026: 0 in the window
- ZDX release notes 2026: 0 in the window
- Client Connector release notes 2026: 0 in the window
- Client Connector (Windows) release notes 2026: 4 in the window
- Client Connector (macOS) release notes 2026: 0 in the window
- Client Connector (iOS) release notes 2026: 3 in the window
- Client Connector (Android) release notes 2026: 1 in the window
- Client Connector (ChromeOS) release notes 2026: 1 in the window
- Client Connector (Linux) release notes 2026: 3 in the window
- ZDX Module release notes 2026: 1 in the window
- Zero Trust Cloud release notes 2026: 2 in the window
- Zero Trust Cloud VDI release notes 2026: 1 in the window
- Zero Trust Branch release notes 2026: 2 in the window
- Microsegmentation release notes 2026: 0 in the window
- DSPM release notes 2026: 0 in the window
- Risk360 release notes 2026: 1 in the window
- Agentic SOC release notes 2026: 0 in the window
- Exposure Management release notes 2026: 0 in the window
- Unified Vulnerability Management release notes 2026: 0 in the window
- Identity Protection release notes 2026: 2 in the window
- ITDR release notes 2026: 0 in the window
- Deception release notes 2026: 0 in the window
- AI Asset Management release notes 2026: 0 in the window
- Secure Access to AI Apps release notes 2026: 0 in the window
- Secure AI Apps & Infrastructure release notes 2026: 0 in the window
- Workflow Automation release notes 2026: 0 in the window
- Authentication Service release notes 2026: 4 in the window
- Zscaler Cellular release notes 2026: 0 in the window
- ZSDK release notes 2026: 0 in the window
- Zscaler blog · product-insights: 10 in the window (feed reaches back to September 30, 2026)
- Zscaler blog · company-news: 0 in the window (feed reaches back to April 29, 2025)
- Zscaler blog · cybersecurity-best-practices: 5 in the window (feed reaches back to September 24, 2025)
- Press releases (zscaler.com/press): 0 in the window (10 pages checked; 0 could not be read)
- GovCloud items ignored: 0

</details>

<details><summary>Cost by step (estimate)</summary>

- write_cards: $0.44
- API calls: 29

</details>