# Subdomain takeover

- **Research theme:** Protocol, infrastructure and network-edge security
- **Scope:** Dangling DNS records and unclaimed cloud resources.
- **Entries:** 11 (2022 to 2026); writeup: 7, technique: 2, tool: 2

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Dangling CNAME to unclaimed SaaS; fingerprint and claim.

## Annotated entries

### Object-bucket pre-takeover

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E5%AD%98%E5%82%A8%E6%A1%B6%E9%A2%84%E6%8E%A5%E7%AE%A1

Predictable auto-provisioned bucket names are claimed first, in the same spirit as dangling-name takeovers (Aqua 'Bucket Monopoly'). Full annotation under [Cloud misconfiguration](cloud-misconfig.md).

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-05-28 | @rootxvishal | writeup | Day 15 / 30 — SUBDOMAIN TAKEOVER — 30-SECOND BOUNTIES Run takeover checks on every recon. ([write-up](https://github.com/haccer/subjack)) | [post](https://x.com/rootxvishal/status/2059967092368294283) |
| 2026-05-24 | @theXSSrat | writeup | Subdomain takeover: a $500–$5k bug most hunters walk right past. A company points at Herok ([write-up](http://blog.company.com)) | [post](https://x.com/theXSSrat/status/2058444642136301854) |
| 2026-03-16 | @impratikdabhi | writeup | Subdomain Takeover Recon • Look for dangling CNAME records • Check services like AWS S3, | [post](https://x.com/impratikdabhi/status/2033553410918879458) |
| 2025-04-18 | @insecrez | writeup | Bug-Bounty Tip for new hunters Use subfinder + dnsx to detect potential subdomain takeover ([write-up](https://www.target.com/)) | [post](https://x.com/insecrez/status/1913172929480712373) |
| 2025-02-19 | @4osp3l | writeup | How to Find Subdomain Takeover in Bug Hunting Subdomain takeover is a critical security vu ([write-up](https://medium.com/@vipulsonule71/how-to-find-subdomain-takeover-in-bug-hunting-863b39a68755)) | [post](https://x.com/4osp3l/status/1892182078080360487) |
| 2025-01-27 | @Akh0x0 | technique | I Love Subdomain takeover . In January i submitted 10+ valid(triaged) subdomain takeover . | [post](https://x.com/Akh0x0/status/1883768995280810298) |
| 2025-01-03 | @bountywriteups | tool | Subdosec Subdosec is not just a fast and accurate subdomain takeover scanner with no false | [post](https://x.com/bountywriteups/status/1875220426143756365) |
| 2023-10-05 | @0x0SojalSec | tool | Subdomain Takeover Tip To discover domains deployed on Github for subdomain Takeover, foll | [post](https://x.com/0x0SojalSec/status/1710015357979877391) |
| 2022-11-23 | @Dinosn | writeup | Fastly Subdomain Takeover $2000 - Bug Bounty Writeup ([write-up](https://infosecwriteups.com/fastly-subdomain-takeover-2000-217bb180730f?source=rss----7b722bfd1b8d---4)) | [post](https://x.com/Dinosn/status/1595300455826980864) |
| 2022-09-23 | @gokulapap | writeup | Happy securing this program 7th time ! + Severity : P4 + Bug : Subdomain Takeover + | [post](https://x.com/gokulapap/status/1573332747225268226) |

## Techniques shared by tracked researchers

18 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@m0chan98](../researchers/m0chan98.md#subdomain-takeover) (4), [@_godiego__](../researchers/_godiego__.md#subdomain-takeover) (3), [@d00xing](../researchers/d00xing.md#subdomain-takeover) (3), [@_jensec](../researchers/_jensec.md#subdomain-takeover) (1), [@a7mad__n1](../researchers/a7mad__n1.md#subdomain-takeover) (1), [@bountywriteups](../researchers/bountywriteups.md#subdomain-takeover) (1), [@deb_security](../researchers/deb_security.md#subdomain-takeover) (1), [@hacker_](../researchers/hacker_.md#subdomain-takeover) (1), [@n1m0_](../researchers/n1m0_.md#subdomain-takeover) (1), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#subdomain-takeover) (1), [@zonduu1](../researchers/zonduu1.md#subdomain-takeover) (1)
