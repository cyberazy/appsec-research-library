# Business logic flaws

- **Research theme:** Authentication, authorization and logic
- **Scope:** Workflow, pricing and state-machine abuse that scanners do not find.
- **Entries:** 12 (2017 to 2026); technique: 6, writeup: 5, research: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Replay UI-hidden privileged API calls as low-priv roles; plan-gating at API; negative qty/coupon stacking.
- For every UI-hidden privileged action, replay the raw API call as a lower-privileged role.
- Test plan-gated features (free vs paid) at the API layer.
- Look for UI/back-end authz mismatches.

## Annotated entries

### “$1,500 Bounty: Business Logic Flaw in Project Secrets Management” by Abhi Sharma

- **Author:** @a13h1_ | **Date:** 2025-09-13 | **Type:** writeup
- **Source:** https://x.com/a13h1_/status/1966896478737363199
- **Linked write-up:** https://medium.com/@a13h1/1-500-bounty-business-logic-flaw-in-project-secrets-management-4b985175071e

“$1,500 Bounty: Business Logic Flaw in Project Secrets Management” by Abhi Sharma

### Exploiting a smart-contract bug

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-01-10 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E6%99%BA%E8%83%BD%E5%90%88%E7%BA%A6%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8

The bug is a missing authorization check on withdraw in a crowdfunding contract, not a compiler or VM issue. Full annotation under [Smart contract security](smart-contract.md).

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-12 | @x41ok | technique | a $3k business logic bug, and notice where it started: a newly added asset on a private pr | [post](https://x.com/x41ok/status/2120933589810663797) |
| 2026-10-30 | @intigriti | technique | Latest Bug Bytes is live! This month's issue is as usual packed with bug bounty tips: | [post](https://x.com/intigriti/status/2116275961972850884) |
| 2025-12-13 | @zabhack0r | writeup | Hey hunters Published my first bug bounty write-up! Account Takeover via Pass | [post](https://x.com/zabhack0r/status/1999794219410682116) |
| 2025-08-07 | @tsxninja200 | technique | One of the Best Underrated Bug : Business Logic Flaw I guarantee after reading this your a | [post](https://x.com/tsxninja200/status/1953364254284820642) |
| 2025-06-01 | @pent0ss | writeup | (non-English post; see source) ([write-up](https://medium.com/@pent0ss/business-logic-bug-enforce-victim-to-accept-the-invitation-3e7811978ad0)) | [post](https://x.com/pent0ss/status/1929133315887333741) |
| 2025-04-19 | @bountywriteups | technique | Business Logic Flaw worth $1250 | [post](https://x.com/bountywriteups/status/1913534982376882419) |
| 2025-04-12 | @darkshadow2bd | technique | Find a Business Logic Bug Exploit steps: 1. Register a new account (note the username) 2. | [post](https://x.com/darkshadow2bd/status/1910940215998591326) |
| 2024-09-19 | @mihad0x1 | writeup | An excellent write-up on business logic vulnerabilities. 1 Program 4 Logic Flaw | [post](https://x.com/mihad0x1/status/1836684792253100340) |
| 2018-10-22 | @japzdivino | writeup | Private Invites All You Can! Another throwback, here is the medium writeup/publication for ([write-up](https://blog.bugbountyhunter.xyz/harvesting-all-private-invites-using-leave-program-fast-tracked-invitation-and-security-email-a01c8b3ce76f)) | [post](https://x.com/japzdivino/status/1054318738349076480) |
| 2017-09-02 | @securinti | research | Bug bounty tip: check the target company's SlideShare account! Slides often include busine | [post](https://x.com/securinti/status/903927417349263360) |

## Techniques shared by tracked researchers

10 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@a7mad__n1](../researchers/a7mad__n1.md#business-logic-flaws) (5), [@_jensec](../researchers/_jensec.md#business-logic-flaws) (1), [@bountywriteups](../researchers/bountywriteups.md#business-logic-flaws) (1), [@mdp_sec](../researchers/mdp_sec.md#business-logic-flaws) (1), [@Paaastha](../researchers/Paaastha.md#business-logic-flaws) (1), [@suslu7616](../researchers/suslu7616.md#business-logic-flaws) (1)
