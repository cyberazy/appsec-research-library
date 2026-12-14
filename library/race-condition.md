# Race conditions

- **Research theme:** Authentication, authorization and logic
- **Scope:** Limit-overrun and TOCTOU bugs, single-packet attack and timing techniques.
- **Entries:** 19 (2020 to 2026); writeup: 9, technique: 5, research: 3, learning: 2

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Parallelize redeem/limit/apply; single-packet attack; limit-overrun/TOCTOU.
- On one HTTP/2 connection, compare response times of a two-request group to see if the app is concurrent or queued.
- Map sub-states: cart contents during checkout, email value during confirmation send, token empty after insert, time-based token material.
- When a time-based race fails, vary cookies and CSRF tokens; identical session state can add jitter.
- If a missing parameter is rejected, try empty arrays or other type-confusion values.
- In Turbo Intruder, give each race batch its own gate so cycles stay ordered.

## Annotated entries

### (non-English post; see source)

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-02-13 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/Race%20conditions%EF%BC%88%E6%9D%A1%E4%BB%B6%E7%AB%9E%E4%BA%89%EF%BC%89

A walkthrough of four PortSwigger race labs, framed around finding a sub-state in a business flow rather than blindly flooding one request. The author enables HTTP/2 in Burp first.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-19 | @52_Hz_h1 | writeup | Bypassing a postMessage allowlist with a race condition. The origin check passes for the a | [post](https://x.com/52_Hz_h1/status/2123373832056557712) |
| 2026-03-19 | @ctbbpodcast | research | The Research Lab is on fire this week, we just got a new writeup from SharkazFR: - TOCTOU | [post](https://x.com/ctbbpodcast/status/2034619648277463180) |
| 2026-01-22 | @Fr6ey | technique | OAuth misbinding Token confusion (using access token as ID token, etc.) SSO bypass via par | [post](https://x.com/Fr6ey/status/2014455632733339990) |
| 2026-01-16 | @a13h1_ | writeup | Race conditions are often treated as edge cases - but their impact can be massive. In this | [post](https://x.com/a13h1_/status/2012170475879710973) |
| 2025-11-09 | @InfoSecComm | writeup | New Writeup Alert! "Time-of-check Time-of-use (TOCTOU) Race Condition Leads to Broken | [post](https://x.com/InfoSecComm/status/1987452769129898159) |
| 2025-08-24 | @WebSecAcademy | learning | Learning Path: Race Conditions This learning path teaches you how to find and exploit timi | [post](https://x.com/WebSecAcademy/status/1959701518623359084) |
| 2025-08-18 | @ehsayaan | technique | I recently discovered a critical race condition vulnerability at a multi-million dollar in | [post](https://x.com/ehsayaan/status/1957427261164212382) |
| 2025-05-19 | @WebSecAcademy | learning | How to use a single use promo code more than once using Burp Suite! In this quick fire "Li | [post](https://x.com/WebSecAcademy/status/1924494595037028710) |
| 2024-07-13 | @atomiczsec | research | Day: 15 out of 15 Bugs: Race Condition via Single Packet Attack - High Tip: Go through | [post](https://x.com/atomiczsec/status/1812236567974740033) |
| 2024-04-23 | @irsdl | research | Since having research tools embedded in , I keep finding race conditi | [post](https://x.com/irsdl/status/1782728769968427195) |
| 2023-11-29 | @bugbounty0 | writeup | Race condition techniques Bypassing a Creation Limit on ([write-up](https://medium.com/@soyelmago/bypassing-a-creation-limit-on-free-accounts-a-race-condition-vulnerability-in-bug-bounty-program-33e69592d36a)) | [post](https://x.com/bugbounty0/status/1729883311278063708) |
| 2023-11-08 | @Jayesh25 | writeup | Question of the day: How to Identify & exploit race condition Issues? I've reported 30+ | [post](https://x.com/Jayesh25/status/1722354483290579425) |
| 2023-08-11 | @PortSwigger | technique | Introducing multiple new classes of web race condition, that go far beyond limit-overrun e | [post](https://x.com/PortSwigger/status/1689969994413588481) |
| 2023-08-10 | @Burp_Suite | technique | Unveiling the single-packet attack, a technique that abuses HTTP/2 to stop network jitter | [post](https://x.com/Burp_Suite/status/1689641245776478208) |
| 2023-08-10 | @WebSecAcademy | writeup | (non-English post; see source) ([write-up](https://portswigger.net/web-security/race-conditions?ps_source=twitter&ps_medium=social&ps_campaign=race-conditions)) | [post](https://x.com/WebSecAcademy/status/1689622721624219649) |
| 2022-09-12 | @SaraBadran18 | writeup | Account takeover, 2FA bypass, Rate-limiting bypass, Race condition & bounty 18000$ -- ([write-up](https://thezerohack.com/apple-vulnerability-bug-bounty)) | [post](https://x.com/SaraBadran18/status/1569261614569775106) |
| 2022-03-20 | @Mah3Sec | technique | 2FA Bypass Methods: Bypassing 2fa via brute force Bypassing 2fa Via OAuth Bypassing 2fa us | [post](https://x.com/Mah3Sec/status/1505359578493779968) |
| 2020-12-26 | @payloadartist | writeup | Nice writeup on race condition bugs: Practical Race Condition vulnerabilities in web appli | [post](https://x.com/payloadartist/status/1342891572145258498) |

## Techniques shared by tracked researchers

4 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@bountywriteups](../researchers/bountywriteups.md#race-conditions) (4)
