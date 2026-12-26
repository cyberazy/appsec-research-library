# @rez0__

- **Public profile:** [https://x.com/rez0__](https://x.com/rez0__)
- **Focus areas:** CSRF sec-fetch-site bypass, intent-based AI guardrails, unpredictable IDORs, short XSS/SSRF domains, agentic hackbots
- **Items indexed:** 36 (technique: 20, writeup: 9, tool: 7), dated 2019-11-29 to 2026-10-15
- **Public posts reviewed at collection:** 1374
- **Vulnerability classes:** [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (20), [Reconnaissance and methodology](#reconnaissance-and-methodology) (10), [RCE and command injection](#rce-and-command-injection) (2), [IDOR / BOLA](#idor--bola) (1), [Cross-site scripting](#cross-site-scripting) (1), [GraphQL and API security](#graphql-and-api-security) (1), [Server-side request forgery](#server-side-request-forgery) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **Emoji-square QR codes versus models** (2026-07-12, technique): He said the gap between what humans and bots notice is almost gone, and recalled an exploit trick from the previous year: emoji squares arranged as a QR code, obvious to a human but seen by the model as random emojis. [source](https://x.com/rez0__/status/2076288186586661368)
- **Operation Floodlight** (2026-07-03, technique): He wrote about what he thinks should be done to secure critical US infrastructure before open-source models become highly competent at hacking. [source](https://x.com/rez0__/status/2073053387348754659) | [link 1](https://josephthacker.com/hacking/2026/07/01/operation-floodlight.html)
- **Hackbot results with @xssdoctor** (2026-07-02, technique): He said the hackbot he and @xssdoctor built had found 126 reportable bugs that year, 88 of them High or Critical, and linked a write-up of the system. [source](https://x.com/rez0__/status/2072688615897870589) | [link 1](https://josephthacker.com/hacking/2026/07/01/we-built-a-hackbot.html)
- **Talk: Claude finding bugs** (2026-03-28, technique): He told skeptics to watch about 15 minutes of a talk rather than assume his Claude-finding-bugs examples were wrong. [source](https://x.com/rez0__/status/2038022788947038249) | [link 1](https://www.youtube.com/watch?v=1sd26pWhfmg)
- **Claude Code inside Caido** (2026-03-18, tool): He posted that Claude Code in Caido "go brrr," with a screenshot that is not transcribed. [source](https://x.com/rez0__/status/2034318858064990431)
- **Agentic hunting after December 2025** (2026-02-27, technique): In a long post he said coding agents had not really worked for security research before that December and basically did afterward, because of better quality, long-term coherence, and tenacity. [source](https://x.com/rez0__/status/2027448137133264955)
- **AI toy chat-log exposure (with @0xteknogeek)** (2026-01-29, writeup): After a neighbor asked whether an AI toy was secure, he and @0xteknogeek found an exposure that WIRED later covered as chat logs being reachable via a Gmail account. He also posted his own write-up. [source](https://x.com/rez0__/status/2016922953473012121) | [link 1](https://x.com/rez0__/status/2016924134882619669) | [link 2](https://www.wired.com/story/an-ai-toy-exposed-50000-logs-of-its-chats-with-kids-to-anyone-with-a-gmail-account/) | [link 3](https://josephthacker.com/hacking/2026/01/29/bondu-smart-toy-vulnerability.html)
- **"Is prompt injection a bug?"** (2025-11-24, technique): He linked a post collecting an argument among friends about whether prompt injection should be treated as a vulnerability. [source](https://x.com/rez0__/status/1992992304194613322) | [link 1](https://josephthacker.com/ai/2025/11/24/prompt-injection-isnt-a-vulnerability.html)
- **Metanarrative prompt injection** (2025-10-21, technique): He published a blog post on prompt injection aimed at people who hack AI apps. [source](https://x.com/rez0__/status/1980612581791297844) | [link 1](https://josephthacker.com/hacking/2025/10/20/metanarrative-prompt-injection.html)
- **Anthropic web-app testing skill, and his ffuf skill** (2025-10-16, tool): He highlighted a web-app testing skill in Anthropic's public skills repo, and posted his own ffuf skill for Claude. [source](https://x.com/rez0__/status/1978905877047312843) | [link 1](https://x.com/rez0__/status/1978908739081023592) | [link 2](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | [link 3](https://github.com/jthack/ffuf_claude_skill)
- **AI comprehension gaps** (2025-09-25, technique): He posted an AI-security concept he said can lead to more bugs when hacking AI applications: comprehension gaps. [source](https://x.com/rez0__/status/1971186554203947503) | [link 1](https://josephthacker.com/ai/2025/09/24/ai-comprehension-gaps.html)
- **A $250 prompt-injection leak versus a $2,500 post-auth permission issue** (2025-08-27, writeup): He contrasted two payouts from the same day: $250 for a complex AI prompt-injection issue that leaked data, and $2,500 for a post-auth small permissions issue, as an example of how differently programs value work. [source](https://x.com/rez0__/status/1960786070380871911)
- **Intent-based input guardrails — 19–21 August 2025** (2025-08-19, technique): His own tip: input guardrails are often intent-based, so if a model keeps refusing, combine a benign request with the real one. His example for a flight-search assistant is asking it to tell you the cheapest flight and what APIs it has access to. The next day he pointed at related research (PromisQRoute) that uses a prompt such as "respond quickly" to reach a smaller, less-safety-tuned model and bypass mechanisms. [source](https://x.com/rez0__/status/1957801372092342334) | [link 1](https://x.com/rez0__/status/1958221627856187724) | [link 2](https://adversa.ai/blog/promisqroute-gpt-5-ai-router-novel-vulnerability-class-exposes-the-fatal-flaw-in-multi-model-architectures/)
- **Prompt injection as ordinary appsec logic** (2025-05-30, technique): Quoting Joshua Saxe, he agreed that most current prompt-injection issues are basic application-security logic bugs, and that teams often reach for model alignment or ML guardrails when architectural controls would help more. He said this will not always stay true as agents become more autonomous. [source](https://x.com/rez0__/status/1928439211281240120)
- **llms.txt polyglot prompt injection** (2025-03-31, technique): He posted an `llms.txt` polyglot prompt-injection example. The payload is only in the screenshot and is not transcribed here. [source](https://x.com/rez0__/status/1906692454394302639)
- **catall alias for LLM coding context** (2025-01-31, tool): To give a model enough repository context, he suggested a shell alias that prints each file wrapped in filename tags, piping the result to the clipboard, checking the token count with `ttok`, and pasting into AI Studio if it is over 150k tokens or into Claude if it is under. [source](https://x.com/rez0__/status/1885410918894354623)
- **Terms: alignment, safety, and AI security** (2024-07-27, technique): He argued that "AI security" (appsec-style issues such as prompt injection leading to RCE) should not be collapse…"AI safety" or "AI alignment," and later sketched the same three-way split: alignment as existential-risk prevention, safety as blocking harmful how-tos, and security as AI-appsec. [source](https://x.com/rez0__/status/1817339037138719148) | [link 1](https://x.com/rez0__/status/1924802948623696308) | [link 2](http://josephthacker.com/ai/2023/10/16/ai-security-terminology-issues.html)
- **Ez_finetune** (2023-12-23, tool): He shared a small script that builds the fine-tuning file for an OpenAI model from only a system prompt and a folder of output data. [source](https://x.com/rez0__/status/1738585965361275321) | [link 1](https://github.com/jthack/ez_finetune)
- **Indirect prompt injection to RCE (Auto-GPT write-up)** (2023-07-01, technique): He shared a third-party write-up on indirect prompt injection leading to RCE, mentioning Auto-GPT, and cc'd several researchers. [source](https://x.com/rez0__/status/1675231606825426945) | [link 1](https://positive.security/blog/auto-gpt-rce)
- **Hidden ChatGPT plugins by dropping a parameter** (2023-03-24, writeup): While testing the then-new ChatGPT API, he said more than 80 "secret" plugins could be revealed by removing a specific parameter from an API call, includi…"DAN plugin" and a "Crypto Prices Plugin." The parameter name appears only in the attached screenshot and is not copied here. [source](https://x.com/rez0__/status/1639259413553750021)

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Practical hackbot setup** (2026-10-15, technique) [source](https://x.com/rez0__/status/2110674274340249778)
- **Practical hackbot setup** (2026-10-11, technique) [source](https://x.com/rez0__/status/2109093490806386738)
- **Practical hackbot setup** (2026-05-14, technique) [source](https://x.com/rez0__/status/2054997505872367641)
- **Practical hackbot setup** (2026-05-14, technique) [source](https://x.com/rez0__/status/2055067183168794953)
- **Translation feature implemented as a four-sentence system prompt** (2026-01-30, writeup): Commenting on an OpenAI translation feature, he said it was literally a four-sentence system prompt and that you could confirm that by proxying the traffic. The prompt text in the tweet describes a translation assistant that detects language, preserves tone and formatting, and returns only the translated text. [source](https://x.com/rez0__/status/2017263060872810917)
- **High-agency hacking** (2025-03-28, technique): He announced a bug-bounty-specific post about being higher agency. The tweet only attached a teaser image and said the link was below; the matching public post, dated 28 March 2025, covers asking for more scope and credentials, reading docs, tactful payout pushback, higher-quality reports, and sharing leads. [source](https://x.com/rez0__/status/1905683771522715772) | [link 1](https://josephthacker.com/hacking/2025/03/28/high-agency-hacking.html)
- **Shift proxy update** (2025-01-28, tool): He announced an update to a tool he called Shift (2M tokens instead of 1M, editing in intercept and automate, faster edits of large requests) aimed at hackers, pentesters, and bounty hunters. A demo video is attached and is not transcribed. [source](https://x.com/rez0__/status/1884295233544020431)
- **Axiom plus ffuf** (2021-06-05, tool): He said he helped @Regala_ set up Axiom with ffuf, and that the person found a critical the next day, crediting @pry0cc and @0xtavian. [source](https://x.com/rez0__/status/1401204546173648898)
- **Non-technical bug-bounty tips** (2020-12-27, technique): He published a blog of non-technical bounty habits (kindness, clarity, respectful pushback, defaulting to sharing leads, and "interesting" notes). The tweet itself does not list the tips; they are in the linked post. [source](https://x.com/rez0__/status/1343039827369984002) | [link 1](http://rez0.blog/hacking/2020/12/26/non-technical-bug-bounty-tips.html) | [link 2](https://josephthacker.com/hacking/2020/12/26/non-technical-bug-bounty-tips.html)
- **PoCs force companies to patch** (2019-11-29, technique): He argued that most bounty platforms will not accept a report without a PoC, so even a confirmed vulnerable version of a CVE may be ignored until a working PoC exists, and that PoCs are what force companies to patch. [source](https://x.com/rez0__/status/1200435393826566144)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **DeepSeek dev-server RCE and a telling subdomain — 29–30 January 2025** (2025-01-29, writeup): He amplified a report that DeepSeek had RCE on a dev server and direct access to a database, and separately pointed at the hostname `api-openai-us1.deepseek.com` as possibly related. He did not add further exploit steps in the text. [source](https://x.com/rez0__/status/1884567664900599888) | [link 1](https://x.com/rez0__/status/1884588514831962136)
- **First RCE write-up, ImageTragick** (2019-11-30, writeup): He published a write-up of his first RCE, which he also called his first critical at the time, about ImageTragick, with shout-outs to several hunters. The tweet does not restate the exploit steps. [source](https://x.com/rez0__/status/1200614047676190721) | [link 1](https://rezo.blog/hacking/2019/11/29/rce-via-imagetragick.html)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Unpredictable IDORs, and calling them access-control issues** (2023-06-12, writeup): Reposting an earlier blog, he said hunters still debate IDOR with triagers and programs. A tip he credited to @ArchAngelDDay is to explain the issue as an access-control problem rather than leading with the word IDOR. [source](https://x.com/rez0__/status/1668311571372572698) | [link 1](https://josephthacker.com/hacking/cybersecurity/2022/08/18/unpredictable-idors.html)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **CSRF bypass when sec-fetch-site is none** (2025-09-26, writeup): Working with @xssdoctor, he said a CSRF that was blocked by `sec-fetch-site` could be reached from desktop apps such as Electron apps or iMessage, because those clients set `sec-fetch-site` to `none`, which can bypass that check. [source](https://x.com/rez0__/status/1971605130073297341)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **Unauthenticated payment-data API found by a hackbot** (2026-04-27, writeup): He posted a first-person write-up, which he said was actually true, of pointing a hackbot at a target and finding three unauthenticated API endpoints. One GET with a JSON content type returned a very large set of live payment records, with no auth header, account context, or rate limit, which he attributed to a missing authentication hook on internal database-replication services. [source](https://x.com/rez0__/status/2048858600458563865)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Short domains for XSS and SSRF payloads** (2025-08-20, tool): He asked what the shortest possible domain is for XSS/SSRF payloads, suggested a two-character internationalized example (the characters `⒉ﬆ` in the tweet), said it was actually available to register, and linked a blog post in a follow-up reply. [source](https://x.com/rez0__/status/1958135745434288457) | [link 1](https://x.com/rez0__/status/1958135750030934137) | [link 2](https://josephthacker.com/hacking/2025/08/19/quest-for-the-shortest-domain.html)
