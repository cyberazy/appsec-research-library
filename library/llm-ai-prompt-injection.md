# LLM / AI security and prompt injection

- **Research theme:** AI / LLM security
- **Scope:** Direct and indirect prompt injection, agent and tool abuse, and AI security tooling.
- **Entries:** 12 (2024 to 2026); technique: 4, tool: 4, research: 3, writeup: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Indirect injection via retrieved content; markdown/image exfil; tool-call/agent scope; MCP.

## Annotated entries

### We're at the point where I'm putting prompt injection payloads in my report so AI doesn't

- **Author:** @Rhynorater | **Date:** 2026-11-19 | **Type:** writeup
- **Source:** https://x.com/Rhynorater/status/2123457669428076895

Notes that hunters now put prompt-injection text in bug reports so that AI-assisted triage does not wrongly merge distinct reports as duplicates. This is an example of LLMs entering the vulnerability-disclosure pipeline itself.

### 10 open-source tools for building, testing, and securing AI applications. 1. NeMo Guardrai

- **Author:** @DivyanshT91162 | **Date:** 2026-11-04 | **Type:** research
- **Source:** https://x.com/DivyanshT91162/status/2117986481146908859
- **Linked write-up:** https://github.com/NVIDIA-NeMo/Guardrails

Overview of ten open-source tools for guarding and testing LLM applications, including NVIDIA NeMo Guardrails, Guardrails AI, LLM Guard and garak.

### Where is the road?

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-09-24 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E6%95%A2%E4%B8%BA%E8%B7%AF%E5%9C%A8%E4%BD%95%E6%96%B9

The post is a methodology essay on AI agents, skills, and memory in web hunting, including a private benchmark of agent vs human results. Full annotation under [Reconnaissance and methodology](recon-methodology.md).

### A newly disclosed flaw in Microsoft’s official Azure DevOps MCP server shows how an inv

- **Author:** @The_Cyber_News | **Date:** 2026-07-22 | **Type:** tool
- **Source:** https://x.com/The_Cyber_News/status/2079882509501018238

Reports a disclosed flaw in Microsoft's Azure DevOps MCP server. A hidden pull-request comment could hijack a developer's AI coding assistant and make it exfiltrate data from projects the attacker could not reach directly, a confused-deputy pattern.

### THIS IS COOL! Someone just open-sourced 300+ AI security tools and every CISO is about to

- **Author:** @KanikaBK | **Date:** 2026-07-20 | **Type:** tool
- **Source:** https://x.com/KanikaBK/status/2079160407294660653

Points to a large open-source collection of 300+ AI security tools: jailbreak frameworks, prompt-injection testers, AI red-team agents and model-extraction tooling. The post does not identify the repository by name.

### Step-by-Step Indirect Prompt Injection "Indirect Prompt Injection" is when hidden instruct

- **Author:** @TakSec | **Date:** 2026-07-17 | **Type:** tool
- **Source:** https://x.com/TakSec/status/2078196181726060929

A step-by-step method for testing indirect prompt injection in agents. Enumerate the agent's tools, find the ones that ingest external content and the ones with side effects such as sending data or modifying records, then try to link the two.

### Open-source AI Agent Security resource , fully on the stack. It shows real at

- **Author:** @EdenEmarco177 | **Date:** 2026-06-06 | **Type:** technique
- **Source:** https://x.com/EdenEmarco177/status/2063329827126661269

An open-source teaching resource built on LangChain. It demonstrates prompt injection, indirect injection, cross-tenant data exfiltration and memory poisoning against agents, pairs each attack with a middleware fix, and maps them to the OWASP Top 10 for LLM Applications.

### Mastering the 2026 landscape means looking beyond the basics. Here are 50 attack vectors e

- **Author:** @theXSSrat | **Date:** 2026-04-12 | **Type:** technique
- **Source:** https://x.com/theXSSrat/status/2043275364462415978

A list of 50 current attack vectors for hunters, led by AI-specific ones: direct and indirect prompt injection, RAG poisoning and AI-agent abuse.

### Follow him: Helpful resources The Month of AI Bugs 2025 Source: Exfiltra

- **Author:** @7h3h4ckv157 | **Date:** 2026-02-22 | **Type:** research
- **Source:** https://x.com/7h3h4ckv157/status/2025659116035969165
- **Linked write-up:** https://embracethered.com/blog/posts/2025/announcement-the-month-of-ai-bugs/, https://embracethered.com/blog/posts/2025/chatgpt-chat-history-data-exfiltration/

Pointer to Johann Rehberger's (@wunderwuzzi23) "Month of AI Bugs 2025" series. The series disclosed prompt-injection-driven data exfiltration and command execution in coding agents and assistants, including ChatGPT, Codex, Cursor, Amp and Anthropic's filesystem MCP server.

### For those interested in LLM vulnerabilities, understand that prompt injection is not jailb

- **Author:** @rafabd1_ | **Date:** 2025-12-12 | **Type:** technique
- **Source:** https://x.com/rafabd1_/status/1999315643812712852

Argues that prompt injection is distinct from jailbreaking. Each AI-enabled feature, such as automated code editing, becomes its own attack surface once it ingests attacker-controlled content.

### This study shows how a single crafted email could make Microsoft 365 Copilot silently le

- **Author:** @rohanpaul_ai | **Date:** 2025-12-10 | **Type:** research
- **Source:** https://x.com/rohanpaul_ai/status/1998794384796684605

Summarizes a study of zero-click indirect prompt injection against Microsoft 365 Copilot, where one crafted email that the assistant reads automatically can make it silently leak internal data.

### garak - the LLM vulnerability scanner garak checks if an LLM can be made to fail in a wa

- **Author:** @bountywriteups | **Date:** 2024-11-01 | **Type:** tool
- **Source:** https://x.com/bountywriteups/status/1852357998414385663

Introduces garak, an open-source LLM vulnerability scanner. It probes models for prompt injection, jailbreaks, data leakage, hallucination and toxic output, and the post describes it as "nmap for LLMs".

## Techniques shared by tracked researchers

104 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@Zaddyzaddy](../researchers/Zaddyzaddy.md#llm--ai-security-and-prompt-injection) (21), [@rez0__](../researchers/rez0__.md#llm--ai-security-and-prompt-injection) (20), [@aacle_](../researchers/aacle_.md#llm--ai-security-and-prompt-injection) (13), [@mdp_sec](../researchers/mdp_sec.md#llm--ai-security-and-prompt-injection) (12), [@_jensec](../researchers/_jensec.md#llm--ai-security-and-prompt-injection) (8), [@bountywriteups](../researchers/bountywriteups.md#llm--ai-security-and-prompt-injection) (7), [@secseth_](../researchers/secseth_.md#llm--ai-security-and-prompt-injection) (7), [@migtissera](../researchers/migtissera.md#llm--ai-security-and-prompt-injection) (6), [@lostsec_](../researchers/lostsec_.md#llm--ai-security-and-prompt-injection) (3), [@xssdoctor](../researchers/xssdoctor.md#llm--ai-security-and-prompt-injection) (3), [@GodfatherOrwa](../researchers/GodfatherOrwa.md#llm--ai-security-and-prompt-injection) (2), [@_N0xi0us_](../researchers/_N0xi0us_.md#llm--ai-security-and-prompt-injection) (1), [@zseano](../researchers/zseano.md#llm--ai-security-and-prompt-injection) (1)
