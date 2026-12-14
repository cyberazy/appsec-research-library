# Information disclosure and secrets

- **Research theme:** Authentication, authorization and logic
- **Scope:** Leaked credentials, debug endpoints and sensitive data exposure.
- **Entries:** 6 (2021 to 2026); technique: 2, tool: 2, learning: 1, writeup: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- JS bundles/source maps, .git, .env, APKs, actuator/swagger, CI logs.

## Annotated entries

### How to leak the full Chrome version in practice

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-01-10 | **Type:** learning
- **Source:** https://blog.chain0x0.com/blog/chrome%E5%AE%9E%E6%88%98%E4%B8%AD%E5%A6%82%E4%BD%95%E6%B3%84%E9%9C%B2%E5%AE%8C%E6%95%B4%E7%89%88%E6%9C%AC%E5%8F%B7

The core trick is a high-entropy User-Agent Client Hints query that reveals the full Chrome version list hidden by UA reduction. Full annotation under [Browser and V8 internals](browser-v8-chrome.md).

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-06-04 | @viehgroup | technique | Hidden Debug Endpoint -> Sensitive Information Disclosure POC -> 1. Enumerated common path | [post](https://x.com/viehgroup/status/2062532370524512499) |
| 2025-02-13 | @aryan351985 | technique | Just earned a $100 bounty by exploiting an Algolia Admin API Key leak! Tip: Alway | [post](https://x.com/aryan351985/status/1890058468205429141) |
| 2024-08-23 | @arshadkazmi42 | tool | I earned $1,250 for my submission on Found api key using in publi | [post](https://x.com/arshadkazmi42/status/1827097362365366719) |
| 2022-04-06 | @Jhaddix | writeup | Ben does an awesome writeup of how leaked credentials make it to public repos an ([write-up](https://www.youtube.com/watch?v=gkKLV-r_OQI)) | [post](https://x.com/Jhaddix/status/1511823735052931076) |
| 2021-02-05 | @Virdoex_hunter | tool | Tip github dork : "" "servicename" able to get mailgun api key exploited and get smtp cred | [post](https://x.com/Virdoex_hunter/status/1357573163606044674) |

## Techniques shared by tracked researchers

11 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@aacle_](../researchers/aacle_.md#information-disclosure-and-secrets) (3), [@_godiego__](../researchers/_godiego__.md#information-disclosure-and-secrets) (2), [@_jensec](../researchers/_jensec.md#information-disclosure-and-secrets) (1), [@d00xing](../researchers/d00xing.md#information-disclosure-and-secrets) (1), [@hacker_](../researchers/hacker_.md#information-disclosure-and-secrets) (1), [@lostsec_](../researchers/lostsec_.md#information-disclosure-and-secrets) (1), [@m0chan98](../researchers/m0chan98.md#information-disclosure-and-secrets) (1), [@mdp_sec](../researchers/mdp_sec.md#information-disclosure-and-secrets) (1)
