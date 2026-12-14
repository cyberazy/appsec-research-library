# Server-side template injection

- **Research theme:** Server-side injection and input handling
- **Scope:** Template-engine injection leading to data exposure or code execution.
- **Entries:** 20 (2019 to 2026); technique: 15, writeup: 4, tool: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Polyglot {{7*7}}; identify engine; object-model gadgets (use pop() if indexing filtered).
- Fingerprint template engine; probe every reflected field (subjects, names, descriptions) with {{7*7}} / ${7*7} / <%=7*7%>.
- If indexing is filtered, use list.pop(n) to reach gadget classes.
- Prove impact by reading a non-sensitive file first; stay within scope.

## Annotated entries

### Did writeup on RCE with Flask Jinja Template Injection RT if you like

- **Author:** @0xMstar | **Date:** 2019-09-17 | **Type:** writeup
- **Source:** https://x.com/0xMstar/status/1173905156888358913
- **Linked write-up:** https://akshukatkar.medium.com/rce-with-flask-jinja-template-injection-ea5d0201b870?_branch_match_id=link-702450219933165442&_branch_referrer=H4sIAAAAAAAAA8soKSkottLXz8nMy9bLTU3JLM3VS87P1a%2BsCK0MTM7PN44CANIuLMsiAAAA

Did writeup on RCE with Flask Jinja Template Injection RT if you like

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-04-13 | @NullSecurityX | technique | Server Side Template injection {SSTI} {{ config.items() }} → leak Payload → Jinja/Django | [post](https://x.com/NullSecurityX/status/2043574958131945600) |
| 2025-12-04 | @viehgroup | writeup | Bug Bounty Tip / CSTI ≠ SSTI Found {{77}} → 49 Thought: SSTI → RCE Reality: Vue.js → | [post](https://x.com/viehgroup/status/1996472118389899500) |
| 2025-11-01 | @NullSecurityX | technique | SSTI-> Server Side Template injection {{ config.items() }} → leak Payload → Jinja/Django | [post](https://x.com/NullSecurityX/status/1984576845761646832) |
| 2025-08-17 | @NullSecurityX | technique | SSTI demo: {{ config.items() }} → leak Payload → Jinja/Django/… → unsanitized render → R | [post](https://x.com/NullSecurityX/status/1957119066583298064) |
| 2025-05-14 | @0x0SojalSec | technique | SSTI to RCE payload {{self.env.registerUndefinedFilterCallback("exec")}}{{self.env.ge | [post](https://x.com/0x0SojalSec/status/1922689743122243895) |
| 2025-05-13 | @4osp3l | writeup | OSWE Prep : Still on SSTI Did some white-box testing, in this case, accessing the code | [post](https://x.com/4osp3l/status/1922310334938751366) |
| 2025-05-09 | @0x0SojalSec | technique | SSTI to RCE payload | [post](https://x.com/0x0SojalSec/status/1920936338469105869) |
| 2025-04-18 | @insecrez | technique | Bug-Bounty Tip for new hunters Quick SSTI Fuzzing Payload curl -X GET "{{77}}" -H "User-A | [post](https://x.com/insecrez/status/1913329186711675233) |
| 2025-04-13 | @TheMsterDoctor1 | tool | From Upload to Shell: Advanced RCE Techniques via File Extensions, PHP Uploads, and SSTI E | [post](https://x.com/TheMsterDoctor1/status/1911294466935103618) |
| 2024-10-22 | @zapstiko | technique | SSTI (Server Side Template Injection) | [post](https://x.com/zapstiko/status/1848783220034425123) |
| 2024-02-11 | @Botami143 | technique | Bug Bounty Tip SSTI (Server Side Template Injection) Payload List | [post](https://x.com/Botami143/status/1756610924578807968) |
| 2022-08-04 | @Sagar__Sajeev | writeup | I just published a small writeup about Server Side Template Injection (SSTI) I recently re ([write-up](https://sagarsajeev.medium.com/server-side-template-injection-something-distinct-f0ac234e379)) | [post](https://x.com/Sagar__Sajeev/status/1555312261454970880) |
| 2022-07-26 | @Pethuraj | technique | bane - This is a python module that contains functions and classes which are used to test | [post](https://x.com/Pethuraj/status/1551992218629550086) |
| 2022-03-03 | @YogoshaOfficial | technique | HACKER TIP If you came across SSTI in a go application, it is worth trying the following | [post](https://x.com/YogoshaOfficial/status/1499452143559921672) |
| 2020-12-22 | @clintgibler | technique | Free two-hour workshop on server-side template injection (SSTI) by 6 labs | [post](https://x.com/clintgibler/status/1341451139200520198) |
| 2020-12-21 | @GoSecure_Inc | technique | Exploit Twig, Jinja2, Tornado, Velocity and Freemarker in this Template Injection Workshop | [post](https://x.com/GoSecure_Inc/status/1341058349434089479) |
| 2020-11-20 | @jae_hak99 | technique | If your username and last name fields are vulnerable to HTML inje | [post](https://x.com/jae_hak99/status/1329813594603626496) |
| 2020-04-12 | @SecGus | technique | RCE SSTI payload in Flask Jinja2 without using ".", calling init, class or bruteforcing of | [post](https://x.com/SecGus/status/1249445491710013450) |
| 2019-03-29 | @LooseSecurity | technique | Wow, this is a great payload for si | [post](https://x.com/LooseSecurity/status/1111431867553636352) |

## Techniques shared by tracked researchers

3 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@suslu7616](../researchers/suslu7616.md#server-side-template-injection) (3)
