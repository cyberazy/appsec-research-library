# XML external entities (XXE)

- **Research theme:** Server-side injection and input handling
- **Scope:** XML parser abuse for file read, SSRF and out-of-band exfiltration.
- **Entries:** 10 (2018 to 2026); technique: 5, writeup: 3, tool: 1, learning: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- XML/SVG/DOCX/XLSX upload; external + parameter entities; OOB/blind exfil.
- If a Java XXE payload never hits HTTP/DNS, try FTP out-of-band and a path-based wrapper rather than giving up.
- Test with a controlled lab parser first (java-sec-code or similar) before assuming production outbound filters.
- Record that newer JDKs tightened XML and FTP behavior; confirm the runtime.

## Annotated entries

### Java XXE: exfiltrating content via an FTP path

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-07-16 | **Type:** tool
- **Source:** https://blog.chain0x0.com/blog/java%20xxe%E4%BD%BF%E7%94%A8ftp%E8%B7%AF%E5%BE%84%E4%BD%9C%E4%B8%BA%E5%86%85%E5%AE%B9%E5%A4%96%E5%B8%A6

A lab note on blind XXE when a Java service parses an uploaded xlsx. A normal external-DTD / HTTP out-of-band payload (PortSwigger-style) never hit DNS: Java's HTTP and FTP exfil channels have different restrictions (he cites Kylingit's article on the two Java XXE transport modes).

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-04 | @yogsec | technique | Bug Bounty Tip: XML External Entity via Payload Fuzzing Look for: XML uploads, SOAP APIs, | [post](https://x.com/yogsec/status/2117885791187996914) |
| 2025-04-25 | @theXSSrat | technique | 100 Web App Exploits Every Bug Bounty Hunter Should Know SQL Injection (SQLi) Cross-Site S | [post](https://x.com/theXSSrat/status/1915733569395151249) |
| 2025-01-06 | @viehgroup | technique | Bug Bounty Tip : XML External Entity(XXE) 1.Go to the file upload functionality in the app | [post](https://x.com/viehgroup/status/1876184290997981672) |
| 2023-06-23 | @irsdl | learning | 1/ Last month, I dived into a bug bounty, taking on the challenge of bypassing a Web Appli | [post](https://x.com/irsdl/status/1672348385246846977) |
| 2023-05-04 | @theXSSrat | technique | 97 exploits for web app hackers SQL Injection (SQLi) Cross-site Scripting (XSS) Cross-site | [post](https://x.com/theXSSrat/status/1654205317641564160) |
| 2022-07-24 | @teemz0x | writeup | This Blog cover about, - SQLi, - XSS, - CSRF, - RCE, - IDOR, - XXE, - SSRF, - CSV Inje., - ([write-up](https://infosecsanyam.medium.com/web-application-security-bug-bounty-methodology-reconnaissance-vulnerabilities-reporting-635073cddcf2)) | [post](https://x.com/teemz0x/status/1551355547974356995) |
| 2020-05-12 | @rapiddns | writeup | 6000+ hackerone disclosed reports ([write-up](https://docs.google.com/spreadsheets/d/1mfj6InLiXaKvemRimH1wowP4UTe_HExemGajId_JRD8/edit#gid=408095150)) | [post](https://x.com/rapiddns/status/1260023285443473415) |
| 2019-08-03 | @_r_netsec | writeup | Introduction to XML External Entity (XXE) vulnerabilities in WebGoat 8 Writeup | [post](https://x.com/_r_netsec/status/1157768880342781952) |
| 2018-12-10 | @payloadartist | technique | A Handy reference on: - Recon - SQLi - XXE (OOB) - , generic payl | [post](https://x.com/payloadartist/status/1072006144699158529) |

## Techniques shared by tracked researchers

7 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@infosec_au](../researchers/infosec_au.md#xml-external-entities-xxe) (4), [@hacker_](../researchers/hacker_.md#xml-external-entities-xxe) (2), [@aacle_](../researchers/aacle_.md#xml-external-entities-xxe) (1)
