# LFI and path traversal

- **Research theme:** Server-side injection and input handling
- **Scope:** File inclusion and directory traversal, including normalization and encoding tricks.
- **Entries:** 9 (2021 to 2026); technique: 4, writeup: 4, tool: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- ../ encodings, wrappers (php://), absolute paths, nginx misroute.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-10-24 | @Bug_Breakdown | technique | Earning $5,000 just by changing a single header parameter in a JSON Web Token? Here is h | [post](https://x.com/Bug_Breakdown/status/2114057419546644723) |
| 2025-05-24 | @WebSecAcademy | technique | Directory traversal lets you read ANY file on a web server! In this video, you’ll learn ho | [post](https://x.com/WebSecAcademy/status/1926289336602915298) |
| 2025-03-12 | @payloadartist | tool | Cool unauth SQLi to RCE chain in an open source asset management software XML Injection to | [post](https://x.com/payloadartist/status/1899929917892300969) |
| 2025-01-10 | @AzakaSekai_ | writeup | Windows ANSI/Unicode encoding strikes again, leading to Cuckoo LFI + RCE chain, command in ([write-up](https://worst.fit/)) | [post](https://x.com/AzakaSekai_/status/1877599866005721296) |
| 2024-11-17 | @Commanak46 | technique | Directory Traversal and LFI worth $400 Link: | [post](https://x.com/Commanak46/status/1857993781728981183) |
| 2024-02-13 | @cybernetic_res | writeup | Some tips to earn your first bounty to find XSS,Blind-XSS,SQLI,SSRF,LFI,LOG4J using some h ([write-up](https://medium.com/@Alra3ees/some-tips-to-earn-your-first-bounty-find-xss-blind-xss-sqli-ssrf-lfi-log4j-using-some-handy-tools-2ae31afeae1a)) | [post](https://x.com/cybernetic_res/status/1757461058921316450) |
| 2022-11-07 | @albinowax | technique | Practical client-side path traversal attacks - neat little exploit chain by | [post](https://x.com/albinowax/status/1589629746073448448) |
| 2022-09-21 | @therceman | writeup | Bug Bounty Writeup Always check generated PDF for HTML injection. There is a chance that y ([write-up](https://buer.haus/2017/06/29/escalating-xss-in-phantomjs-image-rendering-to-ssrflocal-file-read/)) | [post](https://x.com/therceman/status/1572462735807365120) |
| 2021-12-27 | @XssMice | writeup | Some Writeups Which May Change Your BugBounty Hunting Path | [post](https://x.com/XssMice/status/1475324888030187520) |

## Techniques shared by tracked researchers

14 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@GodfatherOrwa](../researchers/GodfatherOrwa.md#lfi-and-path-traversal) (6), [@jaytezer](../researchers/jaytezer.md#lfi-and-path-traversal) (2), [@suslu7616](../researchers/suslu7616.md#lfi-and-path-traversal) (2), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#lfi-and-path-traversal) (2), [@_godiego__](../researchers/_godiego__.md#lfi-and-path-traversal) (1), [@hacker_](../researchers/hacker_.md#lfi-and-path-traversal) (1)
