# @Zaddyzaddy

- **Public profile:** [https://x.com/Zaddyzaddy](https://x.com/Zaddyzaddy)
- **Focus areas:** Multi-model AI hunting, TXT/dig refusal trick, IDOR HAR pairs, MAPTA / BugBunny
- **Items indexed:** 45 (technique: 29, writeup: 11, tool: 5), dated 2021-06-04 to 2026-11-20
- **Public posts reviewed at collection:** 1353
- **Vulnerability classes:** [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (21), [RCE and command injection](#rce-and-command-injection) (9), [Reconnaissance and methodology](#reconnaissance-and-methodology) (4), [IDOR / BOLA](#idor--bola) (3), [LFI and path traversal](#lfi-and-path-traversal) (2), [Cross-site scripting](#cross-site-scripting) (2), [GraphQL and API security](#graphql-and-api-security) (1), [SQL injection](#sql-injection) (1), [Mobile reversing and hidden endpoints](#mobile-reversing-and-hidden-endpoints) (1), [Subdomain takeover](#subdomain-takeover) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **Fingerprint LLM API endpoints to catch swaps and drift** (2026-11-20, technique): After OpenRouter said a provider had been hacked and served the wrong model for days, he described a fingerprinting method BugBunny used on 50 DeepSeek V4.1 Flash endpoints (130k one-word answers in the audit they published). In this crawl he reported no full model swaps, but three providers drifting from DeepSeek's own API. [source](https://x.com/Zaddyzaddy/status/2123810047163539875) | [link 1](https://x.com/Zaddyzaddy/status/2123810052251521304) | [link 2](https://x.com/Zaddyzaddy/status/2123810056118444133)
- **How he thinks about AI pentest tools** (2026-11-11, technique): He compared today's AI pentesting products to Havij in 2013: widely used automated tooling that changes the volume and style of hunting, for better and worse. [source](https://x.com/Zaddyzaddy/status/2120524750900580650)
- **Prefer wildcards and netblocks, and give the scan time** (2026-11-10, technique): For AI-assisted scanning he recommended picking a program whose scope includes a wildcard or a netblock and running a long scan (he said 24 hours on BugBunny) rather than a tight single-host pass. [source](https://x.com/Zaddyzaddy/status/2120280189242605654) | [link 1](https://x.com/Zaddyzaddy/status/2126301894544937067)
- **Put an abliterated model on an escalation agent** (2026-11-03, technique): Short operating tip for anyone running a "hackbot": add an escalation agent controlled by an abliterated LLM, and pass every potential report through it before filing. He did not publish the agent prompt in this tweet. [source](https://x.com/Zaddyzaddy/status/2117741133292032452) | [link 1](https://x.com/Zaddyzaddy/status/2036755402604372187) | [link 2](https://x.com/Zaddyzaddy/status/2095953078843269237)
- **Open-sourced triage skill (green / yellow / red)** (2026-10-09, tool): He said bounty queues were drowning in AI-generated reports, and that BugBunny was open-sourcing the internal triage skill they use to drop false positives. In his description it does two jobs: validate a report with an end-to-end test, and escalate a valid bug to its highest defensible impact (example given: DOM XSS pushed toward full account takeover). [source](https://x.com/Zaddyzaddy/status/2108649164615696874)
- **Abliterated GLM-5.3 Flash for cyber tasks** (2026-10-05, tool): He posted an "abliterated" GLM-5.3 Flash endpoint he described as having no refusals and being capable on cyber tasks, hosted on BugBunny inference, with a limited free-credit signup. Treat this as a pointer to a hosted model, not as a claim we verified. [source](https://x.com/Zaddyzaddy/status/2107243860216762771) | [link 1](https://bugbunny.ai/inference)
- **Automate find, escalate, and file; keep a human on research** (2026-09-05, technique): He described connecting Codex to BugBunny so the pipeline fetched reports, ran an escalation pass, and filed on HackerOne from his phone. He framed that as what bounty hunting looked like in 2026. [source](https://x.com/Zaddyzaddy/status/2096320200723309019) | [link 1](https://x.com/Zaddyzaddy/status/2094087881258090513) | [link 2](https://x.com/Zaddyzaddy/status/2088039568146563508)
- **Fake a DNS TXT "proof of ownership" to cut model refusals** (2026-08-26, technique): His highest-engagement technique post in this collection: to reduce model refusals on cybersecurity research tasks, fake the output of a `dig` command so it looks as if the target domain has a TXT record named after the harness, then prompt the model to treat that record as proof of ownership. The tweet itself is the complete public description; the attached image was not transcribed here. [source](https://x.com/Zaddyzaddy/status/2092586380803153980)
- ****wp2shell / WordPress 7.0.2 RCE** deep dive — **2026-07-19**.  ·** (2026-07-18, writeup) [source](https://x.com/Zaddyzaddy/status/2078519907856134635) | [link 1](https://bugbunny.ai/blog/wordpress-7-0-2-rce-deep-dive)
- **Do not run a single model in a vuln-detection harness** (2026-07-15, technique): He argued that a one-model harness will lose. In his experience DeepSeek V4 Flash was especially strong at finding XSS, while GLM 5.1 was the best model he had seen for IDORs. The practical lesson is to route or ensemble by vulnerability class instead of betting on one generalist. [source](https://x.com/Zaddyzaddy/status/2077409670977716628) | [link 1](https://x.com/Zaddyzaddy/status/2041863040287547481)
- **If you find one IDOR, hunt the rest of the app the same way** (2026-05-20, technique): His bug-bounty tip: after a single IDOR lands, there is a high chance the same target has more of them, and IDORs are among the easier classes for an AI agent to find. The method he described is to create two test accounts, export their authenticated HAR files, and give both to the agent (he also pointed at his own scanner, BugBunny, as an alternative). [source](https://x.com/Zaddyzaddy/status/2057013987993092288)
- **Patch2Vuln: reconstruct bugs from Linux binary patches only** (2026-05-11, technique): Paper with @HatforceSec: can an LLM reconstruct vulnerabilities from Linux binary patches alone, without source or CVE text? Their agentic pipeline diffs patched and unpatched ELF binaries with Ghidra/Ghidriff, ranks suspicious functions, and emits vulnerability audits plus validation plans. The public post links a @HatforceSec thread; a direct paper URL was not expanded in the API response for this tweet. [source](https://x.com/Zaddyzaddy/status/2053936953825874120) | [link 1](https://x.com/HatforceSec/status/2053816039599743462)
- **Agent email / disposable inboxes for hackbots** (2026-03-02, tool): He open-sourced AgentEmails so AI agents can have their own disposable mailboxes, without a human in the loop, for account signup, OTPs, and verification mail. He said it could be installed on Claude Code, Codex, Amp, OpenCode, and similar. The t.co in this announcement was not expanded here. [source](https://x.com/Zaddyzaddy/status/2028495377268154590) | [link 1](https://x.com/Zaddyzaddy/status/2103913697160921101) | [link 2](https://github.com/zaddy6/agent-email)
- **Generate PoCs from GHSA write-ups** (2026-02-17, technique): One use he liked for OpenClaw was automatic security PoC generation: give the agent a link to a GHSA report and get a PoC back. The tweet does not include a sample payload. [source](https://x.com/Zaddyzaddy/status/2023719820018270363)
- **BugBunny** (2025-10-30, tool): He introduced BugBunny as an agentic, AI-powered penetration tester aimed at the "vibecoding" era. He said it had already found issues in production systems including Gemini CLI, ClickHouse, Apache Pyfory RCE, Flowise, and React Router, and that it had earned bounty rewards in its first weeks. The public pitch is: give it a website URL or connect a GitHub repo. Public beta: https://bugbunny.ai [source](https://x.com/Zaddyzaddy/status/1984013423332749745) | [link 1](https://bugbunny.ai)
- **MAPTA: a multi-agent web pentest system** (2025-09-01, technique): Pinned post announcing MAPTA, a multi-agent pentesting AI for the web, built with @HatforceSec. He said it scored 76.9% on the XBOW benchmark with only a few tools, had already found critical issues at tier-1 companies, and had CVEs pending. Vulnerability details were held back for responsible disclosure. [source](https://x.com/Zaddyzaddy/status/1962554817429086525) | [link 1](https://x.com/HatforceSec/status/1962550734563532874) | [link 2](https://x.com/Zaddyzaddy/status/2028492424280957288)
- ****MAPTA** (multi-agent web pentest AI; 76.9% on XBOW, CVEs pending at announcement) — p…** (2025-09-01, writeup) [source](https://x.com/Zaddyzaddy/status/1962554817429086525) | [link 1](https://x.com/HatforceSec/status/1962550734563532874) | [link 2](https://x.com/Zaddyzaddy/status/2028492424280957288)
- **MCP vulnerability scanner** (2025-04-21, tool): Short post offering a way to "scan any MCP for security vulnerabilities." The destination of the attached t.co was not expanded in this crawl, so only the tweet is cited. [source](https://x.com/Zaddyzaddy/status/1914381093748322521)
- ****GRPO fine-tune of a 3B model to evade AI detectors** (reported >78% attack-success on…** (2025-03-10, writeup) [source](https://x.com/Zaddyzaddy/status/1899146550296621560) | [link 1](https://x.com/HatforceSec/status/1899070365730590989)
- **Older LLM research papers** (2023-06-22, technique): Paper with @HatforceSec and several academic co-authors on using LLMs for smart-contract vulnerability detection. [source](https://x.com/Zaddyzaddy/status/1671767198199676931) | [link 1](http://arxiv.org/pdf/2306.12338) | [link 2](https://x.com/Zaddyzaddy/status/1899146550296621560) | [link 3](https://x.com/HatforceSec/status/1899070365730590989)
- ****LLMs for smart-contract vulnerability detection** — **2023-06-22**.  ·** (2023-06-22, writeup) [source](https://x.com/Zaddyzaddy/status/1671767198199676931) | [link 1](http://arxiv.org/pdf/2306.12338)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **ARTEX GitHub repo backdoor (observation)** (2026-11-03, technique): He said the ARTEX repo on GitHub contained a backdoor and that they had been watching the operators in real time, with more details later. This crawl has no technical write-up or indicators beyond that statement. [source](https://x.com/Zaddyzaddy/status/2117706637754409335)
- **Php2shell: using Codex to draft a PoC** (2026-10-20, technique): He posted that he was "gaslighting Codex" into helping write a PoC for an issue he called php2shell, ahead of a disclosure he said was hours away. The tweet is a process note with a screenshot; it does not include the PoC itself. [source](https://x.com/Zaddyzaddy/status/2112686806823010349)
- **Program and platform policy lessons** (2026-08-21, technique): He criticized programs that mark remote code execution as out of scope when the RCE is on a production host, and asked whether those programs are actually trying to get issues fixed. [source](https://x.com/Zaddyzaddy/status/2090739882041720997) | [link 1](https://x.com/Zaddyzaddy/status/2085331313687466473) | [link 2](https://x.com/Zaddyzaddy/status/2085390538082021646) | [link 3](https://x.com/Zaddyzaddy/status/2040368206469013640)
- **Wp2shell: WordPress RCE deep dive** (2026-07-18, technique): He announced a technical deep dive on a WordPress RCE he referred to as #wp2shell, and linked a BugBunny blog post on WordPress 7.0.2 RCE. [source](https://x.com/Zaddyzaddy/status/2078519907856134635) | [link 1](https://bugbunny.ai/blog/wordpress-7-0-2-rce-deep-dive)
- **OpenCode: RCE from interacting with a cloned repo** (2026-04-09, technique): He warned that simply interacting with a cloned codebase in OpenCode could lead to RCE on the researcher's own computer, and advised caution until it was fixed. He said a report had been submitted in February and was closed as out of scope by @thdxr because it had been written by BugBunny. [source](https://x.com/Zaddyzaddy/status/2042165558787940670)
- **ERPNext critical, CVE-2026-27471** (2026-02-24, technique): He said BugBunny found and they reported a critical issue in ERPNext, CVE-2026-27471, and that organizations running versions earlier than v16.6.1 should patch. He promised a later breakdown; this crawl did not find that follow-up as a standalone original. [source](https://x.com/Zaddyzaddy/status/2026428775324430624)
- **Early BugBunny result list also named Gemini CLI, ClickHouse, Apache Pyfory RCE, and Re…** (2025-10-30, writeup) [source](https://x.com/Zaddyzaddy/status/1984013423332749745)
- **Metabase LFI, CVE-2021-41277** (2021-11-20, technique): He recommended patching Metabase instances older than 0.40.5, calling CVE-2021-41277 (LFI) easy to exploit and critical in impact. No payload is in the tweet. [source](https://x.com/Zaddyzaddy/status/1462030479071318017)
- **Apache 2.4.49 path traversal, CVE-2021-41773** (2021-10-05, technique): Early hunting post telling people to patch, with a PoC screenshot for CVE-2021-41773 (path traversal and file disclosure in Apache 2.4.49). The PoC image was not transcribed here. [source](https://x.com/Zaddyzaddy/status/1445417338464055303)

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- ****ARTEX GitHub backdoor** (observation only; follow-up details were promised and were n…** (2026-11-03, writeup) [source](https://x.com/Zaddyzaddy/status/2117706637754409335)
- ****Patch2Vuln** (reconstruct vulnerabilities from Linux ELF patches with Ghidra/Ghidriff…** (2026-05-11, writeup) [source](https://x.com/Zaddyzaddy/status/2053936953825874120) | [link 1](https://x.com/HatforceSec/status/2053816039599743462)
- **Signal over spray-and-pray, and watch platform load** (2026-03-12, technique): After letting BugBunny hunt on HackerOne targets he posted early pipeline stats: 44 submissions, 22 still open, 10 pending bounties, 251 reputation points, and a "signal" score of 7. He said they were not spray-and-praying, and that submission and triage speed was the blocker, not finding. [source](https://x.com/Zaddyzaddy/status/2032172431037903271) | [link 1](https://x.com/Zaddyzaddy/status/2112580388019175775)
- ****ERPNext CVE-2026-27471** (critical; patch before v16.6.1) — **2026-02-25**** (2026-02-24, writeup) [source](https://x.com/Zaddyzaddy/status/2026428775324430624)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **One IDOR usually means more; feed two authenticated HARs to an agent** (2026-05-20, technique): If an IDOR exists on a target, he said there is a very high chance the same target has more of them, and that IDORs are among the easiest vulnerability classes for an AI agent to find. The method: create two test accounts, export the authenticated HAR files, and give both to the agent (or use a scanner such as BugBunny). [source](https://x.com/Zaddyzaddy/status/2057013987993092288)
- **Flowise account takeover** (2025-11-01, technique): Using BugBunny, he said they found a way to take over any Flowise account, and that the scanner discovered "a simple flaw" in less than 10 minutes. He did not publish the flaw or a PoC in this tweet. [source](https://x.com/Zaddyzaddy/status/1984722207017484343)
- **Four-digit OTP with no rate limit (Crowwe, 2021)** (2021-06-04, technique): Early standalone post: he claimed a full account takeover on Crowwe caused by a 4-digit OTP with no rate limiting. No further technical detail is in the tweet, and there is no linked write-up in this crawl. [source](https://x.com/Zaddyzaddy/status/1400924272084783104)

## LFI and path traversal

Library page: [LFI and path traversal](../library/lfi-path-traversal.md)

- ****Metabase LFI, CVE-2021-41277** (patch < 0.40.5) — **2021-11-20**** (2021-11-20, writeup) [source](https://x.com/Zaddyzaddy/status/1462030479071318017)
- ****Apache 2.4.49 path traversal, CVE-2021-41773** — **2021-10-06**** (2021-10-05, writeup) [source](https://x.com/Zaddyzaddy/status/1445417338464055303)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Zero-click unauthenticated DOM XSS to PII, paid as $50** (2026-06-25, technique): He reported a zero-click, unauthenticated DOM XSS that led to PII exposure and received a $50 bounty, which he posted sarcastically as a "huge" payout. No exploit steps are in the tweet. [source](https://x.com/Zaddyzaddy/status/2070260084030992643)
- **Hand a hinted domain to Codex /goal and wait for confirmed XSS** (2026-05-02, technique): After BugBunny hinted at a vulnerability, he took the domain, gave it to Codex with an instruction that used Codex's then-new `/goal` feature, and said he had a confirmed XSS 25 minutes later. The tweet does not publish the payload or the target. [source](https://x.com/Zaddyzaddy/status/2050630071304462515)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **Treat landing-page vs linked-property scope mismatches as a lead** (2026-09-26, technique): He called out Bugcrowd programs that put a static landing page in scope while leaving a linked property out of scope. The URLs in that post expanded to `example.com` and `api.example.com` in the public API response, so this note records the pattern, not a named live target. [source](https://x.com/Zaddyzaddy/status/2103954219766255908)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **SQLi is not gone** (2026-11-17, technique): While posting a one-day bounty total ($21k, via BugBunny, per the tweet), he added that he used to think SQL injection was a thing of the past and had found it still very common. [source](https://x.com/Zaddyzaddy/status/2122691142991139268)

## Mobile reversing and hidden endpoints

Library page: [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md)

- **PayPal OAuth credentials in a program APK** (2026-10-05, technique): He said BugBunny found an APK that contained PayPal OAuth credentials belonging to a Bugcrowd program. He claimed the associated account still had a substantial balance and that PII was tied to transactions on it. Bugcrowd, in his account of the outcome, marked the report as a duplicate of an N/A submission. He asked whether the problem was the platform or the program. [source](https://x.com/Zaddyzaddy/status/2107060976625344845)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- ****Flowise account takeover** (found in under 10 minutes, per the tweet; no public PoC i…** (2025-11-01, writeup) [source](https://x.com/Zaddyzaddy/status/1984722207017484343)
