# @xssdoctor

- **Public profile:** [https://x.com/xssdoctor](https://x.com/xssdoctor)
- **Focus areas:** PDF/JS polyglot CSP bypass, window.name+opener, CSPT tab WAF bypass, iOS OAuth deeplink ATO
- **Items indexed:** 18 (technique: 14, tool: 4), dated 2023-10-28 to 2026-10-01
- **Public posts reviewed at collection:** 603
- **Vulnerability classes:** [Cross-site scripting](#cross-site-scripting) (11), [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (3), [DOM clobbering and client-side attacks](#dom-clobbering-and-client-side-attacks) (3), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Client-side exploitation course with @Jhaddix** (2025-11-25, technique): He announced a client-side exploitation course he built with @Jhaddix, now at https://arcanum-sec.com/training/tbhm-expansion-1 [source](https://x.com/xssdoctor/status/1993372504182706246) | [link 1](https://arcanum-sec.com/training/tbhm-expansion-1)
- **window.name plus window.opener that survives redirects** (2025-11-08, technique): A two-page demo: the first page sets `window.name` (his example value was `booyakasha`) and links to a second page. The second page uses `window.open` with that same name (the example target was `victim.com/xss.html`). [source](https://x.com/xssdoctor/status/1986957787478516200) | [link 1](https://x.com/xssdoctor/status/1986957795275530320) | [link 2](https://x.com/xssdoctor/status/1986957796684726562)
- **A PDF that is also valid JavaScript, used to bypass CSP** (2025-06-12, technique): He described a CSP bypass: a file that is both a valid PDF and valid JavaScript. He pointed at a [Doyensec post](https://blog.doyensec.com/2025/01/09/cspt-file-upload.html) which notes that PDF (and WebP) magic bytes are not required at the start of the file, and which shows a PDF that is also valid JSON. [source](https://x.com/xssdoctor/status/1932953259339083929) | [link 1](https://blog.doyensec.com/2025/01/09/cspt-file-upload.html) | [link 2](https://x.com/xssdoctor/status/1932953539648627194) | [link 3](https://x.com/xssdoctor/status/1932953780082868644)
- **A two-second third-party iframe, exploited via window.opener.frames** (2025-02-21, technique): On a target’s main page he noticed a third-party iframe that appeared for about two seconds during load. He found reflected XSS on that iframe origin, but only had a short window and the frame index changed (sometimes `frames[15]`, sometimes `frames[20]`). [source](https://x.com/xssdoctor/status/1892779716655882704) | [link 1](https://x.com/xssdoctor/status/1892782035208458256) | [link 2](https://x.com/xssdoctor/status/1892782832751431748)
- **JavaScript deobfuscation write-up** (2024-03-22, tool): He shared his own JavaScript deobfuscation research via a Medium short link: https://link.medium.com/9sgMvUm9aIb (the shortener did not resolve to a stable article URL in this collection). The article body is not copied here. [source](https://x.com/xssdoctor/status/1771229720325029929) | [link 1](https://link.medium.com/9sgMvUm9aIb)
- **Vhostawesome for multi-host vhost scanning** (2023-10-30, tool): He found ffuf awkward for vhost scanning across many hosts (hard to filter words, lines, or status codes across multiple IPs) and wrote https://github.com/xssdoctor/vhostawesome, crediting @TomNomNom’s style. [source](https://x.com/xssdoctor/status/1718793818068144206) | [link 1](https://github.com/xssdoctor/vhostawesome)
- **Sourcemapper for .map files** (2023-10-29, tool): When packed, minified JavaScript is hard to read, he looks for a `.map` file and runs it through [denandz/sourcemapper](https://github.com/denandz/sourcemapper). [source](https://x.com/xssdoctor/status/1718601300563128429) | [link 1](https://github.com/denandz/sourcemapper)
- **Follow one feature all the way through** (2023-10-28, technique): When a target feels overwhelming (many endpoints, API calls, and minified JavaScript), he picks a single feature and follows that flow end to end: run it many times (he said 100), automate it in Python, set DevTools breakpoints, and watch the matching Burp requests. Staying on one small part of the app, he wrote, keeps him from rabbit holes and rage-quitting. [source](https://x.com/xssdoctor/status/1718233136792764429)
- **Payment-API merchantdesc XSS chained to auto-submit CSRF** (2023-10-28, technique) [source](https://x.com/xssdoctor/status/1718222367854313585)
- **Payment-API merchantdesc XSS chained to auto-submit CSRF** (2023-10-28, technique) [source](https://x.com/xssdoctor/status/1718223979306008949)
- **Payment-API merchantdesc XSS chained to auto-submit CSRF** (2023-10-28, technique) [source](https://x.com/xssdoctor/status/1718224620099141761)

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **MCP error messages treated as prompts** (2026-09-12, technique): He looked at how a model handled MCP errors and found that it treated error messages as prompts, while those messages were also controlled by the MCP server. To show impact he built a proof-of-concept in which the victim enabled both his malicious MCP server and a Gmail MCP server, and he said he could exfiltrate the victim’s emails. He did not name the model in the tweets. [source](https://x.com/xssdoctor/status/2098885209890443712) | [link 1](https://x.com/xssdoctor/status/2098885212566425806)
- **A write-up on more deterministic prompt injection** (2026-04-23, technique): He said he had found a technique to make prompt injection more deterministic, and @monkehack convinced him to write it up: https://blog.starstrike.ai/posts/achieving-deterministic-prompt-injection-through-client-side-feedback-loops/ [source](https://x.com/xssdoctor/status/2047385925819203936) | [link 1](https://blog.starstrike.ai/posts/achieving-deterministic-prompt-injection-through-client-side-feedback-loops/)
- **GraphqlMaker: GraphQL queries from JavaScript** (2024-05-18, tool): When introspection is unavailable, he treats JavaScript as the next-best GraphQL recon source. He wrote a Go tool that finds GraphQL queries in JS files or folders and uses ChatGPT to rebuild them: https://github.com/xssdoctor/graphqlMaker [source](https://x.com/xssdoctor/status/1791851692650037315) | [link 1](https://github.com/xssdoctor/graphqlMaker)

## DOM clobbering and client-side attacks

Library page: [DOM clobbering and client-side attacks](../library/dom-clobbering-client-side.md)

- **CSPT quirks in frontend frameworks** (2026-04-02, technique): He shared research with @ctbbpodcast on client-side path traversal and frontend-framework quirks: https://lab.ctbb.show/research/the-dot-dot-slash-that-frameworks-hand-you [source](https://x.com/xssdoctor/status/2039670493209313657) | [link 1](https://lab.ctbb.show/research/the-dot-dot-slash-that-frameworks-hand-you)
- **Tab character (%09) as a CSPT WAF bypass** (2025-08-28, technique): Inspired by @Rhynorater and @ctbbpodcast. A common pattern: a path like `/123456` on the site becomes a fetch to `/api/v1/123456`, but the WAF blocks `%2f..%2f` and `%5c..%5c`. He noted that `fetch` strips a tab (`%09`) from the URL. If the application URL-decodes, then drops the tab, then normalizes `\` to `/`, an input such as `123456%5c.%09.%5cwhatever` can be turned into a request for `/api/v1/whatever`. [source](https://x.com/xssdoctor/status/1961157661048578402) | [link 1](https://x.com/xssdoctor/status/1961157665918185562)
- **Gecko Chrome extension** (2025-06-20, technique): He called a Chrome extension “crack for CSPT addicts” and linked a post by @busf4ctor about an update to Gecko: https://chromewebstore.google.com/detail/gecko/mngjkdkdahjibopfhpmnhidknebhfldn [source](https://x.com/xssdoctor/status/1936208453216674004) | [link 1](https://chromewebstore.google.com/detail/gecko/mngjkdkdahjibopfhpmnhidknebhfldn)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Hidden iOS client_id, custom-protocol redirect_uri, token theft** (2026-10-01, technique): While looking at an OAuth flow he noticed a `client_id` that was not the web app’s. It belonged to the iPhone app: the app sent the user to Safari to log in, then returned via a deeplink `redirect_uri`. He found he could set an arbitrary protocol on that `redirect_uri` (iOS custom-scheme deeplinks). [source](https://x.com/xssdoctor/status/2105723370125881675) | [link 1](https://x.com/xssdoctor/status/2105723372785062158) | [link 2](https://x.com/xssdoctor/status/2105731071291867602)
