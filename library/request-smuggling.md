# HTTP request smuggling / desync

- **Research theme:** Protocol, infrastructure and network-edge security
- **Scope:** HTTP/1.1 and HTTP/2 desync research (CL.TE, TE.CL, H2 downgrade, CL.0, 0.CL, browser-powered desync).
- **Entries:** 40 (2018 to 2026); research: 20, technique: 11, writeup: 6, learning: 3

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- CL.TE/TE.CL/H2 downgrade/0.CL; differential responses; never spray prod blindly.
- Turn off automatic Content-Length updates when probing smuggling.
- Classify CL.TE vs TE.CL (and other variants) from timeouts and truncated responses before writing an exploit.
- Keep a legitimate state-changing request (comment, login) as a template for the smuggled prefix.

## Annotated entries

### HTTP request smuggling Burp lab writeup

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-30 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/HTTP%20request%20smuggling%20burp%E9%9D%B6%E5%9C%BAwriteup

An incomplete lab writeup (the published post stops after diagnosis and capturing a comment request; it does not show the final capture of another user's request). Target lab: capture other users' requests via smuggling.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-18 | @albinowax | technique | Now everyone is busy turning off HTTP/2, it's a great time to look for HTTP request smuggl | [post](https://x.com/albinowax/status/2123100309065199643) |
| 2026-09-02 | @bountywriteups | writeup | Bug Bounty Writeup HTTP Request Smuggling: The Silent Killer Hiding in Your Proxy Chain: ([write-up](https://jerrome1.medium.com/http-request-smuggling-the-silent-killer-hiding-in-your-proxy-chain-5337e665fb32)) | [post](https://x.com/bountywriteups/status/2095076342589202923) |
| 2026-07-08 | @albinowax | technique | The field of desync flaws arising from deep implementation bugs is absolutely wild. This f | [post](https://x.com/albinowax/status/2074864867249442926) |
| 2026-04-17 | @albinowax | technique | HTTP/3 downgrade desync via a QUIC FIN! This is a really nice finding. There used to be a | [post](https://x.com/albinowax/status/2045132672922468535) |
| 2025-10-08 | @albinowax | writeup | The recording of "HTTP/1.1 must die: the desync endgame" has now landed on YouTube. Enjoy! ([write-up](https://www.youtube.com/watch?v=zr5y6Bapbnw)) | [post](https://x.com/albinowax/status/1975927622971347010) |
| 2025-08-18 | @WebSecAcademy | research | 0. CL desync attacks have long been considered unexploitable because they cause a deadlock | [post](https://x.com/WebSecAcademy/status/1957470836937433332) |
| 2025-08-08 | @WebSecAcademy | research | Can YOU complete this lab before provides the solution on August 15? This NEW | [post](https://x.com/WebSecAcademy/status/1953868628748599509) |
| 2025-08-07 | @PortSwiggerRes | learning | New lab: request smuggling Based on HTTP/1 Must Die, presented at | [post](https://x.com/PortSwiggerRes/status/1953569348884348935) |
| 2025-07-29 | @albinowax | technique | Our core website uses HTTP/2 end to end, but for maximum irony http1mustdie.com is stuck | [post](https://x.com/albinowax/status/1950209387076657589) |
| 2025-06-10 | @albinowax | research | I'm thrilled to announce "HTTP/1 Must Die! The Desync Endgame" is coming to ! Thi | [post](https://x.com/albinowax/status/1932442814287093870) |
| 2024-03-19 | @PortSwiggerRes | research | We've just published "Making desync attacks easy with TRACE" by new PortSwigger Research m | [post](https://x.com/PortSwiggerRes/status/1770095522969256270) |
| 2022-11-11 | @albinowax | technique | HTTP Request Smuggler now has a probe for desync flaws caused by broken header removal ope | [post](https://x.com/albinowax/status/1591043637307379712) |
| 2022-10-26 | @albinowax | research | ICYMI: Browser-Powered Desync Attacks is now on YouTube. Enjoy! | [post](https://x.com/albinowax/status/1585261211863629828) |
| 2022-10-24 | @PortSwiggerRes | research | The recording of Browser-Powered Desync Attacks from at has just land | [post](https://x.com/PortSwiggerRes/status/1584501353908699138) |
| 2022-09-16 | @albinowax | research | Last week I published a number of novel CL.0 desync techniques, alongside advice on tuning | [post](https://x.com/albinowax/status/1570764787730239492) |
| 2022-09-06 | @albinowax | technique | This update to HTTP Request Smuggler also adds a new attack type: "Launch all scans". Hope | [post](https://x.com/albinowax/status/1567158171633963009) |
| 2022-08-31 | @albinowax | research | I'm attempting to kick off some research on a topic unrelated to request smuggling & cache | [post](https://x.com/albinowax/status/1565002219644149760) |
| 2022-08-31 | @PortSwiggerRes | learning | Next week we're going to release an update to HTTP Request Smuggler that will expose a sig | [post](https://x.com/PortSwiggerRes/status/1564985527945805826) |
| 2022-08-16 | @albinowax | writeup | I've updated Browser-Powered Desync Attacks with a screenshot showing how HTTP pipelining ([write-up](https://portswigger.net/research/browser-powered-desync-attacks#connection-locked)) | [post](https://x.com/albinowax/status/1559553060116070401) |
| 2022-08-10 | @PortSwiggerRes | technique | Browser-Powered Desync Attacks: A New Frontier in HTTP Request Smuggling by | [post](https://x.com/PortSwiggerRes/status/1557426927006322688) |
| 2022-07-05 | @albinowax | research | Slides drafted Whitepaper drafted labs prepared Browser-Powered Desync A ([write-up](https://portswigger.net/research/talks?talkId=21)) | [post](https://x.com/albinowax/status/1544395750389547008) |
| 2022-06-07 | @albinowax | research | Excited to announce "Browser-Powered Desync Attacks: A New Frontier in HTTP Request Smuggl ([write-up](https://portswigger.net/research/talks?talkId=21)) | [post](https://x.com/albinowax/status/1534150684056203265) |
| 2022-05-19 | @albinowax | research | I'm thrilled to announce Browser-Powered Desync Attacks: A New Frontier in HTTP Request Sm ([write-up](https://blackhat.com/archive/usa/2022/briefings/schedule/index.html)) | [post](https://x.com/albinowax/status/1527204444923912192) |
| 2021-11-08 | @albinowax | research | Two days until the exclusive in-person edition of 'HTTP/2: The Sequel is Always Worse' at ([write-up](https://www.blackhat.com/eu-21/briefings/schedule/#http-the-sequel-is-always-worse-25206)) | [post](https://x.com/albinowax/status/1457742723566428164) |
| 2021-09-30 | @albinowax | learning | I'm doing internal testing on the upcoming HTTP/2 labs. Currently they're m | [post](https://x.com/albinowax/status/1443624094424047618) |
| 2021-08-05 | @albinowax | research | 5.5 hours until HTTP/2: The Sequel is Always Worse premiers at ! The presentation is ([write-up](https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn)) | [post](https://x.com/albinowax/status/1423299283802017795) |
| 2021-08-04 | @albinowax | research | HTTP/2: The Sequel is Always Worse is coming out tomorrow! Featuring 9 months of research ([write-up](https://portswigger.net/research/talks?talkid=19)) | [post](https://x.com/albinowax/status/1422858574707974146) |
| 2021-07-16 | @albinowax | writeup | We'll soon be updating to support advanced HTTP/2 attacks. Some of these requi ([write-up](https://docs.google.com/forms/d/e/1FAIpQLSerpC8xVpM3w_84DtTFJJdKDACnQppAHydkxJPpPH3FE2xyfg/closedform)) | [post](https://x.com/albinowax/status/1415978958596804608) |
| 2021-07-06 | @albinowax | research | I'm thrilled to announce HTTP/2: The Sequel is Always Worse is coming to too! ([write-up](https://defcon.org/html/defcon-29/dc-29-speakers.html#kettle)) | [post](https://x.com/albinowax/status/1412392445489430528) |
| 2021-05-17 | @albinowax | research | H2C Smuggling is a seriously cool HTTP/2 attack technique. It won't directly feature in my ([write-up](https://blog.assetnote.io/2021/03/18/h2c-smuggling/)) | [post](https://x.com/albinowax/status/1394317805336543238) |
| 2021-05-11 | @albinowax | research | I'm thrilled to announce "HTTP/2: The Sequel is Always Worse" will premiere at ([write-up](https://blackhat.com/archive/usa/2021/briefings/schedule/)) | [post](https://x.com/albinowax/status/1392220556938911745) |
| 2020-08-26 | @PortSwiggerRes | research | We have updated 's HTTP Request Smuggler with two new desync techniques from Ami | [post](https://x.com/PortSwiggerRes/status/1298574366909890560) |
| 2020-03-16 | @PortSwiggerRes | technique | The December update to HTTP Request Smuggler added a new desync technique by - | [post](https://x.com/PortSwiggerRes/status/1239514324990922758) |
| 2019-11-27 | @albinowax | research | My final presentation of HTTP Desync Attacks will be at Black Hat Europe next week. New co ([write-up](https://blackhat.com/archive/europe/2019/briefings/schedule/)) | [post](https://x.com/albinowax/status/1199700538780241928) |
| 2019-10-03 | @binitamshah | technique | HTTP Desync Attacks: what happened next : HTTP Desync Attacks: Request Smuggling Reborn : | [post](https://x.com/binitamshah/status/1179776765981609985) |
| 2019-10-03 | @PortSwiggerRes | technique | We've published new HTTP desync techniques, tooling and patches in HTTP Desync Attacks: wh | [post](https://x.com/PortSwiggerRes/status/1179742482420174848) |
| 2019-09-30 | @albinowax | technique | Using a WAF to block requests that have both TE and CL is not a complete mitigation for HT | [post](https://x.com/albinowax/status/1178606370733600768) |
| 2019-09-19 | @albinowax | research | My presentation of HTTP Desync Attacks at Global AppSec Amsterdam next week will fe ([write-up](https://globalappsecamsterdam2019.sched.com/event/Teol/http-desync-attacks-smashing-into-the-cell-next-door)) | [post](https://x.com/albinowax/status/1174676930639138816) |
| 2018-08-02 | @albinowax | writeup | Here are three cool web cache attacks unrelated to my upcoming talk: Web Cache Pois ([write-up](https://media.defcon.org/DEF%20CON%2024/DEF%20CON%2024%20presentations/DEFCON-24-Regilero-Hiding-Wookiees-In-Http.pdf)) | [post](https://x.com/albinowax/status/1024973242124132356) |

## Techniques shared by tracked researchers

6 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@bountywriteups](../researchers/bountywriteups.md#http-request-smuggling--desync) (3), [@_jensec](../researchers/_jensec.md#http-request-smuggling--desync) (1), [@inzo____](../researchers/inzo____.md#http-request-smuggling--desync) (1), [@mdp_sec](../researchers/mdp_sec.md#http-request-smuggling--desync) (1)
