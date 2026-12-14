# GraphQL and API security

- **Research theme:** Authentication, authorization and logic
- **Scope:** GraphQL introspection, batching, authorization gaps and REST API testing.
- **Entries:** 31 (2019 to 2026); technique: 19, writeup: 6, research: 2, tool: 2, learning: 1, advisory: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Introspection, alias/batching DoS, nested IDOR, authz on mutations, field suggestions.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-10 | @gustavorobertux | technique | Bug Bounty Tip /30 GraphQL APIs are wide open in most programs. First thing to try: { | [post](https://x.com/gustavorobertux/status/2120154516066849234) |
| 2026-11-05 | @CyberMehul | technique | Bug Bounty GraphQL SSRF + RCE tips and edge case example: Introspection and mutation testi | [post](https://x.com/CyberMehul/status/2118312747008213228) |
| 2026-10-22 | @hackeriron1 | writeup | Yeah, I was awarded $×,××× for multiple vulnerabilities on I reported Multiple | [post](https://x.com/hackeriron1/status/2113382708940517595) |
| 2026-09-17 | @aacle_ | writeup | I delved deep into GraphQL security and studied numerous real-world bug bounty reports. He | [post](https://x.com/aacle_/status/2100553714625135029) |
| 2026-08-29 | @whotfbunny | writeup | Advanced bug bounty tip that separates script kiddies from top hunters: Stop testing end | [post](https://x.com/whotfbunny/status/2093788579722154179) |
| 2026-07-27 | @viehgroup | writeup | VIEH security Bookmark Series 1)GitHub: Open Redirect Bypass ×3 — Total earnings: $2001. 2 ([write-up](https://medium.com/@asingh25377/github-open-redirect-bypass-3-total-earnings-2001-088070a5b1de)) | [post](https://x.com/viehgroup/status/2081804652610486527) |
| 2026-07-19 | @whotfbunny | technique | Advanced Bug Bounty Tip: Hunt for BFLA in GraphQL Mutations, Not Just REST Most hunters | [post](https://x.com/whotfbunny/status/2078934192474452469) |
| 2026-07-15 | @whotfbunny | technique | Advanced bug bounty tip Stop testing IDOR only on GET requests. The real money is in sta | [post](https://x.com/whotfbunny/status/2077323249130623153) |
| 2026-06-04 | @theXSSrat | technique | CORS misconfig is still printing money in 2026. Here is the playbook: 1) Hunt endpoints th | [post](https://x.com/theXSSrat/status/2062586775973830889) |
| 2026-05-13 | @obscaries | research | If you’re into API security or bug bounty hunting, Black Hat GraphQL is absolutely worth r | [post](https://x.com/obscaries/status/2054516913703632899) |
| 2026-04-27 | @theXSSrat | technique | 100 web app attack vectors SQL injection via JSON bodies Blind SQLi in GraphQL queries Sto | [post](https://x.com/theXSSrat/status/2048712890937434376) |
| 2026-03-09 | @obscaries | tool | graphql-cop: Automated Security Auditing for GraphQL APIs I came across graphql-cop, | [post](https://x.com/obscaries/status/2031017586146840933) |
| 2026-01-19 | @infinitelogins | writeup | This week, Disclosed. Full issue → Highlights below goes crazy and ([write-up](https://getdisclosed.com/)) | [post](https://x.com/infinitelogins/status/2013265352801636600) |
| 2026-01-02 | @Omar_3lsayed | technique | IDOR Hunting Tips (Bug Bounty) • Test IDs across roles & tenants • Replay requests with | [post](https://x.com/Omar_3lsayed/status/2007083265497379153) |
| 2025-09-10 | @theXSSrat | technique | Golden tip: Classify the target first, then pick a focused method map. Don’t start testing | [post](https://x.com/theXSSrat/status/1965732031242879398) |
| 2025-06-30 | @NullSecurityX | technique | GraphQL Introspection + Injection 1⃣ Introspection enabled → attacker maps full schema | [post](https://x.com/NullSecurityX/status/1939731883392184424) |
| 2025-05-02 | @WebSecAcademy | learning | GraphQL endpoints are a playground for hackers if you know what you're doing. They're a ni | [post](https://x.com/WebSecAcademy/status/1918361121225859200) |
| 2025-01-07 | @atomiczsec | technique | I recently received a DM asking about IDOR vulnerabilities within GraphQL and if I had any | [post](https://x.com/atomiczsec/status/1876724784073257265) |
| 2024-05-03 | @PortSwiggerRes | technique | Custom columns are crazy powerful! We're still experimenting, but here's one to display th | [post](https://x.com/PortSwiggerRes/status/1786345129814495547) |
| 2023-12-09 | @Jayesh25 | technique | Question of the day: How to approach GraphQL Targets? Unlock the full potential of GraphQ | [post](https://x.com/Jayesh25/status/1733436057730072623) |
| 2023-11-25 | @Jayesh25 | research | Bug Bounty Tips: Unlocking GraphQL's Hidden Potential When it comes to GraphQL, it's e | [post](https://x.com/Jayesh25/status/1728313063823249705) |
| 2023-10-03 | @piyush_supiy | writeup | One of the bug that I found in a Bug Bounty: Story of $1000 Bug using simple Graphql Int | [post](https://x.com/piyush_supiy/status/1709090552103530810) |
| 2022-10-29 | @Bhuwan1004 | technique | Bug Type = Graphql introspection to retrieve sensitive information Bounty = 250$ | [post](https://x.com/Bhuwan1004/status/1586205416978948096) |
| 2022-10-03 | @shrekysec | tool | BEST FREE Burp Suite Extensions for : 1. Param Miner - Fuzz params everywhere 2. | [post](https://x.com/shrekysec/status/1576918259277905926) |
| 2022-06-07 | @MeAsHacker_HNA | technique | Some ways to find more IDOR 1⃣ No ID, No Worry /profile/user/self/info --> /profile/user | [post](https://x.com/MeAsHacker_HNA/status/1534159721032204289) |
| 2022-01-11 | @dhakal__bibek | advisory | Found IDOR vulnerability in graphql leading to 10 million PII leakage of victim, Yet anoth | [post](https://x.com/dhakal__bibek/status/1480752710555090945) |
| 2021-03-24 | @yeswehack | technique | What to do when faced with GraphQL? Learn more about leveraging GraphQL to take advantag | [post](https://x.com/yeswehack/status/1374668455354437632) |
| 2020-12-28 | @cyberanna101 | technique | Hey guys,was rewarded 100$ on my first GRAPHQL BUG. Introspection Query leaking graphql | [post](https://x.com/cyberanna101/status/1343619544754003968) |
| 2020-04-05 | @Unknownuser1806 | technique | IDOR on API endpoints. GraphQL — Common vulnerabilities & how to exploit them XSS WAF & Ch | [post](https://x.com/Unknownuser1806/status/1246793926691844098) |
| 2020-02-15 | @R0X4R | technique | A small tip for bug hunters while testing on GraphQL use schema query instead of introsp | [post](https://x.com/R0X4R/status/1228524631348277249) |
| 2019-12-25 | @Unknownuser1806 | technique | 2FA Bypass Techniques — Only Checklists Find Secret API-Keys GraphQL IDOR leads to informa | [post](https://x.com/Unknownuser1806/status/1209821575450517504) |

## Techniques shared by tracked researchers

19 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@aacle_](../researchers/aacle_.md#graphql-and-api-security) (3), [@GodfatherOrwa](../researchers/GodfatherOrwa.md#graphql-and-api-security) (3), [@_godiego__](../researchers/_godiego__.md#graphql-and-api-security) (2), [@ide9x](../researchers/ide9x.md#graphql-and-api-security) (2), [@_jensec](../researchers/_jensec.md#graphql-and-api-security) (1), [@a7mad__n1](../researchers/a7mad__n1.md#graphql-and-api-security) (1), [@bountywriteups](../researchers/bountywriteups.md#graphql-and-api-security) (1), [@hacker_](../researchers/hacker_.md#graphql-and-api-security) (1), [@mdp_sec](../researchers/mdp_sec.md#graphql-and-api-security) (1), [@Paaastha](../researchers/Paaastha.md#graphql-and-api-security) (1), [@rez0__](../researchers/rez0__.md#graphql-and-api-security) (1), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#graphql-and-api-security) (1), [@zseano](../researchers/zseano.md#graphql-and-api-security) (1)
