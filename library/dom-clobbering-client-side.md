# DOM clobbering and client-side attacks

- **Research theme:** Client-side and browser security
- **Scope:** DOM clobbering, client-side path traversal (CSPT) and other browser-side logic flaws.
- **Entries:** 15 (2020 to 2026); writeup: 10, learning: 4, technique: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Named anchors/forms clobbering globals used as checks; CSS injection; XS-Leaks.
- In rich text, try to clobber any global that later hits innerHTML, src, or script URL construction.
- If a sanitizer inspects `node.attributes`, try an element with id `attributes` (and form/anchor collections) to interfere with that lookup.
- Debug with the browser's own sanitizer copy in the console, as he did.

## Annotated entries

### Securitymb XSS challenges 1–2 writeup

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-12-23 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/Securitymb

Challenge 1 is solved first by clobbering testPath and CONFIG (id/name anchors) before the (now obsolete) CSP path trick. Full annotation under [Cross-site scripting](xss.md).

### DOM clobbering (PortSwigger labs)

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-12-10 | **Type:** learning
- **Source:** https://blog.chain0x0.com/blog/DOM%20clobbering

Lab notes: DOM clobbering uses injected tags to overwrite globals or properties that later flow into a sink (common in rich-text comment fields). **Lab 1 — enable XSS.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-09-13 | @sudosheggs | technique | Today's progress DOM XSS using web messages and JSON, parse DOM-based open re | [post](https://x.com/sudosheggs/status/2099269415686541699) |
| 2025-05-30 | @arkark_ | writeup | Published the author's writeup. Link: Topics: - DOM Clobbering with Prototype Pollution - | [post](https://x.com/arkark_/status/1928383005967765808) |
| 2025-05-23 | @intigriti | learning | Latest Bug Bytes is live! This month's issue is again packed with bug bounty tips: Int | [post](https://x.com/intigriti/status/1925946862688764322) |
| 2025-05-14 | @intigriti | writeup | Interested in experimenting with DOM clobbering vulnerabilities? Check out 's ([write-up](https://tib3rius.com/dom/)) | [post](https://x.com/intigriti/status/1922579676293210141) |
| 2025-04-13 | @YourFinalSin | writeup | Day 83 - Bug Bounty - Published another blog post today on how I escalated a stored XSS: - ([write-up](https://medium.com/@YourFinalSin/stored-xss-escalated-from-high-to-critical-079b5ab44444)) | [post](https://x.com/YourFinalSin/status/1911240268193620373) |
| 2024-01-26 | @kevin_mizu | writeup | Challenge time is now over ⏰ TL;DR - HTML injection - Axios DOM Based CSPP - Axios CSPP re ([write-up](https://mizu.re/post/intigriti-january-2024-xss-challenge)) | [post](https://x.com/kevin_mizu/status/1750920355173351923) |
| 2022-10-23 | @intigriti | learning | Our October XSS challenge has concluded! Want to learn about - Dangling markup injecti | [post](https://x.com/intigriti/status/1584322568596901888) |
| 2022-08-29 | @aszx87410 | writeup | Here is my writeup for a XSS challenge that requires the player to chain multiple vulns, I | [post](https://x.com/aszx87410/status/1564230713024851969) |
| 2020-11-19 | @AseemShrey | writeup | XSS DOM Clobbering - What, Why and How After solving the PortSwigger lab on the same, we w | [post](https://x.com/AseemShrey/status/1329435259662950402) |
| 2020-08-13 | @filedescriptor | writeup | This is a XSS challenge series I made 6 years ago. It still features prevalent techniques ([write-up](https://prompt.ml/)) | [post](https://x.com/filedescriptor/status/1293869053476401159) |
| 2020-02-07 | @garethheyes | writeup | I've updated my blog post on DOM Clobbering to show how you can clobber more than 3 levels ([write-up](https://portswigger.net/research/dom-clobbering-strikes-back)) | [post](https://x.com/garethheyes/status/1225714046458105856) |
| 2020-02-06 | @terjanq | learning | Great introduction to DOM Clobbering. What is missing though, is the trick with the <ifram | [post](https://x.com/terjanq/status/1225437959979229184) |
| 2020-01-14 | @SecurityMB | writeup | Wow, four blog posts of mine are included in the list! - XSS in GMail's AMP4Email via DOM | [post](https://x.com/SecurityMB/status/1217152691081818118) |

## Techniques shared by tracked researchers

3 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@xssdoctor](../researchers/xssdoctor.md#dom-clobbering-and-client-side-attacks) (3)
