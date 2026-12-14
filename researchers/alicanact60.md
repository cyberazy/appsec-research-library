# @alicanact60

- **Public profile:** [https://x.com/alicanact60](https://x.com/alicanact60)
- **Focus areas:** Akamai WAF HPP+double-encode XSS, open-redirect IP/allowlist bypasses, CSP-bypass XSS write-up, H1 invitations + Automattic IDOR, 2026 high/crit vs AI slop
- **Items indexed:** 5 (writeup: 3, technique: 2), dated 2018-08-13 to 2021-05-02
- **Public posts reviewed at collection:** 1252
- **Vulnerability classes:** [Cross-site scripting](#cross-site-scripting) (3), [Reconnaissance and methodology](#reconnaissance-and-methodology) (2)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **XSS and WAF** (2021-05-02, technique): He described a reflected XSS in a login redirect parameter (`ReturnUrl`) that got past an Akamai WAF (he spelled it “Akami”) using HTTP parameter pollution plus double URL-encoding: two `ReturnUrl` parameters, one a `javascript:` stub and the other a double-encoded script that alerted `document.domain`. The exact encoded string is not copied here. [source](https://x.com/alicanact60/status/1388857016605716480) | [link 1](https://x.com/alicanact60/status/1402393655122567168) | [link 2](https://x.com/alicanact60/status/1251977089256914944) | [link 3](https://x.com/alicanact60/status/1263828495718846464)
- **Open redirect tips** (2019-06-27, technique): He suggested searching a page’s source for words such as “back” or “redirect,” then placing a payload in that parameter on the vulnerable URL. [tweet](https://x.com/alicanact60/status/1144129726786822144) [source](https://x.com/alicanact60/status/1144129726786822144) | [link 1](https://x.com/alicanact60/status/1196376229391278082) | [link 2](https://[whitelisted-site) | [link 3](https://x.com/alicanact60/status/1174779120623980544)
- **PoC videos and a learning resource** (2018-08-13, writeup): He posted a batch of short vulnerability PoC videos, including Europa Parliament HTML injection ([watch?v=F90d_tqmYtg](https://www.youtube.com/watch?v=F90d_tqmYtg), [tweet](https://x.com/alicanact60/status/1028958173217140736)), Microsoft stored XSS (first expanded path [watch?v=HszO2jehMX8](https://www.youtube.com/watch?v=HszO2jehMX8); [source](https://x.com/alicanact60/status/1028958173217140736) | [link 1](https://www.youtube.com/watch?v=F90d_tqmYtg) | [link 2](https://www.youtube.com/watch?v=HszO2jehMX8) | [link 3](https://x.com/alicanact60/status/1028958449995075584)

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Disclosed HackerOne reports** (2020-10-16, writeup): He posted “How did I hack Hackerone?” linking a disclosed report whose public title is “Getting New Invitations without...” : [hackerone.com/reports/999789](https://hackerone.com/reports/999789). This collection does not copy the report body. [tweet](https://x.com/alicanact60/status/1316962740506906624) [source](https://x.com/alicanact60/status/1316962740506906624) | [link 1](https://hackerone.com/reports/999789) | [link 2](https://hackerone.com/reports/974222) | [link 3](https://hackerone.com/reports/920005)
- **Medium posts** (2018-09-05, writeup): He announced his first write-up, a Facebook bug-bounty permission issue: [medium.com/@alicanact60/facebook-bug-bounty-permission-bug-19c9358d2297](https://medium.com/@alicanact60/facebook-bug-bounty-permission-bug-19c9358d2297). The article body was not retrieved. [tweet](https://x.com/alicanact60/status/1037249649244033025) [source](https://x.com/alicanact60/status/1037249649244033025) | [link 1](https://medium.com/@alicanact60/facebook-bug-bounty-permission-bug-19c9358d2297) | [link 2](https://medium.com/@alicanact60/my-first-0day-exploit-csp-bypass-reflected-xss-bugbounty-c7efa4bed3d7) | [link 3](https://x.com/alicanact60/status/1048865703816847360)
