# File upload

- **Research theme:** Server-side injection and input handling
- **Scope:** Upload-validation bypasses leading to stored XSS, RCE or content spoofing.
- **Entries:** 23 (2022 to 2026); technique: 11, tool: 7, writeup: 4, research: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Content-Type/extension double, magic bytes, SVG/polyglot, path traversal in filename.
- If overwrite is blocked, list "files that often do not exist yet" (per-user crontabs, new unit files, new SSH keys) rather than only well-known existing files.
- Hex-dump uploaded cron files for CR vs LF.
- Do not spend long on Fastjson if the app only binds JSON to concrete DTOs; look for a true Object / type-name sink first.
- Read LandGrey's writeups before reinventing Spring upload-to-RCE tricks.

## Annotated entries

### Two RCE methods when a Spring Boot file upload cannot overwrite files

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/Spring%20Boot%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E4%B8%8D%E8%83%BD%E8%A6%86%E7%9B%96%E7%9A%84%E4%B8%A4%E7%A7%8DRCE%E6%96%B9%E6%B3%95

During an audit he found an arbitrary file write that refused to overwrite existing files (if the path existed, the app appended `(1)` to the name). Fastjson appeared twice in the POM; the higher version (1.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-09-13 | @NitinGavhane_ | tool | PENETRATION TESTING ┃ ┣ Information Disclosure ┃ ┣ Sensitive Data Exposure ┃ ┣ Deb | [post](https://x.com/NitinGavhane_/status/2099234891846300013) |
| 2026-06-02 | @wtf_yodhha | writeup | A complete Web Application Bug Bounty Methodology — 59 pages, 20 chapters, real technique | [post](https://x.com/wtf_yodhha/status/2061666025729593522) |
| 2026-05-26 | @rootxvishal | technique | Day 13 / 30 — FILE UPLOAD BYPASS CHECKLIST Layered defenses fail in layered ways. Push eve | [post](https://x.com/rootxvishal/status/2059245703923392660) |
| 2026-03-08 | @NullSecurityX | tool | File Upload Bypass via Double Extension + MIME Sniffing 1⃣ Upload: shell.php.jpg 2⃣ Serv | [post](https://x.com/NullSecurityX/status/2030522069314588864) |
| 2026-01-19 | @4osp3l | writeup | An interesting file upload bypass i discovered while testing an external bug bounty progra | [post](https://x.com/4osp3l/status/2013194267779383359) |
| 2026-01-13 | @TheMsterDoctor1 | tool | Advanced SSRF via PDF Exploitation Goal Exploit a file upload feature to trigger blind SSR | [post](https://x.com/TheMsterDoctor1/status/2010943238929080747) |
| 2026-01-11 | @NullSecurityX | technique | File upload vulnerability — Content-Disposition: filename is processed without validation, | [post](https://x.com/NullSecurityX/status/2010265416522711081) |
| 2025-10-11 | @NullSecurityX | tool | Unrestricted file-upload bypass: if a server trusts only Content-Type/extension, attackers | [post](https://x.com/NullSecurityX/status/1976904625161990638) |
| 2025-09-20 | @viehgroup | technique | Critical: File upload vulnerability - Content-Disposition: filename is processed withou | [post](https://x.com/viehgroup/status/1969278423982916025) |
| 2025-09-19 | @NullSecurityX | technique | Critical: File upload vulnerability — Content-Disposition: filename is processed withou | [post](https://x.com/NullSecurityX/status/1969069356853125361) |
| 2025-07-24 | @ctbbpodcast | research | HackerNotes TLDR for episode 131! — ►⠀V1 Instance metadata Service Protections Bypass: An ([write-up](https://blog.criticalthinkingpodcast.io/p/hackernotes-ep-131-sl-cyber-writeups-metastrategy-orphaned-github-commits)) | [post](https://x.com/ctbbpodcast/status/1948376079573627382) |
| 2025-07-14 | @NullSecurityX | tool | File Upload Bypass via Double Extension + MIME Sniffing 1⃣ Upload: shell.php.jpg 2⃣ Se | [post](https://x.com/NullSecurityX/status/1944712580020281542) |
| 2025-06-13 | @NullSecurityX | tool | File Upload Bypass → RCE / XSS 1⃣ App checks extension: .jpg, .png 2⃣ Attacker uploads | [post](https://x.com/NullSecurityX/status/1933410275622809765) |
| 2025-04-09 | @TheMsterDoctor1 | tool | Advanced SSRF via PDF Exploitation Goal Exploit a file upload feature to trigger blind SSR | [post](https://x.com/TheMsterDoctor1/status/1909830826998874227) |
| 2025-03-07 | @SMHTahsin33 | technique | I was rewarded with $$$ for Stored XSS via Unrestricted File Upload Bypass. 1. Scanned | [post](https://x.com/SMHTahsin33/status/1898093873643372860) |
| 2024-09-02 | @chux13786509 | writeup | I started a code review on a web app using semgrep, and it found 56 findings - SQLi, SSRF | [post](https://x.com/chux13786509/status/1830627682578551078) |
| 2024-04-03 | @firfox20 | technique | (non-English post; see source) | [post](https://x.com/firfox20/status/1775316144137679154) |
| 2024-03-29 | @stealthybugs | technique | Neat trick for SVG file upload exploits. Add a foreignObject tag and include almost any wo | [post](https://x.com/stealthybugs/status/1773632881186967824) |
| 2024-03-28 | @SaraBadran18 | technique | $7000 Bounty on a Single Web Application. (RCE, Unrestricted file upload, Stored XSS, Re | [post](https://x.com/SaraBadran18/status/1773478352885563765) |
| 2024-01-02 | @cybernetic_res | technique | If you find a file upload function for an img, try introducing an image with XSS in the fi | [post](https://x.com/cybernetic_res/status/1742100918429011982) |
| 2023-05-03 | @0x_rood | writeup | guys i found file upload, already bypass extension with .php 2 and get stored xss, but i w | [post](https://x.com/0x_rood/status/1653803823352168448) |
| 2022-08-29 | @Steiner254 | technique | If you find a file upload function for an image, try introducing | [post](https://x.com/Steiner254/status/1564118488175755267) |

## Techniques shared by tracked researchers

6 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@aacle_](../researchers/aacle_.md#file-upload) (4), [@_N0xi0us_](../researchers/_N0xi0us_.md#file-upload) (1), [@jaytezer](../researchers/jaytezer.md#file-upload) (1)
