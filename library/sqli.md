# SQL injection

- **Research theme:** Server-side injection and input handling
- **Scope:** Classic and blind SQL injection, WAF bypasses, second-order cases and tooling.
- **Entries:** 35 (2021 to 2026); technique: 24, writeup: 7, tool: 2, learning: 2

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Error/boolean/time-based; second-order; WAF tamper/encoding; JSON/NoSQL hybrids separately.
- Always pair a true and a false probe; one success is not a signature.
- Try both quoted string and unquoted numeric forms.
- If MySQL-style `'and'1` does nothing, try ClickHouse-style `'and 1='1`.
- Use PostgreSQL's stricter quoting as a fingerprint when double quotes or type errors appear.

## Annotated entries

### Is finance only races and IDOR?

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-04-11 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E9%87%91%E8%9E%8D%E8%A1%8C%E4%B8%9A%E5%8F%AA%E6%9C%89%E5%B9%B6%E5%8F%91%E5%92%8C%E8%B6%8A%E6%9D%83%EF%BC%9F

Includes a 2025 insurance-terms SQLi case that hid behind a 'static' legal page. Full annotation under [Reconnaissance and methodology](recon-methodology.md).

### SQL injection probing by dialect

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-09-12 | **Type:** learning
- **Source:** https://blog.chain0x0.com/blog/SQL%E6%B3%A8%E5%85%A5%E6%8E%A2%E6%B5%8B%E5%88%86%E6%9E%90

A short lab note on boolean probes that distinguish databases and injection contexts. Much of the evidence is in screenshots.

### PostgreSQL privilege-escalation notes

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-28 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/postgresql%E6%9D%83%E9%99%90%E6%8F%90%E5%8D%87%E6%80%BB%E7%BB%93

The notes are a post-SQLi (or leaked-credential) playbook: SECURITY DEFINER, search_path, and injection into definer functions. Full annotation under [RCE and command injection](rce-command-injection.md).

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-05 | @ethical_h4ck3r_ | tool | I built a vulnerability scanner extension for Burp Suite by It scans all http | [post](https://x.com/ethical_h4ck3r_/status/2118206569250775109) |
| 2026-09-27 | @bountywriteups | writeup | Bug Bounty Writeup • Why 90% of Bug Bounty Beginners Quit Before Their First Valid Repor | [post](https://x.com/bountywriteups/status/2104103901205328011) |
| 2026-09-27 | @NitinGavhane_ | technique | SQL Injection: The Bug That Still Pays in 2026 SQLi isn't dead. It's hiding behind APIs, f | [post](https://x.com/NitinGavhane_/status/2104212578708893729) |
| 2026-06-12 | @obscaries | tool | Advanced SQL Injection Cheatsheet is a solid reference for anyone testing modern web appli | [post](https://x.com/obscaries/status/2065255159513686383) |
| 2026-05-22 | @rootxvishal | technique | Day 9 / 30 — SQL INJECTION ARSENAL Tools: → sqlmap— → ghauri — → NoSQLMap — Time-based gol | [post](https://x.com/rootxvishal/status/2057697516570005713) |
| 2026-04-03 | @Anastasis_King | learning | SQL Injection — Complete Security Guide From detection and database fingerprinting to bl | [post](https://x.com/Anastasis_King/status/2040142891050303941) |
| 2026-02-18 | @theXSSrat | technique | Checklist for when you are bored ;-) SQL Injection (SQLi) Blind SQL Injection | [post](https://x.com/theXSSrat/status/2024152317834985626) |
| 2026-02-03 | @theXSSrat | technique | 100 web app explo- every bug bounty hunter should know Injection & Classic Server-Side F | [post](https://x.com/theXSSrat/status/2018719775753462219) |
| 2026-01-07 | @0x0smilex | technique | :Try ⏰Time-Based Blind SQLi. A semicolon allows you to stack a subquery: ; | [post](https://x.com/0x0smilex/status/2008895881890971891) |
| 2025-11-18 | @viehgroup | technique | If you find PHP 8.1.0-dev then try RCE & SQLi User-Agentt: zerodiumsleep(5); User-Agentt: | [post](https://x.com/viehgroup/status/1990623383604834773) |
| 2025-09-14 | @malekmesdour | writeup | If you want to learn how to bypass WAF to exploit a Boolean-based blind SQL injection manu | [post](https://x.com/malekmesdour/status/1967281937590149436) |
| 2025-07-09 | @wtf_yodhha | technique | Bug Bounty Tip: Cloudflare 403 Bypass for Time-Based Blind SQLi When your payload gets | [post](https://x.com/wtf_yodhha/status/1943003471365705909) |
| 2025-06-30 | @0x0smilex | technique | Time-Based sql injection ⏲, from , as always thanks for the Amazing | [post](https://x.com/0x0smilex/status/1939692945466122663) |
| 2025-03-07 | @theXSSrat | technique | Top 100 Web App Exploits Every Bug Bounty Hunter Should Know in 2025 1. Cross-Site S | [post](https://x.com/theXSSrat/status/1898097288200728934) |
| 2025-02-10 | @0xJin | technique | 3) DAILY BUG BOUNTY TIPS - Go on any website u want - search for this path /login - in | [post](https://x.com/0xJin/status/1888909353715163267) |
| 2025-01-27 | @viehgroup | technique | If you find PHP 8.1.0-dev then try RCE & SQLi User-Agentt: zerodiumsleep(5); User-Agentt: | [post](https://x.com/viehgroup/status/1883754291258954206) |
| 2025-01-26 | @Mr_Dark55 | technique | Bypass waf for SQL injection :) cloudflare command : sqlmap -u "" --dbs --batch --time-sec | [post](https://x.com/Mr_Dark55/status/1883327731938803749) |
| 2025-01-24 | @wtf_yodhha | technique | SQLi Time Based Payloads Join Telegram to Download | [post](https://x.com/wtf_yodhha/status/1882871431979217131) |
| 2024-12-30 | @Mr_Dark55 | technique | SQL injection bypassing Cloudflare When testing a site, you can bypass Cloudflare's SQL | [post](https://x.com/Mr_Dark55/status/1873728961018056903) |
| 2024-12-26 | @ved4vyasan | technique | SQL Injection Vulnerability Exploited!!! Ghauri is better than SQLMap. SQLMap failed t | [post](https://x.com/ved4vyasan/status/1872335279425823038) |
| 2024-11-18 | @Joyerz5 | technique | After a long time, Got it lovely It's my oxygen, without I can not breath! If I c | [post](https://x.com/Joyerz5/status/1858554329642528808) |
| 2024-10-13 | @slymn_clkrsln | technique | Double check "array-like" parameters(such as "param=value") especially for SQLi vulnerab | [post](https://x.com/slymn_clkrsln/status/1845485518718484604) |
| 2024-05-07 | @lostsec_ | technique | Blind SQLi WAF Bypass of | [post](https://x.com/lostsec_/status/1787728274141098217) |
| 2024-01-14 | @wtf_yodhha | writeup | (non-English post; see source) ([write-up](https://t.me/brutsecurity/100)) | [post](https://x.com/wtf_yodhha/status/1746602411463254171) |
| 2024-01-07 | @TheMsterDoctor1 | technique | Learn SQLi Query Fixing !!! 1. identify sqli vulnerability ' " \ 2. balance the query http | [post](https://x.com/TheMsterDoctor1/status/1744114481255653666) |
| 2023-12-31 | @wtf_yodhha | writeup | Secure coding practice checklist ([write-up](https://t.me/brutsecurity)) | [post](https://x.com/wtf_yodhha/status/1741370435609198711) |
| 2023-12-25 | @wtf_yodhha | writeup | Bug Hunter Handbook ([write-up](https://gowthams.gitbook.io/bughunter-handbook/list-of-vulnerabilities-bugs/recon-and-osint/recon)) | [post](https://x.com/wtf_yodhha/status/1739307156191818095) |
| 2023-12-23 | @WllGates | writeup | Server Side Request Forgery (SSRF) Tips Resources Tools Writeups Cheatsheets Payloa ([write-up](http://gowsundar.gitbook.io/book-of-bugbou)) | [post](https://x.com/WllGates/status/1738514859812159745) |
| 2023-12-17 | @wtf_yodhha | writeup | IDOR ATTACK METHOD Source ([write-up](https://file.io/bFq3ekX6I2jU)) | [post](https://x.com/wtf_yodhha/status/1736349370763919374) |
| 2023-06-21 | @bughuntar | technique | How to find SQL injection on the Registration page? Try SQL Injection in Email Address (us | [post](https://x.com/bughuntar/status/1671446073754419200) |
| 2021-10-15 | @CyCatz_Official | technique | Blind SQL Injection 1. What is a injection? 2. What types o | [post](https://x.com/CyCatz_Official/status/1448844254806097923) |
| 2021-07-30 | @bugbounty0 | technique | SQLI on a Bugcrowd Private Program | [post](https://x.com/bugbounty0/status/1421146628736446466) |

## Techniques shared by tracked researchers

42 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@GodfatherOrwa](../researchers/GodfatherOrwa.md#sql-injection) (9), [@hacker_](../researchers/hacker_.md#sql-injection) (7), [@lostsec_](../researchers/lostsec_.md#sql-injection) (7), [@suslu7616](../researchers/suslu7616.md#sql-injection) (5), [@a7mad__n1](../researchers/a7mad__n1.md#sql-injection) (4), [@bountywriteups](../researchers/bountywriteups.md#sql-injection) (2), [@infosec_au](../researchers/infosec_au.md#sql-injection) (2), [@mdp_sec](../researchers/mdp_sec.md#sql-injection) (2), [@_godiego__](../researchers/_godiego__.md#sql-injection) (1), [@d00xing](../researchers/d00xing.md#sql-injection) (1), [@ofjaaah](../researchers/ofjaaah.md#sql-injection) (1), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#sql-injection) (1)
