# @secseth_

- **Public profile:** [https://x.com/secseth_](https://x.com/secseth_)
- **Focus areas:** Burp Repeater export, Cloudflare grepcidr, JS-chunk monitoring, agent pipelines / context engineering
- **Items indexed:** 19 (technique: 15, tool: 4), dated 2022-04-29 to 2026-12-02
- **Public posts reviewed at collection:** 142
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (10), [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (7), [Cross-site scripting](#cross-site-scripting) (2)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Long wait for a first HackerOne response** (2026-09-17, technique): He said the HackerOne triage backlog must have been heavy, and that he did not remember waiting that long for a first response. The tweet quotes @_jensec and includes a screenshot that is not transcribed here. [source](https://x.com/secseth_/status/2100663209191682138) | [link 1](https://x.com/_jensec/status/2100636957563126032)
- **Campaign on selected scopes when the budget is tight** (2025-01-24, technique): Commenting on a program budget constraint, he suggested adding to the pool and running a campaign on selected scopes, calling that the best option for both sides when money is limited. [source](https://x.com/secseth_/status/1882806373374923183)
- **Cloudflare IP ranges plus grepcidr** (2024-06-29, tool): He pointed at Cloudflare's published IP list and said you can test whether an address falls in that range with a command such as grepcidr. [source](https://x.com/secseth_/status/1807065710243303551) | [link 1](https://www.cloudflare.com/en-in/ips/)
- **Time-based bounty evaluation** (2024-06-05, technique): He criticised evaluating a bounty at Exness based on how long the work took, and said a program that prices that way is behind and would leave most researchers underpaid. [source](https://x.com/secseth_/status/1798377588332876287)
- **Report and forget** (2024-02-18, technique): After a sarcastic earlier reply, he said it is normal for programs to take one to two weeks to respond, and that the useful habit is to report and forget, because waiting on a response only creates frustration. [source](https://x.com/secseth_/status/1759291840103108892)
- **Export Repeater history from Burp Search** (2023-12-30, tool): In a reply, he said you can do this in Burp Search: restrict the search to Repeater, select all of the results, then hold Shift, right-click, and choose Save selected items. [source](https://x.com/secseth_/status/1741064491293368405)
- **Filter for recently closed, undisclosed reports** (2023-10-30, technique): Replying to HackerOne, he asked for a filter that would show recently closed reports that have not been disclosed. He said no such filter existed. [source](https://x.com/secseth_/status/1719038325590565271)
- **Do not run a campaign over a long triage backlog** (2023-10-09, technique): He asked HackerOne and the community whether a program with a long backlog of already-triaged reports should be allowed to run a campaign, and argued that known issues should be fixed first so researchers' time is not wasted. In a follow-up he said platforms should also put restrictions on programs, or at least let a campaign summary highlight known issues. [source](https://x.com/secseth_/status/1711418474327941328) | [link 1](https://x.com/secseth_/status/1711419558068953313)
- **Intigriti auto-suspend and budget allocation** (2023-07-03, technique): He guessed that Intigriti's auto-suspend behaviour comes from the platform allocating a bounty from the program's budget whenever a report is submitted. [source](https://x.com/secseth_/status/1675788163959369728)
- **Same-root-cause duplicate grouping** (2022-04-29, technique): Asking whether a program was paid, he said some programs mark reports as duplicates on the claim that they share a root cause, even when the endpoints do not look related and a shared root cause seems unlikely. He treated that as usual behaviour for those programs. [source](https://x.com/secseth_/status/1520081631502950402)

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **Context engineering and ROI** (2026-12-02, technique): In a reply, he said he had been focusing on context engineering for a couple of months, that tokens and ROI had increased significantly, and that the payout was worth the time. [source](https://x.com/secseth_/status/2128038463794749443)
- **Model pair he was using** (2026-10-15, technique): Asked what he was using, he answered Claude Opus 5 max plus GLM 5.3. No further setup is described. [source](https://x.com/secseth_/status/2110751440490926401)
- **Bounty platforms as researcher verification** (2026-09-23, technique): He argued that platforms such as HackerOne and Bugcrowd, which already hold a long history of a researcher's work, would be a better bridge for independent researchers needing cyber access than KYC checks used by AI labs such as OpenAI or Anthropic. [source](https://x.com/secseth_/status/2102872921681367197)
- **Harness engineering when token costs rise** (2026-08-12, technique): He agreed that cheap or subsidized tokens make some current AI habits work, but said that once token costs go up, better results with fewer tokens matter more, and that is where harness engineering starts to matter. [source](https://x.com/secseth_/status/2087523191044678033)
- **Agent-driven pipelines, not just prompts** (2026-04-10, technique): In a two-part thread he said bug bounty is not dying, but it is shifting toward an agent-driven pipeline. The hunters who will thrive, in his view, are not the ones who only prompt models, but the ones who build pipelines efficient enough that the agent knows what to look for. The gap between "using AI" and "weaponizing AI" in bug bounty is large; [source](https://x.com/secseth_/status/2042567059310284802) | [link 1](https://x.com/secseth_/status/2042567063139668250)
- **Teach your agent a knowledge layer** (2026-04-03, technique): Quoting a post about agents that own their own knowledge, he said those agents do not need infinite context windows; they need good file organisation and the ability to read their own indexes. He applied the same idea to bug bounty: everyone is using the same models, and the edge is what you teach yours to remember. [source](https://x.com/secseth_/status/2040027449824850107)
- **Self-critique loop after a model writes a plan** (2026-03-30, technique): He said a single prompt never captures the picture in his head. After Claude builds a plan, he tells it to act as a harsh critic of its own work and to find every flaw, gap, and assumption. [source](https://x.com/secseth_/status/2038533626120511580) | [link 1](https://x.com/secseth_/status/2038533808941867420)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Jsmon for JavaScript monitoring** (2024-02-23, tool): Replying about a new JS-monitoring tool, he asked how it differed from the existing jsmon project besides scanning for secrets, APIs, and URLs. [source](https://x.com/secseth_/status/1760945358077636866) | [link 1](https://github.com/robre/jsmon)
- **Hashed or chunked JavaScript files** (2024-02-23, tool): In the same thread, he said the hardest part of JS monitoring for him was staying current with hashed (chunked) `.js` files. Programs do this differently: some put the files directly in the HTML of the main page, and some nest them, which is why a general framework is hard. [source](https://x.com/secseth_/status/1760960337413562456) | [link 1](https://x.com/secseth_/status/1760960383983001762)
