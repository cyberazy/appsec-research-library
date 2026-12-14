# Cloud misconfiguration

- **Research theme:** Protocol, infrastructure and network-edge security
- **Scope:** Exposed buckets, IAM mistakes and cloud-metadata exposure.
- **Entries:** 9 (2019 to 2026); writeup: 4, technique: 3, learning: 1, research: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Public buckets, permissive IAM, metadata SSRF, exposed firebase.
- When a SaaS "auto-creates a bucket," write down the naming template and try to reserve it from a second account first.
- Enumerate user ids, project ids, and region strings in the template.
- Exercise every feature that might store objects (avatars, datasets, exports), not only the onboarding path.
- Spell out data types you can read or overwrite; triage may dismiss "just my bucket" until you show another tenant's data.
- If you can see a Postgres reconnect, capture credentials rather than only brute-forcing defaults.
- After a DB shell, check sudo and whether the workload is a container.
- For procfs escapes, compute `upperdir` from `mountinfo` instead of assuming a stock Docker path; keep the crash-handler script short.

## Annotated entries

### Contain Me If You Can (Cloud Security Championship challenge 2) writeup

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-02-01 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/Contain%20Me%20If%20You%20Can%28cloudsecuritychampionship%20challenge%202%29%20writeup

Writeup of a cloud CTF: from a foothold, reach an internal PostgreSQL, get a shell on another container, then escape to the host with a kernel crash-handler path and take the flag. He also points to a Medium writeup by Daniel Dias.

### Cloud metadata in China, in practice

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-30 | **Type:** learning
- **Source:** https://blog.chain0x0.com/blog/%E5%9B%BD%E5%86%85%E5%85%83%E6%95%B0%E6%8D%AE%E5%AE%9E%E8%B7%B5

The note is about Tencent Cloud metadata/CAM instance-role credentials reachable via SSRF. Full annotation under [Server-side request forgery](ssrf.md).

### minio RCE reproduction pitfalls

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/minio%20rce%E5%A4%8D%E7%8E%B0%E8%B8%A9%E5%9D%91

The gotcha is an empty MINIO_UPDATE_MINISIGN_PUBKEY on an old MinIO image, which is a lab/config issue around the update path. Full annotation under [RCE and command injection](rce-command-injection.md).

### Object-bucket pre-takeover

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** research
- **Source:** https://blog.chain0x0.com/blog/%E5%AD%98%E5%82%A8%E6%A1%B6%E9%A2%84%E6%8E%A5%E7%AE%A1

After reading Aqua Security's "Bucket Monopoly" research (shadow AWS resources whose names are predictable), the author tried the same idea on a cloud platform he was already testing. Enabling an AI service auto-creates a bucket `auto-{userId}-cn-beijing-default`.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-19 | @techyoutbe | technique | I asked a Senior Cloud Security Engineer with 7 years of experience one question. "Can an | [post](https://x.com/techyoutbe/status/2123479446770610643) |
| 2026-04-01 | @cyber_razz | writeup | Most people think breaches happen because of “advanced hackers.” They don’t. They happen b | [post](https://x.com/cyber_razz/status/2039291651986768353) |
| 2024-09-02 | @0xharshleen | writeup | (non-English post; see source) ([write-up](https://www.cloudflare.com/learning/cloud/what-is-the-cloud/)) | [post](https://x.com/0xharshleen/status/1830592410763641202) |
| 2022-01-17 | @omespino | writeup | Private Bug Bounty: Firebase database exposed by misconfiguration – $2,000 USD A ([write-up](https://omespino.com/write-up-private-bug-bounty-firebase-database-exposed-by-misconfiguration-2000-usd/)) | [post](https://x.com/omespino/status/1483127816317116417) |
| 2019-01-12 | @10Harshjoshi | technique | How to know the name of inside-site s3 bucket just put %c0 into url bounty Tip | [post](https://x.com/10Harshjoshi/status/1084051087059865600) |

## Techniques shared by tracked researchers

9 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@d00xing](../researchers/d00xing.md#cloud-misconfiguration) (3), [@hacker_](../researchers/hacker_.md#cloud-misconfiguration) (2), [@05__Yash](../researchers/05__Yash.md#cloud-misconfiguration) (1), [@_godiego__](../researchers/_godiego__.md#cloud-misconfiguration) (1), [@_jensec](../researchers/_jensec.md#cloud-misconfiguration) (1), [@ofjaaah](../researchers/ofjaaah.md#cloud-misconfiguration) (1)
