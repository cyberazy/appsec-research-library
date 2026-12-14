# @hacker_

- **Public profile:** [https://x.com/hacker_](https://x.com/hacker_)
- **Focus areas:** SSRF tip thread, cable JSESSIONID, render-to-AWS, gau/subjs, Collaborator/oastify
- **Items indexed:** 39 (writeup: 23, technique: 10, tool: 6), dated 2016-12-16 to 2026-04-08
- **Public posts reviewed at collection:** 559
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (9), [SQL injection](#sql-injection) (7), [Server-side request forgery](#server-side-request-forgery) (5), [Cross-site scripting](#cross-site-scripting) (4), [RCE and command injection](#rce-and-command-injection) (3), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (2), [Cloud misconfiguration](#cloud-misconfiguration) (2), [XML external entities (XXE)](#xml-external-entities-xxe) (2), [IDOR / BOLA](#idor--bola) (1), [GraphQL and API security](#graphql-and-api-security) (1), [Subdomain takeover](#subdomain-takeover) (1), [Information disclosure and secrets](#information-disclosure-and-secrets) (1), [LFI and path traversal](#lfi-and-path-traversal) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **2026 Apache httpd commit** (2026-04-08, writeup) [source](https://x.com/hacker_/status/2041698657880121630) | [link 1](https://github.com/apache/httpd/commit/3ad6cba4b484b166fd3b1c6272e383052bc95624)
- **Burp Collaborator and egress filters** (2024-03-13, technique) [source](https://x.com/hacker_/status/1767742586490401042) | [link 1](http://oastify.com)
- **Target-based wordlists with gau and unfurl** (2022-01-12, technique) [source](https://x.com/hacker_/status/1481297944510877707) | [link 1](https://github.com/lc/gau) | [link 2](https://github.com/tomnomnom/unfurl) | [link 3](https://x.com/hacker_/status/1481298207141474309)
- **Internal-looking domains on the public internet** (2021-09-18, technique) [source](https://x.com/hacker_/status/1439243212288405505) | [link 1](https://x.com/hacker_/status/1439244049689554948) | [link 2](https://www.whoxy.com/) | [link 3](https://x.com/hacker_/status/1766329662278377805)
- **One last dirsearch pass** (2019-02-18, technique) [source](https://x.com/hacker_/status/1097396748560093186) | [link 1](https://x.com/hacker_/status/1284581991862730755)
- **(27 September 2018): evaluate Content Security Policies. github.com/lc/cspparse** (2018-09-26, tool) [source](https://x.com/hacker_/status/1044986318600712193) | [link 1](https://github.com/lc/cspparse)
- **ARIN one-liner for IP ranges** (2017-07-13, technique) [source](https://x.com/hacker_/status/885355229310595072) | [link 1](http://whois.arin.net)
- **First CVE he was part of, CVE-2017-7577. The expanded link is a Packet Storm advisory o…** (2017-04-13, writeup) [source](https://x.com/hacker_/status/852359672107589632) | [link 1](https://packetstormsecurity.com/files/142131/XiongMai-uc-http-1.0.0-Local-File-Inclusion-Directory-Traversal.html)
- **Triple URL-encoding past a WAF** (2016-12-16, technique) [source](https://x.com/hacker_/status/809857786305716224)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **SQL injection write-up that also links an ASUS ROG host. sxcurity.pro post** (2017-11-30, writeup) [source](https://x.com/hacker_/status/936288290784858113) | [link 1](http://www.sxcurity.pro/2017/11/30/asus-sqli/)
- **Pulse Connect Secure (enterprise SSL VPN) — multiple XSS and CSRF leading to command in…** (2017-07-10, writeup) [source](https://x.com/hacker_/status/884556905145937921) | [link 1](https://sxcurity.github.io/Multiple%20XSS%20and%20CSRF%20in%20Pulse%20Connect%20Secure%20v8.3R1.pdf)
- **Stored XSS in Bandcamp. sxcurity.pro post** (2017-07-04, writeup) [source](https://x.com/hacker_/status/882172805906915330) | [link 1](http://www.sxcurity.pro/bandcamp-stored-xss.html)
- **Reflected and stored XSS in Invision Power Board. sxcurity.pro post. Follow-up CVEs CVE…** (2017-05-11, writeup) [source](https://x.com/hacker_/status/862543842301575169) | [link 1](http://www.sxcurity.pro/xss-in-ipb.html) | [link 2](https://x.com/hacker_/status/862718297946464256)
- **“How I could've pwned AT&T with RCE & affected over 147 million customers.” sxcurity.pr…** (2017-04-05, writeup) [source](https://x.com/hacker_/status/849669131301523457) | [link 1](http://www.sxcurity.pro/rce-in-att.html)
- **XSS write-up that also mentions AOL Mail. sxcurity.pro post** (2017-02-08, writeup) [source](https://x.com/hacker_/status/829345956009095168) | [link 1](http://www.sxcurity.pro/aol-mail-xss.html)
- **“Leveraging LFI to RCE using zip://.” sxcurity.pro post** (2017-01-29, writeup) [source](https://x.com/hacker_/status/825800073367937024) | [link 1](http://www.sxcurity.pro/lfi-2-rce-zip.html)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Disclosed “Phone Call to XXE via Interactive Voice Response” on HackerOne Hacktivity. S…** (2018-08-15, writeup) [source](https://x.com/hacker_/status/1029542834272120832) | [link 1](https://hackerone.com/reports/395296)
- **“Advanced CORS Exploitation Techniques.” hacking.us.com/blog/advanced-cors-techniques** (2018-06-16, writeup) [source](https://x.com/hacker_/status/1008086082095927296) | [link 1](https://hacking.us.com/blog/advanced-cors-techniques/)
- **“Chaining Bugs to Steal Yahoo Contacts!” sxcurity.pro post** (2018-01-11, writeup) [source](https://x.com/hacker_/status/951527150628327425) | [link 1](http://www.sxcurity.pro/2018/01/11/chaining-yahoo-bugs/)
- **“Hacking the Hackers: Leveraging an SSRF in HackerTarget.” sxcurity.pro post** (2017-12-19, writeup) [source](https://x.com/hacker_/status/942916873250799617) | [link 1](http://www.sxcurity.pro/2017/12/17/hackertarget/)
- **“Tricky CORS bypass in Yahoo!” The first expanded URL was  the API also unwound it to p…** (2017-11-28, writeup) [source](https://x.com/hacker_/status/935326105891991552) | [link 1](http://www.sxcurity.pro/2017/11/27/tricky-CORS/) | [link 2](https://www.provensecurity.co/)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **JavaScript analysis with WeaselJS and Cursor** (2023-08-23, technique) [source](https://x.com/hacker_/status/1694372499721703769) | [link 1](https://x.com/hacker_/status/1694385504295289098) | [link 2](https://x.com/hacker_/status/1767397779733713182) | [link 3](https://cursor.sh/)
- **Advertising API taken down with Host: localhost** (2022-04-01, writeup): [Root, 1 April 2022](https://x.com/hacker_/status/1509986966384877569) [source](https://x.com/hacker_/status/1509986966384877569) | [link 1](https://api.example.com/rest/) | [link 2](https://x.com/hacker_/status/1509986968565866512) | [link 3](https://x.com/hacker_/status/1509986971837505547)
- **Gau (getallurls)** (2019-11-06, tool) [source](https://x.com/hacker_/status/1192127358787997701) | [link 1](https://github.com/lc/hacks/tree/master/getallurls) | [link 2](https://github.com/lc/gau) | [link 3](https://x.com/hacker_/status/1254136712885727232)
- **Subjs** (2019-02-04, tool) [source](https://x.com/hacker_/status/1092518392823721984) | [link 1](https://github.com/lc/subjs) | [link 2](https://x.com/hacker_/status/1256997882315636736)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **Citrix ADC/Netscaler RCE, CVE-2019-19781 (photo in the tweet is not transcribed)** (2020-01-10, writeup) [source](https://x.com/hacker_/status/1215666087234281472)
- **Exposed Jenkins to RCE on eight Adobe Experience Manager instances, plus a tool called…** (2019-09-04, writeup) [source](https://x.com/hacker_/status/1169338598862262273) | [link 1](https://www.corben.io/jenkins-to-full-pwnage/)
- **Analysis of an Atlassian Crowd RCE, CVE-2019-11580. corben.io/atlassian-crowd-rce** (2019-07-14, writeup) [source](https://x.com/hacker_/status/1150516924490637314) | [link 1](https://www.corben.io/atlassian-crowd-rce/)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Phone-company call logs (old JSP + subscriberId)** (2022-11-25, writeup): [Root, 25 November 2022](https://x.com/hacker_/status/1596014093302788096) [source](https://x.com/hacker_/status/1596014093302788096) | [link 1](https://x.com/hacker_/status/1596014095827800064) | [link 2](https://x.com/hacker_/status/1596014098289811456) | [link 3](https://x.com/hacker_/status/1596014100747673606)
- **Admin on two trans-Atlantic cables (JSESSIONID without login)** (2022-04-08, writeup): [Pinned root, 9 April 2022](https://x.com/hacker_/status/1512552850831851531) [source](https://x.com/hacker_/status/1512552850831851531) | [link 1](https://x.com/hacker_/status/1512552852790595584) | [link 2](https://x.com/hacker_/status/1512552854170574852) | [link 3](https://x.com/hacker_/status/1512552855680466952)

## Cloud misconfiguration

Library page: [Cloud misconfiguration](../library/cloud-misconfig.md)

- **Gaming company: /render in a headless Chrome to AWS keys** (2022-09-29, writeup): [Root, 29 September 2022](https://x.com/hacker_/status/1575466233784258560) [source](https://x.com/hacker_/status/1575466233784258560) | [link 1](https://x.com/hacker_/status/1575466236426670080) | [link 2](https://x.com/hacker_/status/1575466239052218369) | [link 3](https://x.com/hacker_/status/1575466241669492736)
- **(14 April 2019): brute-force nameservers when working with subdomain delegations to AWS…** (2019-04-14, tool) [source](https://x.com/hacker_/status/1117220707707052033) | [link 1](https://github.com/lc/brute53/)

## XML external entities (XXE)

Library page: [XML external entities (XXE)](../library/xxe.md)

- **XSS to XXE in Prince versions 10 and below, CVE-2018-19858. hacking.us.com/blog/XSS-to-…** (2018-12-05, writeup) [source](https://x.com/hacker_/status/1070412561647108096) | [link 1](https://hacking.us.com/blog/XSS-to-XXE-in-Prince/)
- **(24 December 2017): an FTP-server emulator to help with file-read / OOB issues, also po…** (2017-12-24, tool) [source](https://x.com/hacker_/status/944816927905521664) | [link 1](http://xxe.sh) | [link 2](https://github.com/lc/230-OOB)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Simple IDOR and parameter-tampering scenarios** (2022-03-29, technique) [source](https://x.com/hacker_/status/1508821757507084290) | [link 1](https://x.com/hacker_/status/1508821890315522050) | [link 2](https://x.com/hacker_/status/1508822001988915200) | [link 3](https://x.com/hacker_/status/1508822127633661953)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **Do not filter directory brute-force only on status code** (2024-03-08, technique) [source](https://x.com/hacker_/status/1765952908938412059)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **CloudFront takeovers and leftover origins** (2018-07-12, technique) [source](https://x.com/hacker_/status/1017419456384036864)

## Information disclosure and secrets

Library page: [Information disclosure and secrets](../library/info-disclosure-secrets.md)

- **Secretz (Travis CI)** (2019-07-12, tool) [source](https://x.com/hacker_/status/1149730502951231491) | [link 1](https://github.com/lc/secretz)

## LFI and path traversal

Library page: [LFI and path traversal](../library/lfi-path-traversal.md)

- **(1) path traversal to the vpns folder and in NSC_HEADER, plus a write of a malicious bo…** (2020-01-11, writeup) [source](https://x.com/hacker_/status/1215791026817982464) | [link 1](http://newbm.pl)
