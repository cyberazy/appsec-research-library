# @migtissera

- **Public profile:** [https://x.com/migtissera](https://x.com/migtissera)
- **Focus areas:** Not primarily bug bounty (Tess/LLMs); Drost CE MCP offsec agent, Msty prompt-pack RCE, DrostBench + attack-path series, WhiteRabbitNeo
- **Items indexed:** 10 (technique: 7, writeup: 3), dated 2025-05-27 to 2026-12-02
- **Public posts reviewed at collection:** 323
- **Vulnerability classes:** [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (6), [RCE and command injection](#rce-and-command-injection) (2), [Server-side request forgery](#server-side-request-forgery) (1), [IDOR / BOLA](#idor--bola) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **Model skill versus fine-tunes** (2026-10-14, technique): He argued you do not need a cybersecurity-specific or “abliterated” fine-tune for offensive work: stock DeepSeek or GLM models were enough in his harness, and a fine-tune mainly removes the skill requirement from the operator. [tweet](https://x.com/migtissera/status/2110206689572167866) [source](https://x.com/migtissera/status/2110206689572167866) | [link 1](https://x.com/migtissera/status/2112328421485445466)
- **Drost Community Edition (open source)** (2026-10-13, technique): He open-sourced Drost-v1 as Drost Community Edition under Apache 2.0. He described it as a local, container-native offensive-security toolkit: one Docker container, 159 MCP tools, Linux and macOS, and direct use from any MCP-compatible coding agent, with no engagement telemetry sent back to him. Product page: [drost.ai/community](https://www.drost.ai/community). [source](https://x.com/migtissera/status/2109868757808283926) | [link 1](https://www.drost.ai/community) | [link 2](https://github.com/drost-ai/drost-community) | [link 3](https://x.com/migtissera/status/2109868763302789218)
- **Attack-path series** (2026-10-02, technique): He said the most important habit he learned after entering cybersecurity (with AI speeding that up) was thinking in attack paths: a single vulnerability matters less than whether you can chain it further. [source](https://x.com/migtissera/status/2106128627939385548) | [link 1](https://learn.drost.ai/articles/fundamentals/) | [link 2](https://learn.drost.ai/articles/attack-surface-mapping/) | [link 3](https://x.com/migtissera/status/2107120597688033537)
- **Benchmarks** (2026-06-17, technique): He released DrostBench v1: 100 disposable, authorized web-app challenges for measuring autonomous offensive agents. Each challenge hides several decoy bugs next to the one path that actually reaches the flag, so the agent has to pick the right issue and exploit it end to end. [source](https://x.com/migtissera/status/2067338029950468428) | [link 1](https://x.com/migtissera/status/2067338031577915765) | [link 2](https://x.com/migtissera/status/2067338034610315374) | [link 3](https://eval.agentcyberrange.io/)
- **Other findings he described** (2026-06-15, writeup): He said Drost independently rediscovered nginx-poolslip (CVE-2026-9256) as a known-answer check: it read the source, built nginx with ASAN, triggered the heap overflow, and proved it. Write-up: [drost.ai/research/drost-nginx-poolslip](https://www.drost.ai/research/drost-nginx-poolslip) (page title: “Drost rediscovered nginx-poolslip and proved it with ASAN”). [source](https://x.com/migtissera/status/2066542497107705868) | [link 1](https://www.drost.ai/research/drost-nginx-poolslip) | [link 2](https://x.com/migtissera/status/2113020979853344886) | [link 3](https://x.com/migtissera/status/2117312537410912447)
- **How he says the harness should be built** (2026-06-10, technique): He argued that many AI-and-cyber projects start from traditional security methods and try to encode them into agents, whereas he built Drost as an agentic harness first, then used recursive adversarial training (red-team agents versus blue-team agents, ideas borrowed from earlier computer-vision adversarial work). [source](https://x.com/migtissera/status/2064791781770977485) | [link 1](https://x.com/migtissera/status/2064791783788425281) | [link 2](https://x.com/migtissera/status/2080734762441101522) | [link 3](https://x.com/migtissera/status/2114078969528279337)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **Private-lab and benchmark observations** (2026-12-02, technique): These are evaluations on labs or scored challenges he described, not instructions for attacking production systems. [source](https://x.com/migtissera/status/2128178910106099824) | [link 1](https://x.com/migtissera/status/2124908697218699315) | [link 2](https://x.com/migtissera/status/2118385770138640813)
- **Msty Studio prompt-pack RCE** (2026-10-27, writeup): He announced an RCE in Msty Studio 2.9.9. [tweet](https://x.com/migtissera/status/2114888001126015367) In the next post he said the trigger was importing and searching a crafted prompt pack: one prompt’s title became JavaScript in the Electron renderer, crossed the IPC boundary, and launched a native process as the desktop user. [source](https://x.com/migtissera/status/2114888001126015367) | [link 1](https://x.com/migtissera/status/2114888058944569549) | [link 2](https://www.drost.ai/research/msty-studio-prompt-pack-rce) | [link 3](https://x.com/migtissera/status/2114888249495941314)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Method tips (not full exploits)** (2026-10-06, writeup): He said most web hacks start with one attacker-controlled value in a URL, and listed six common failure classes: IDOR, open redirect, XSS, SQLi, path traversal, and SSRF. A video was attached and is not transcribed. [tweet](https://x.com/migtissera/status/2107270911099560341) [source](https://x.com/migtissera/status/2107270911099560341) | [link 1](https://github.com/trinity-cloud/apksaw/blob/main/docs/case-studies/kimi-audit.md) | [link 2](https://x.com/migtissera/status/2046990748604932145) | [link 3](https://x.com/migtissera/status/1919812564286161218)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Legal practice labs** (2025-05-27, technique): He warned that attacking systems without authorization is a crime, and recommended OWASP Juice Shop as a maintained, deliberately insecure Docker app covering a wide slice of the OWASP Top Ten, for legal local practice: [owasp.org/www-project-juice-shop/](https://owasp.org/www-project-juice-shop/), [github.com/juice-shop/juice-shop](https://github.com/juice-shop/juice-shop). [source](https://x.com/migtissera/status/1927444155074031749) | [link 1](https://owasp.org/www-project-juice-shop/) | [link 2](https://github.com/juice-shop/juice-shop) | [link 3](https://x.com/migtissera/status/2095959958831730927)
