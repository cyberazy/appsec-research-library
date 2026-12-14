# @ide9x

- **Public profile:** [https://x.com/ide9x](https://x.com/ide9x)
- **Focus areas:** UI vs API hidden fields, encoded-slash WAF, Directus unauth PII write-up, Discord /isadmin 403 flip, JS undocumented endpoints
- **Items indexed:** 7 (technique: 5, writeup: 2), dated 2025-08-10 to 2026-11-18
- **Public posts reviewed at collection:** 303
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (3), [GraphQL and API security](#graphql-and-api-security) (2), [Cross-site scripting](#cross-site-scripting) (1), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Chatbot read/write/execute** (2026-04-26, writeup): He published another Medium post whose slug is “the-chatbot-that-let-anyone-read-write-and-execute”: [medium.com/@ide9X/the-chatbot-that-let-anyone-read-write-and-execute-b79e5c7ddd2c](https://medium.com/@ide9X/the-chatbot-that-let-anyone-read-write-and-execute-b79e5c7ddd2c). The article body was not retrieved (HTTP 403), and it was not found on ide9x.dev, so the body is not summarized beyond the title. [source](https://x.com/ide9x/status/2048424908594581872) | [link 1](https://medium.com/@ide9X/the-chatbot-that-let-anyone-read-write-and-execute-b79e5c7ddd2c)
- **Discord-bot dashboard (first bounty, not a BB program)** (2025-11-19, technique): He said his first bounty was not from a bug-bounty program: he tested a small/new Discord bot dashboard and it became a critical finding. [tweet](https://x.com/ide9x/status/1991262831249854856) In the thread he described the method: basic SecLists fuzzing (`common.txt` / `big.txt`) turned up a `/sales` path that always redirected to a same-domain not-found page; the consistency made him pull the traffic into Burp. [source](https://x.com/ide9x/status/1991262831249854856) | [link 1](https://x.com/ide9x/status/1991269453074493804) | [link 2](https://x.com/ide9x/status/1991269580342215142)
- **Scope and impact caveats** (2025-08-10, technique): He described a plan-limit bypass: the UI capped a free user at three workspaces, but recapturing and resending the “create workspace” request in Burp produced unlimited workspaces with full permissions. The program listed “accessing features outside of plan” as out of scope, which he questioned. [tweet](https://x.com/ide9x/status/1954388172898521175) [source](https://x.com/ide9x/status/1954388172898521175) | [link 1](https://x.com/ide9x/status/1949158714113458511) | [link 2](https://x.com/ide9x/status/1975649287292789153) | [link 3](https://x.com/ide9x/status/2036874067270058162)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **Request and UI checks** (2026-11-18, technique): He wrote: don’t trust the UI; check the API response, because hidden fields are not always hidden. A screenshot was attached and is not transcribed. [tweet](https://x.com/ide9x/status/2123094476348665895) [source](https://x.com/ide9x/status/2123094476348665895) | [link 1](https://x.com/ide9x/status/2052199373006639130) | [link 2](https://x.com/ide9x/status/1990756184132116618)
- **Path and WAF encoding** (2026-08-18, technique): He was paid a $250 HackerOne bounty after a five-month delay, and shared this tip: a path like `api/v1/internal...` returned 403, while the same path with the slash URL-encoded (`api/v1%2finternal...`) returned 200. [tweet](https://x.com/ide9x/status/2089816080730489051) [source](https://x.com/ide9x/status/2089816080730489051) | [link 1](https://x.com/ide9x/status/2058937761684455438)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Undocumented and “resolved” endpoints** (2026-10-08, technique): He described an “informative to bounty” case: an undocumented endpoint found in JavaScript let him perform an action that the documented endpoint required verification for. Screenshots are not transcribed. [tweet](https://x.com/ide9x/status/2108263906749923563) [source](https://x.com/ide9x/status/2108263906749923563) | [link 1](https://x.com/ide9x/status/2084972661126414759) | [link 2](https://x.com/ide9x/status/2094462509944070606)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Directus unauthenticated PII** (2026-07-27, writeup): He published “2,643 Users Exposed: The Hidden Cost of a Forgotten Permission”: [medium.com/@ide9X/…](https://medium.com/@ide9X/2-643-users-exposed-the-hidden-cost-of-a-forgotten-permission-eba3fa950d61) (403 from this box). [source](https://x.com/ide9x/status/2081662421182071262) | [link 1](https://medium.com/@ide9X/2-643-users-exposed-the-hidden-cost-of-a-forgotten-permission-eba3fa950d61) | [link 2](https://ide9x.dev/blog/directus-2643-users-exposed/) | [link 3](https://x.com/ide9x/status/2048026821459906637)
