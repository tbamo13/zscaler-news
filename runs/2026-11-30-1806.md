# Zscaler News refresh · Nov 30, 2026

Window: **Nov 16 to Nov 30, 2026** · Model: Claude Opus 5.5 (effort: high) · Run `2026-11-30-1806`

**Headline:** CrowdStrike to acquire Zscaler; Anthropic/Mistral AI pacts; Java4Shell response

| Cards | ✅ Verified | ⚪ Auto-checked | 📋 Digests | ⚠️ Held | Skipped | Est. cost |
|---|---|---|---|---|---|---|
| 23 | 18 | 5 | 7 | 0 | 8 | $4.13 |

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

## Cards in this update

### ✅ Zscaler Data Security Add-in for Outlook
release-notes · Data Protection · 2026-11-20 · 🟣 competitive (Zscaler side only) · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-20&id=1546835)

Zscaler's ZIA release notes (deployed 2026-11-20) introduce the Zscaler Data Security Add-in for Outlook (aka Zscaler Outlook Add-in). It is a SaaS-based add-in that identifies sensitive content and enforces Outbound Email Data Loss Prevention (DLP) policies in real time, before messages leave a user's inbox.

- To enable the add-in for your organization, contact Zscaler Support; you then receive an XML manifest file for configuring the Exchange server and an installation file for Zscaler Client Connector with the specific Zscaler Endpoint DLP version required.
- Supports the Outlook Windows application as well as Exchange Online.
- Admins create a separate Exchange email tenant in the Zscaler Admin Console, then configure Outbound Email DLP policy rules that apply to that tenant.
- Email DLP Insights Logs adds the filters Outlook Addin Logs and Justification Reason, plus a Justification Reason column.
- After deployment, users receive real-time feedback about policy violations within the Outlook app or when using Exchange Online.

*How does this apply:* Example: A compliance team could configure Outbound Email DLP policy rules for its Exchange tenant so that an employee drafting an email with sensitive content in Outlook gets real-time policy feedback before the message is sent, and then review those events in Email DLP Insights Logs.

*Competitive:* Zscaler now extends its DLP to outbound email with a SaaS-based Outlook add-in that enforces Outbound Email DLP policies inline and in real time before messages leave the inbox, configured in the Zscaler Admin Console and visible in Email DLP Insights Logs.

<sub>Check: fact-checked because competitive card, weekly highlight</sub>

### ✅ Closing the Process-to-Packet Chasm: Why We Built Zscaler Endpoint Context (And Why Your EDR Loves It)
announcements · Client Connector, ZIA · 2026-11-20 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/blogs/product-insights/closing-process-packet-chasm-why-we-built-zscaler-endpoint-context-and-why)

A Zscaler blog post describes Zscaler Endpoint Context, which uses Zscaler Client Connector (ZCC) to collect process and application telemetry on the device and attach it to the network transaction in real time. That context can drive ZIA policy and SOC investigations, and the post positions the feature as complementary to existing EDR rather than a replacement.

- Captures process lineage (PID, process owner, parent/child process relationships, parent execution paths, command-line arguments) and an application inventory (install paths, cryptographic hashes (MD5/SHA), code-signing status, browser extensions and plugins), and identifies endpoint applications or processes carrying known CVEs.
- Application or process identity, threat score, code-signing status and CVE properties can be used as criteria in ZIA SSL/TLS Inspection, DNS and Advanced Firewall policies, including blocking or controlling all traffic from an app with a single policy.
- Requires Zscaler Client Connector v4.8+ with Z-Tunnel 2.0; the blog states there is no new kernel sensor to deploy.
- Process-plus-network metadata streams into Zscaler Insight Logs and Nanolog Streaming Service (NSS), with threat intelligence correlated with Red Canary and NDR platforms (such as Vectra, ExtraHop and Corelight).
- The Endpoint Sandbox integration intercepts unknown .exe files (e.g., from USB drives, Bluetooth or AirDrop) prior to execution and submits them to the Zscaler Cloud Sandbox.

*How does this apply:* Example: A security team that currently bypasses SSL inspection by destination domain for certificate-pinned developer tools could instead write a rule that bypasses inspection only for signed developer tools with zero critical CVEs, while blocking outbound access from unsanctioned desktop AI agents.

*Competitive:* With Zscaler Endpoint Context, customers already running Zscaler Client Connector v4.8+ with Z-Tunnel 2.0 can make their ZIA SSL/TLS Inspection, DNS and Advanced Firewall policies process-aware without deploying a new kernel sensor.

<sub>Check: fact-checked because competitive card, weekly highlight, writer flagged low confidence</sub>

### ✅ Zscaler Partners with Frontier Model Providers to Help Enterprises Safely Embrace AI and Stop AI-Driven Attacks
corporate · AI Security · 2026-11-20 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/press/zscaler-partners-frontier-model-providers-help-enterprises-safely-embrace-ai-and-stop-ai)

Zscaler announced collaborations with frontier AI model providers, including Anthropic and Mistral, to help enterprises adopt AI securely and defend against AI-driven attacks. The work includes an Anthropic model powering a new Exploit Paths capability in Endpoint AI Security and a Mistral integration with Zscaler's Security for AI solution in Europe.

- Anthropic: Zscaler integrated Anthropic's Claude Mythos 5.1 into Zscaler's Endpoint AI Security to power Exploit Paths, which correlates security evidence across complex attack sequences, helps identify potential threats, and shows defenders where to break the attack chain.
- Exploit Paths availability: a limited preview is planned.
- Anthropic: Zscaler is working through Anthropic's Cyber Verification Program to advance its own vulnerability discovery and security research.
- Mistral: Zscaler's Security for AI solution, delivered through its sovereign Zero Trust Exchange in Europe, integrates with Mistral to help European enterprises meet their security, data protection, and sovereignty requirements.
- Zscaler will unveil new Security for AI innovations at a launch event on December 9, 2026 at 1:00PM ET.

*How does this apply:* Example: A European enterprise evaluating Mistral models under strict data sovereignty requirements might ask its Zscaler team how Security for AI, delivered through the sovereign Zero Trust Exchange in Europe, integrates with Mistral.

*Competitive:* In a Palo Alto Networks conversation, Zscaler can point to its direct collaborations with frontier AI providers Anthropic and Mistral, including Claude Mythos 5.1 powering the planned Exploit Paths capability in Endpoint AI Security and a Mistral integration through its sovereign Zero Trust Exchange in Europe.

<sub>Check: fact-checked because competitive card, corporate news, availability, licensing or pricing language, weekly highlight</sub>

### ✅ CrowdStrike to Acquire Zscaler, Bringing Network Security and Zero Trust to the Falcon Platform
corporate · company · 2026-11-23 · [source](https://www.zscaler.com/press/crowdstrike-acquire-zscaler-bringing-network-security-and-zero-trust-falcon-platform)

CrowdStrike and Zscaler announced a definitive agreement under which CrowdStrike will acquire Zscaler in an all-stock transaction that values Zscaler at approximately $43.9 billion. After closing, CrowdStrike plans to offer Zscaler's Zero Trust SASE, security for AI, and data protection as part of the Falcon platform.

- Timing: expected to close in the second half of CrowdStrike's fiscal year 2028, subject to Zscaler shareholder approval, required regulatory approvals, and other customary closing conditions; until closing, both companies will continue to operate independently.
- After closing, customers of either company will be able to add the other's products on a single Falcon Flex contract, and the release states that Falcon Next-Gen SIEM will unify device and network telemetry into one security data set.
- Following the close, Jay Chaudhry will continue to lead the Zscaler business and will join the CrowdStrike Board of Directors.
- The deal builds on an existing CrowdStrike-Zscaler technology alliance spanning more than 2,000 shared customers and 16 integrations.

*How does this apply:* Example: A customer that already uses both Zscaler and the CrowdStrike Falcon platform may ask their account team what the planned single Falcon Flex contract and unified data layer could mean for them once the transaction closes.

<sub>Check: fact-checked because corporate news, availability, licensing or pricing language, weekly highlight, Layer 1 check failed · Layer 1 notes: "135" not found on the source page · Changes: removed 1 unsupported bullet(s): Misattributes the price basis. The source ties 'based on CrowdStrike's closing share price as of November 20, 2026' to the ~$43.9B valuation and the ~$260.41 implied per-share value, not to the fixed 1.135 exchange ratio. The 1.135 ratio and unanimous board approval are themselves supported.</sub>

### ✅ CVE-2026-114938: OpenJDK Base64 Decoder Vulnerable To Pre-Authentication RCE (Java4Shell)
threatlabz · ThreatLabz · 2026-11-19 · [source](https://www.zscaler.com/blogs/security-research/cve-2026-114938-openjdk-base64-decoder-vulnerable-pre-authentication-rce)

A Zscaler security research blog covers CVE-2026-114938 (Java4Shell, CVSS v4.0: 9.2 Critical), a heap memory-corruption vulnerability in OpenJDK's hardware-accelerated (intrinsic) Base64 decoder on certain CPUs, publicly disclosed by Calif.io on November 17, 2026. Calif.io demonstrated pre-authentication RCE in default configurations of Keycloak, Atlassian Jira, Atlassian Confluence, JFrog Artifactory, Jenkins and PingFederate, and the blog urges immediate patching.

- Affected: OpenJDK 17.0.6 and newer, specific Oracle Java SE / Oracle GraalVM builds (8u511b33-perf, 17.0.21.0.3, 21.0.13.0.3, 25.0.5.0.3, 27.0.1.0.3), and downstream OpenJDK distributions. Only x86-64 CPUs supporting AVX-512 VBMI (avx512f, avx512bw, avx512vbmi, bmi2) are affected; ARM64 is not.
- Fix: upgrade to patched builds released on or after November 17, 2026 (such as Oracle Java SE 17.0.21.1, 8u513, 21.0.13.1, 25.0.5.1 and 27.0.1.1), then restart all running JVM processes and containers.
- Workaround if patching is delayed: start the JVM with -XX:-UseBASE64Intrinsics (recommended). -XX:UseAVX=2 is for x86-64 hosts only; OpenJDK on ARM64 does not recognize it and will fail to start.
- Zscaler Deception customers can deploy Private Threat Intelligence decoys for Apache Solr, Jenkins, Atlassian Confluence, Atlassian Jira and Elasticsearch to detect Java4Shell exploitation attempts. An orchestration rule can add IPs that interact with these decoys to a firewall block list.
- Recommended Zscaler mitigations: place internet-facing Java apps behind ZPA; route Java client egress through ZIA with full SSL/TLS inspection to address the client-side TLS exploit vector; use Exposure Management, Microsegmentation and DLP.

*How does this apply:* Example: A customer running Jenkins and Jira on Intel Xeon Sapphire Rapids hosts could check /proc/cpuinfo for the four CPU flags, add -XX:-UseBASE64Intrinsics until patched builds are deployed, and move those apps behind ZPA to remove public exposure.

<sub>Check: fact-checked because ThreatLabz research, weekly highlight, Layer 1 check failed, writer flagged low confidence · Layer 1 notes: "13" not found on the source page</sub>

### ✅ ZIA Backup & Restore — Upcoming Change to Restore Window
advisories · ZIA · 2026-11-18 · [source](https://trust.zscaler.com/zscaler.net/posts/32776)

Zscaler is introducing a 31-day rolling restore window for ZIA Backup & Restore, effective Jan 4th, 2027: restore points older than 31 days, including Golden Restore Points, will no longer be available for restore. The total restore point limit stays unchanged at 12.

- Restore will only be possible from restore points created within the last 31 days. This applies to manual, weekly scheduled, monthly scheduled and golden restore points, with no exception by type.
- The limit is unchanged: a maximum of 12 restore points per organization, manual and scheduled combined. Only one restore point can be marked as golden.
- Any restore point older than 31 days as of the effective date will no longer be available for restore. To keep a current rollback point or Golden Restore Point, create a new restore point (and mark it as Golden if needed) before go-live.
- Restore points are managed in the Experience Center via Internet & SaaS → Administration → Backup & Restore. Zscaler suggests creating the restore points you need to keep at least 2 weeks before the effective date.
- The change does not affect day-to-day ZIA policy configuration, traffic inspection or security enforcement. Only the Backup & Restore retention window is changing.

*How does this apply:* Example: an administrator whose Golden Restore Point is several months old creates a new restore point and marks it as Golden before Jan 4th, 2027, so a known-good rollback point stays restorable.

<sub>Check: fact-checked because weekly highlight</sub>

### ✅ How SASE Vendors Design their Solution - Part 6: Series Conclusion
announcements · company · 2026-11-25 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-6-series-conclusion)

Zscaler published the conclusion of its six-part blog series "How SASE Vendors Design their Solution" (November 25, 2026, by Joe Arra and Julian Weinberger). It summarizes five architectural principles the authors say separate a true, high-performance SASE platform from stitched-together solutions, and offers three questions to ask SASE vendors during an evaluation.

- Five key architectural takeaways: Single-Scan Multi-Action (SSMA), Private Peering Backbone, Hybrid SASE Topology, Real-World Performance Metrics, and Data Plane/Control Plane Separation.
- Question 1: ask the vendor to diagram the data path for a single user request requiring threat prevention, DLP, and full SSL/TLS decryption, including how many processes or virtual machines it traverses and how many times the packet is decrypted.
- Question 2: ask whether the vendor operates its own Autonomous System Numbers (ASNs) and manages its own BGP peering, or hosts enforcement points inside a third-party public cloud.
- Question 3: ask what happens to traffic if the vendor's central management console and logging services have a complete, multi-hour outage, and whether data plane nodes can operate autonomously, and for how long.
- The blog says performance should be tested with full SSL/TLS decryption, DLP, and threat inspection enabled, not with ICMP pings, noting that over 90% of modern web traffic is encrypted.

*How does this apply:* Example: A security team comparing SASE vendors could put the three questions from this post into its RFP to compare data paths, peering, and outage behavior side by side.

*Competitive:* In a Palo Alto Networks evaluation, this series gives the customer an architecture-focused checklist (data path diagrams, ASN/BGP peering ownership, and data plane autonomy during a control plane outage) that moves the discussion beyond a feature-by-feature comparison.

<sub>Check: fact-checked because competitive card, writer flagged low confidence</sub>

### ✅ How SASE Vendors Design their Solution - Part 5: Outage Survival—Does SASE Work When the Platform Dies?
announcements · company · 2026-11-23 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-5-outage-survival)

Part 5 of a Zscaler blog series by Joe Arra and Julian Weinberger, published November 23, 2026, argues that a SASE platform's ability to survive outages depends on strictly separating the data plane from the control plane. It contrasts this with architectures that have interdependencies between the two.

- The post defines the Data Plane as the global network of enforcement nodes (POPs) that inspect live traffic, and the Control Plane as management functions: admin console, policy configuration, logging and reporting.
- In the resilient design it describes, each enforcement node keeps a local cache copy of security policies, so during a complete control plane outage user traffic keeps flowing and the last known security policy is still enforced.
- It warns that in designs where nodes query the control plane in real time, a management or logging failure can block new connections or cause fail-open, letting traffic bypass security inspection.
- On the endpoint, it says agents should fail over automatically to backup enforcement nodes, have local bypass as a last resort, and be configured as either Fail-Open (prioritizes availability) or Fail-Closed (blocks all traffic, prioritizes security).
- Its FAQ says that during a control plane outage, a Private Service Edge keeps securing traffic using the last known good policy configuration and queues logs locally until the cloud management plane is restored.

*How does this apply:* Example: A customer evaluating SASE vendors could use this post to ask each vendor what happens to traffic enforcement and logging if the management console goes down, and to decide whether endpoint agents should be set to Fail-Open or Fail-Closed.

*Competitive:* In a Palo Alto Networks conversation, this Zscaler blog gives an outage-resilience checklist to steer the evaluation toward architecture: data plane and control plane separation, locally cached policy enforcement, automated agent failover, and Private Service Edge offline survivability.

<sub>Check: fact-checked because competitive card, writer flagged low confidence</sub>

### ✅ How SASE Vendors Design their Solution - Part 4: The Performance Illusion—Why Your ICMP Ping is Lying to You
announcements · company · 2026-11-19 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-4-performance)

A Zscaler blog post by Joe Arra and Julian Weinberger (Part 4 of the "How SASE Vendors Design their Solution" series, November 19, 2026) argues that ICMP ping and MTR latency figures misrepresent SASE performance. It says real performance should be measured on Layer 7 application traffic with full SSL/TLS decryption enabled.

- ICMP pings and MTR traceroutes test only Layer 3 reachability to a POP's "front door," where a router or load balancer network interface card typically answers. They bypass the Layer 7 proxy processing engine where security inspection happens.
- The blog says the true measure is the complete transaction time of real-world Layer 7 application traffic with all security features enabled, including full SSL/TLS decryption. It states that over 90% of internet traffic is encrypted.
- It describes a Single-Scan Multi-Action (SSMA) engine that decrypts traffic once, performs all inspections in memory, and re-encrypts it, minimizing the performance impact.
- It warns against "decryption-off" test results and against vendor advice to bypass decryption for trusted applications like Microsoft 365.
- It recommends Digital Experience Monitoring (DEM) to capture end-to-end path telemetry and complete Layer 7 transaction time from the user's endpoint to the target application.

*How does this apply:* Example: During a SASE proof of concept, a customer could compare vendors on complete Layer 7 transaction times measured with SSL/TLS decryption enabled, rather than on sub-10-millisecond ping reports to a POP.

*Competitive:* In a Palo Alto Networks evaluation, Zscaler can encourage the customer to benchmark with full SSL/TLS decryption enabled and to measure complete Layer 7 transaction time, which this blog positions as the true test of a SASE engine's efficiency.

<sub>Check: fact-checked because competitive card, writer flagged low confidence</sub>

### ✅ The VPN Gatekeeper's Dilemma: Why VPNs are Always in the Crosshairs
announcements · ZPA · 2026-11-18 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/vpn-gatekeepers-dilemma)

A Zscaler blog post by Jeff Spencer (Senior Product Marketing Manager - ZPA) argues that VPN and firewall gateways have a structural problem because they place trust decisions on internet-facing infrastructure, citing CISA Known Exploited Vulnerabilities (KEV) data. It positions zero trust network access (ZTNA), specifically Zscaler Private Access (ZPA), as the architectural alternative.

- Since January 2024, CISA has added more than 50 vulnerabilities across VPN and firewall products from major vendors to its KEV catalog; 22 are flagged by CISA as known to have been used in ransomware campaigns.
- The blog groups exploited VPN flaws into five failure modes: pre-authentication code execution, skipped authentication, credential exposure, patch-resistant compromises and network-level access.
- Cited patch-gap data: the 2026 DBIR found only 26% of KEV-listed vulnerabilities were fully resolved, with a median remediation time of 43 days (up from 32). In the Zscaler ThreatLabz 2026 VPN Risk Report, 54% of organizations said they needed a week or more to patch a critical VPN vulnerability.
- ZPA is described across four pillars: Hide (App Connectors make inside-out connections with no public IPs or exposed DMZ gateways), Segment (per-user, per-application access with continuous identity and device posture checks), Shield (inline threat and data protection) and Deceive (native deception and decoys).
- The post states that ZPA is delivered as a cloud-native service across 200+ locations.

*How does this apply:* Example: A customer whose team is working through another emergency VPN patch window could use the blog's failure-mode comparison to frame a discussion about moving private application access to ZPA.

*Competitive:* In a Palo Alto Networks conversation, ZPA moves the discussion away from patching an exposed gateway: App Connectors make only inside-out connections with no public IPs or exposed DMZ gateways, and access is brokered per user and per application through the cloud-delivered Zscaler Zero Trust Exchange.

<sub>Check: fact-checked because competitive card, writer flagged low confidence</sub>

### ✅ How SASE Vendors Design Their Solution - Part 3: Not Everything Belongs in the Cloud (The Self-Hosted Necessity)
announcements · company · 2026-11-17 · 🟣 competitive (Zscaler side only) · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/how-sase-vendors-design-their-solution-part-3-not-everything)

A Zscaler blog post (Part 3 of the "How SASE Vendors Design Their Solution" series, by Julian Weinberger and Joe Arra) argues that a complete SASE architecture needs a hybrid topology with an on-premises Private Service Edge for locations that cannot reliably reach the cloud. It contrasts this with "stitched-together" hybrid solutions that use a separate on-premises software stack.

- The post describes a Private Service Edge (also called an on-premises SASE node) as a hardware appliance or, more commonly, a virtual machine that runs the same software, policies and inspection engine as the vendor's global security cloud.
- Per the post, a well-designed Private Service Edge is centrally managed from the same cloud console, receives the same policy updates and provides the same logging and telemetry as cloud-based counterparts.
- The post names local proxy processing for lowest latency and consistent DLP, threat prevention and access control policies as benefits of this design.
- For offline survivability, the post says the node continues operating autonomously if it loses connection to the cloud, enforcing the last known policy configuration and queuing local traffic logs.
- Use cases cited include air-gapped military networks, deep-sea oil rigs on high-latency satellite links, remote manufacturing plants running real-time industrial control systems, and offices in regions with severe geo-routing restrictions.

*How does this apply:* Example: A manufacturer with a remote plant running latency-sensitive industrial control systems could use this post to frame why it wants local enforcement that is managed from the same cloud console as its other sites.

*Competitive:* This post gives a Zscaler-authored checklist for judging any vendor's hybrid design (same software stack on-premises, one cloud console, offline enforcement of last known policy) that can be used to frame on-premises requirements in a Palo Alto Networks conversation.

<sub>Check: fact-checked because competitive card, availability, licensing or pricing language, writer flagged low confidence</sub>

### ⚪ MTLS Inspection Policy Enhancement
release-notes · ZIA · 2026-11-26 · [source](https://help.zscaler.com/zia/release-upgrade-summary-2026?applicable_category=zscalertwo.net&deployment_date=2026-11-26&id=1541958)

A ZIA release note deployed November 26, 2026 describes an mTLS Inspection Policy Enhancement. When configuring advanced settings, admins can enable the mTLS Inspection policy and select the URL categories it applies to.

- Product: ZIA (ZIA release notes, deployed 2026-11-26).
- The mTLS Inspection policy is enabled when configuring advanced settings.
- Admins can select the URL categories to which the mTLS Inspection policy applies.
- Further detail is in the Zscaler help article "Configuring Advanced Settings".

*How does this apply:* Example: A ZIA administrator could enable the mTLS Inspection policy in advanced settings and apply it only to the specific URL categories the security team chooses.

<sub>Check: auto-checked (no trigger applied)</sub>

### ⚪ Jira and Confluence - SSPM and API CASB scanning stopped working
advisories · Data Protection · 2026-11-26 · [source](https://trust.zscaler.com/zscaler.net/posts/32931)

Zscaler advisory: API CASB and SSPM scans for Jira and Confluence have failed and been interrupted since November 23, 2026, due to an upstream Atlassian authentication service outage. Atlassian has resolved its incident, but affected integrations remain in a "Reauthorization Required" state and must be reauthorized (clouds listed: zscaler.net, zscalerone.net, zscalertwo.net, zscloud.net, zscalerthree.net).

- Root cause: on November 23, 2026, from 15:19 UTC to 20:39 UTC (a 5-hour and 20-minute window), an upstream authentication service degradation affected Atlassian's OAuth server, and some OAuth token requests failed or timed out.
- Existing SSPM and API CASB (Data at rest scanning) integrations built on Jira and Confluence connectors failed to refresh their authentication tokens; active DLP and SSPM scans were interrupted for impacted customers.
- Affected: customers who have onboarded Jira and Confluence for DLP or SSPM scanning.
- To check: go to ZIA>Data Security>DSPM>Saas application tenants; if the onboarded Jira and Confluence app shows "Reauthorization required", the tenant might be affected.
- Action required: reauthorize the tenant. For Jira and Confluence with DLP and Malware scanning enabled, re-authorize the connectors in the ZIA portal at ZIA>Data Security>DSPM>Saas application tenants; Jira and Confluence with SSPM enabled must also reauthorize the tenant.

*How does this apply:* Example: an admin who finds their Jira connector showing "Reauthorization required" on the Saas application tenants page re-authorizes it so DLP scanning of Jira content can resume.

<sub>Check: auto-checked (no trigger applied)</sub>

### ✅ Beyond the Alert: Compare, Correlate, and Optimize Digital Experience with ZDX Data Explorer
announcements · ZDX · 2026-11-23 · [source](https://www.zscaler.com/blogs/product-insights/beyond-alert-compare-correlate-and-optimize-digital-experience-zdx-data)

A Zscaler blog post describes ZDX Data Explorer, a multi-dimensional data analysis and reporting tool in Zscaler Digital Experience for correlating and comparing network and application insights. The post highlights new analytical capabilities: metric-based threshold filtering, filtering by egress and intermediate ISP hop IP address, and ranking with Top/Worst 10 special filters.

- Console path: log in to Zscaler Experience Center, then Digital Experience > Reports > Data Explorer, and create a New View.
- Entitlements: ZDX Advanced allows one application and one metric; ZDX Advanced Plus allows four applications and four metrics.
- Both editions include Metric-Based Filters (multi-condition AND logic), Intermediate ISP Filters, Egress IP Filters, User Group Filters, Directional Sort Order, and Special Filters (Top/Worst 10).
- Grouped results can be ranked High-to-Low or Low-to-High, and Special Filters surface the Top 10 or Worst 10 Geolocations and Zscaler Locations.
- The setup steps describe an evaluation window between 2 Hours and 24 Hours (when applying advanced multi-filter grouping combinations) within the last 30 days, while the post's FAQ refers to a 14-day window.

*How does this apply:* Example: A network team investigating choppy Teams and Zoom calls could filter sessions by MOS < 4, group the results by Intermediate ISP, and check whether the degradation traces to an upstream transit hop rather than to the users' local connections.

<sub>Check: fact-checked because writer flagged low confidence</sub>

### ✅ Zscaler update on NGNIX CVEs - NGINX2Root Flaws
advisories · company · 2026-11-21 · [source](https://trust.zscaler.com/zscaler.net/posts/32841)

Zscaler posted a Trust portal advisory on November 21, 2026 stating it is aware of five NGINX vulnerabilities known as the NGINX2Root Flaws. Its Security and Engineering teams are investigating potential impact, and it recommends that customers patch their own NGINX installations to the latest vendor-provided version.

- CVEs listed: CVE-2026-123007, CVE-2026-123633, CVE-2026-121810, CVE-2026-123634 and CVE-2026-113425 (NGINX2Root Flaws in NGINX).
- Status: Zscaler Security and Engineering teams are investigating potential impact of NGINX2Root and associated downstream dependencies; Zscaler will update the post as new information emerges.
- Customer action: Zscaler recommends customers who run NGINX in their own environments patch those installations to the latest vendor provided version.
- The advisory was posted on trust.zscaler.com for clouds including zscaler.net, zscalerone.net, zscalertwo.net, zscalerthree.net, zscloud.net, private.zscaler.com and zdxcloud.net, among others.

*How does this apply:* Example: A customer's security team that runs NGINX on its own web servers might use this advisory as a prompt to inventory those servers and patch them to the latest vendor-provided version while watching the Trust portal post for Zscaler's investigation updates.

<sub>Check: fact-checked because writer flagged low confidence</sub>

### ✅ Attackers Exploit Optimizely Flaw To Inject Malicious JavaScript
threatlabz · ThreatLabz · 2026-11-19 · [source](https://www.zscaler.com/blogs/security-research/attackers-exploit-optimizely-flaw-inject-malicious-javascript)

Zscaler ThreatLabz details an incident in which, on November 16, 2026, an attacker exploited a vulnerability in Optimizely's Web Experimentation account signup flow to inject malicious JavaScript into the Project JavaScript (projectJS) field of customer projects. The code was then delivered to site visitors' browsers through Optimizely snippets, including snippets served from Optimizely's CDN.

- ThreatLabz identified more than 450 unique domains and more than 3,000 URLs serving the malicious script, across industries including Banking and Finance, E-commerce, Insurance, Airlines and Travel, and Telecommunications.
- The payload was designed to replace cryptocurrency wallet addresses, skim payment card details, steal cookies, capture page screenshots, and deliver iOS exploits to iPhones and iPads (the Coruna and DarkSword exploit kits, per reporting).
- In most affected snippets, the injected code was a loader that fetched a second-stage payload named track.js from attacker-controlled infrastructure such as 1688360[.]cc; captured card data was sent to 1688360[.]cc/card.php.
- Optimizely reported that it blocked the vulnerable path, deployed a fix, removed the injected code, ended active sessions, revoked tokens, reset access for affected accounts, and notified impacted customers.
- ThreatLabz has deployed protections for the campaign's IOCs, including Zscaler Advanced Threat Protection detections JS.PWS.Optimizely and HTML.Malurl.OPZ.

*How does this apply:* Example: A retailer that loads Optimizely snippets on its web pages could audit all Project JavaScript fields, rotate Optimizely API and session tokens, and enable SSL/TLS inspection for trusted sources so Advanced Threat Protection can inspect third-party scripts.

<sub>Check: fact-checked because ThreatLabz research</sub>

### ✅ Additional Predefined Applications
release-notes · ZDX · 2026-11-18 · [source](https://help.zscaler.com/zdx/release-upgrade-summary-2026?applicable_category=zdxcloud.net&deployment_date=2026-11-18&id=1547141)

ZDX is adding a set of new Predefined Applications, including ChatGPT, Claude, Gemini, Microsoft Copilot, Slack and several Google applications. This item appears in the ZDX release notes deployed November 18, 2026.

- New ZDX Predefined Applications: ChatGPT, Claude, Gemini and Microsoft Copilot.
- New Google Predefined Applications: Google Docs, Google Drive, Gmail, Google Account, Google Meet and Google Meet Lens.
- Also added: Network App and Slack.
- Release note deployment date: 2026-11-18 (ZDX release notes).
- Reference documentation: "Predefined Applications for ZDX".

*How does this apply:* Example: An IT team whose users rely on ChatGPT, Microsoft Copilot or Google Meet could check whether these new ZDX Predefined Applications cover the apps they want to watch for digital experience.

<sub>Check: fact-checked because writer flagged low confidence</sub>

### ⚪ Support for Multiple Notification Channels in Custom Workflows
release-notes · Workflow Automation · 2026-11-18 · [source](https://help.zscaler.com/workflow-automation/release-upgrade-summary-2026?applicable_category=Zscaler-Automation&deployment_date=2026-11-18&id=1542719)

Workflow Automation now lets you choose one or more notification channels (Email, Slack, or Teams) when configuring a Notify tile for a user notification or an escalation notification in custom workflows. When multiple channels are selected, a notification template can be specified for each channel.

- Configured on the custom email builder page when setting up a Notify tile for a user notification or an escalation notification.
- Supported channels are Email, Slack, and Teams; one or more can be specified.
- Notifications reach the user, manager, or approver through the selected channels.
- If multiple channels are selected, a notification template can be specified for each channel.
- Listed in the Workflow Automation release notes (DLP section), deployed 2026-11-18.

*How does this apply:* Example: A security team handling DLP incidents could configure an escalation Notify tile to alert an approver through both Email and Teams, using a different template for each channel.

<sub>Check: auto-checked (no trigger applied)</sub>

### ✅ Support for VPN (For Legacy Apps) Border Gateway Protocol Configuration
release-notes · ZPA · 2026-11-17 · [source](https://help.zscaler.com/zpa/release-upgrade-summary-2026?applicable_category=private.zscaler.com&deployment_date=2026-11-17&id=1541401)

ZPA now supports enhanced Border Gateway Protocol (BGP) routing options for VPN (For Legacy Apps), including summary routes and the ability to advertise local network segments while BGP is enabled. Zscaler says these enhancements are designed to streamline network deployments and provide greater routing flexibility, especially for organizations with large address spaces.

- Applies to ZPA VPN (For Legacy Apps) Border Gateway Protocol (BGP) configuration.
- Adds support for summary routes.
- Adds the ability to advertise local network segments while BGP is enabled.
- Intended for organizations with large address spaces that need greater routing flexibility.
- Listed in ZPA release notes with a deployment date of November 17, 2026; see "About Summary Routes" for details.

*How does this apply:* Example: A network team using ZPA VPN (For Legacy Apps) with BGP enabled could advertise a summary route for a large address range instead of many individual routes, while still advertising its local network segments.

<sub>Check: fact-checked because writer flagged low confidence</sub>

### ⚪ What's New with ZDX: Feed AIOps Tools, Prioritize VIPs, and Monitor Modern Web Performance
announcements · ZDX · 2026-11-17 · [source](https://www.zscaler.com/blogs/product-insights/what-s-new-zdx-feed-aiops-tools-prioritize-vips-and-monitor-modern-web)

The October 2026 ZDX release adds three capabilities: a GraphQL API for bulk telemetry extraction, VIP Users for prioritizing executive and critical user cohorts, and Real User Monitoring (RUM) for Single-Page Applications (SPA). All three are available for ZDX Advanced Plus customers.

- GraphQL API: extracts aggregated telemetry across devices, users, and applications in a single API call, with query windows up to 48 hours and a 14-day historical lookback; accessible at api.zdxcloud.net/graphql and through Zscaler OneAPI (api.zsapi.net/zins/graphql).
- VIP Users: define up to 5,000 priority users under ZDX Admin > VIP Management via CSV upload or Identity Provider (IdP) directory group mapping; automated sync requires an active SCIM/IdP integration (Okta or Microsoft Entra ID).
- VIP Users requires administrator roles with VIP Admin or VIP Viewer privileges, and adds a VIP filter across ZDX Incidents, User Overview, CloudPath, and administrative APIs.
- RUM for SPA: captures soft navigations, route changes, and real-time user interactions across React, Angular, and Vue applications, and measures client-side component render times, asynchronous API calls, and third-party script execution.
- RUM SPA tracking is enabled under ZDX Configuration > Applications and requires configured application monitoring definitions and the ZDX browser extension deployed to endpoints.

*How does this apply:* Example: A service desk could add its leadership team to a ZDX VIP Users cohort and apply the VIP filter in ZDX Incidents and CloudPath to isolate issues affecting those users.

<sub>Check: auto-checked (no trigger applied)</sub>

### ⚪ Zscaler Update on CVE-2026-114938 - Java4Shell Flaw in OpenJDK
advisories · company · 2026-11-17 · [source](https://trust.zscaler.com/zscaler.net/posts/32751)

Zscaler's Trust portal advisory on CVE-2026-114938 (Java4Shell Flaw in OpenJDK) states that Zscaler has patched all systems and that there is no evidence of abuse of this vulnerability in its cloud environments. The advisory also says the vulnerability does not impact ZIA or ZPA clouds, or Zscaler's distributed components.

- Update 3 (Sat, 21 Nov 2026 04:27:42 UTC): Zscaler has patched all systems, and the Zscaler Security team confirms there is no evidence of abuse in Zscaler cloud environments.
- Update 2 (Thu, 19 Nov 2026 23:20:09 UTC): the vulnerability does not impact ZIA or ZPA clouds, or Zscaler's distributed components.
- Zscaler recommends that customers patch affected OpenJDK installations to the latest vendor provided version.
- Zscaler ThreatLabz published a research post, "CVE-2026-114938: OpenJDK Base64 Decoder Vulnerable To Pre-Authentication RCE (Java4Shell)", with technical analysis, vulnerability scope and recommended customer mitigations for self-managed workloads.
- Advisory published 2026-11-17 on trust.zscaler.com. Its title lists clouds including zscaler.net, zscalertwo.net, private.zscaler.com and zdxcloud.net.

*How does this apply:* Example: A customer asking whether their Zscaler service is exposed to Java4Shell could be pointed to this advisory while their own team patches self-managed OpenJDK installations to the latest vendor provided version.

<sub>Check: auto-checked (no trigger applied)</sub>

### ✅ Go Dark or Go Unprotected? Why Your Workloads Need a Better Business Continuity Plan
announcements · Zero Trust Cloud · 2026-11-16 · [source](https://www.zscaler.com/blogs/product-insights/go-dark-or-go-unprotected-why-your-workloads-need-better-business-continuity)

Zscaler announced that Business Continuity Cloud, its existing business continuity and disaster-recovery capability for users, is now available for workloads. It adds a private data plane and control plane so workload traffic stays connected and inspected when the Zscaler Public Service Edge is unavailable or unreachable.

- Data plane outage: workload traffic sent through Cloud Connector fails over automatically to a dedicated, geographically separate standby cloud instance that enforces the same policies defined in the Zscaler Public Service Edge, and moves back automatically once the Public Service Edge is healthy.
- Backup path options: the Zscaler-managed Business Continuity Cloud (BCC), or a Zscaler Virtual/Private Service Edge deployed in the customer's own data centers.
- Control plane outage: customers can pre-configure a DNS TXT record that Cloud Connector polls periodically, giving them an external switch to trigger failover even when the Zscaler admin portal is unreachable.
- Fire drills: customers can validate failover on a defined subset of traffic on a regular cadence without redirecting all production traffic.
- Provisioning uses existing licensing, and configuration lives in one place rather than being repeated across each gateway.

*How does this apply:* Example: A customer running production workloads behind Cloud Connector could set up failover to the Zscaler-managed BCC and run periodic fire drills on a subset of traffic to show auditors a tested disaster-recovery path.

<sub>Check: fact-checked because availability, licensing or pricing language, writer flagged low confidence</sub>

### ✅ From App Access to Infrastructure Control: Extending Zero Trust to Privileged Systems
announcements · ZPA, Privileged Remote Access · 2026-11-16 · [source](https://www.zscaler.com/blogs/product-insights/app-access-infrastructure-control-extending-zero-trust-privileged-systems)

A Zscaler blog post published November 16, 2026 describes how Zscaler Privileged Remote Access (PRA), an add-on delivered natively on the existing Zscaler platform, extends zero trust from ZPA application access to full privileged session governance. It covers administrators, contractors, MSPs and third-party vendors who operate production servers, databases, network devices and OT/ICS environments.

- PRA delivers governed, monitored and recorded clientless access over SSH, RDP and VNC. The source says it is delivered 100% from the cloud with zero new servers or hardware to deploy.
- Just-In-Time (JIT) access: designated administrators review and grant time-bound access on demand, and access automatically expires when the maintenance or operational window closes.
- PRA retrieves domain credentials, private SSH keys or administrative passwords from a central Credential Vault and injects them into the target session (SSH, RDP, VNC), so the user never sees, copies or stores them.
- Controls that run inline during a session include clipboard controls, sandboxed file transfer with anti-virus scanning, inline DLP, and session proctoring and sharing, including immediate termination.
- Every keystroke, command and interaction is captured in a tamper-proof session recording, and PRA applies AI-powered risk scoring to prioritize review.

*How does this apply:* Example: A manufacturer could let an outside OT vendor service a specific controller through the secure browser portal during a JIT-approved maintenance window, with credentials injected and the session recorded for later audit.

<sub>Check: fact-checked because writer flagged low confidence</sub>

<details><summary>Skipped items</summary>

- Zero Trust for AWS Landing Zones: A Complete Architecture Guide · Architecture guide, no news · [source](https://www.zscaler.com/blogs/product-insights/zero-trust-aws-landing-zones)
- Occam's Razor in Cyber · Thought leadership · [source](https://www.zscaler.com/blogs/cxo-insights/occams-razor-in-cyber)
- The Governance Dead Zone: Why Your Private Apps Are the One Estate Nobody Audits · Thought leadership · [source](https://www.zscaler.com/blogs/product-insights/governance-dead-zone-why-your-private-apps-are-one-estate-nobody-audits)
- A Field Guide to OT Microsegmentation: Principles Before the How · Thought leadership · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/field-guide-ot-microsegmentation-principles-how)
- The Cost of an OT Outage Depends on How Much of the Plant You Have to Stop · Thought leadership · [source](https://www.zscaler.com/blogs/customer-stories/cost-ot-outage-depends-how-much-plant-you-have-stop)
- How to Stop Prompt Injection: 6 AI Security Tools to Block Attacks · Thought leadership · [source](https://www.zscaler.com/blogs/product-insights/how-to-stop-prompt-injection-with-6-ai-security-tools)
- NYDFS Part 500: Your AI Evidence Must Exist by December 31 · Financial compliance opinion · [source](https://www.zscaler.com/blogs/cybersecurity-best-practices/nydfs-part-500-your-ai-evidence-must-exist-december-31)
- When Cloud Services Fail, Security Is Still On The Clock · Thought leadership · [source](https://www.zscaler.com/blogs/product-insights/when-cloud-services-fail-security-still-clock)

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
- Client Connector (Windows) release notes 2026: 3 new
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
- Press releases (zscaler.com/press): 2 new (7 recently edited pages checked)
- Press releases (ir.zscaler.com): not read (HTTP 403)
- Trust advisories: 4 new
- GovCloud items ignored: 1
- Trust portal (your clouds + New York): 16 posts in the callout

</details>

<details><summary>Cost by step (estimate)</summary>

- triage: $0.22
- palo_alto_research: $2.33
- write_cards: $0.97
- fact_check: $0.60
- web searches (Palo Alto only): 20
- API calls: 50

</details>