# Cross-site request forgery

- **Research theme:** Client-side and browser security
- **Scope:** CSRF protections, SameSite behaviour and token-validation bypasses.
- **Entries:** 18 (2017 to 2026); writeup: 9, technique: 7, learning: 1, tool: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Cookie SameSite, JSON CSRF, method override, content-type; token-leak + clickjacking chains.
- Check if the JSON endpoint accepts text/plain body or form encoding.
- Try method-override params/headers to turn POST into PUT/DELETE from a form.
- Confirm no SameSite/anti-CSRF token blocks it.
- Remove/empty the 2FA/authentication token param and try forced-browsing to post-login pages.
- Verify whether a session cookie is already valid pre-2FA.
- Look for endpoints that reflect the CSRF token in a readable response.
- Test framebility of sensitive pages (missing frame-ancestors).

## Annotated entries

### $1,000 Bug Bounty 2FA bypass due to CSRF misconfiguration POC on demo website Writeup:

- **Author:** @DarkWebInformer | **Date:** 2026-02-11 | **Type:** writeup
- **Source:** https://x.com/DarkWebInformer/status/2021730355141579212
- **Linked write-up:** https://medium.com/@sharp488/2fa-bypass-on-private-bug-bounty-program-due-to-csrf-token-misconfiguration-5a9c82151a1

$1,000 Bug Bounty 2FA bypass due to CSRF misconfiguration POC on demo website Writeup:

### “How I exploit the JSON CSRF with method override technique” by Simgamsetti Manikanta

- **Author:** @Alra3ees | **Date:** 2020-03-08 | **Type:** writeup
- **Source:** https://x.com/Alra3ees/status/1236646029640052738
- **Linked write-up:** https://link.medium.com/R6pXS7KKG4

“How I exploit the JSON CSRF with method override technique” by Simgamsetti Manikanta

### Here Is the Write-up how I use Click Jacking to exploit CSRF

- **Author:** @XSaadAhmedX | **Date:** 2019-07-16 | **Type:** writeup
- **Source:** https://x.com/XSaadAhmedX/status/1151028882528702465
- **Linked write-up:** https://saadahmedx.medium.com/bypass-csrf-with-clickjacking-worth-1250-6c70cc263f40

Here Is the Write-up how I use Click Jacking to exploit CSRF #bugbountytip #bugbountytips #bugbounty @Bugcrowd

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-12 | @0xshawkroot | technique | MY FIRST XSS ON HACKERONE! CSRF → XSS on Company. Officially Triaged – Medium (6.1)! Bi | [post](https://x.com/0xshawkroot/status/2120955094376272121) |
| 2025-12-27 | @TheMsterDoctor1 | writeup | + Browser Extensions Every Bug Bounty Hunter Should Know These tools help with recon, XS | [post](https://x.com/TheMsterDoctor1/status/2004812286259511426) |
| 2025-10-04 | @theXSSrat | technique | Web app hacking checklists, let me know if you want the PDF CSRF: Verify token presence on | [post](https://x.com/theXSSrat/status/1974379895154205004) |
| 2025-03-19 | @thesaurabh___ | learning | PenTesting Advanced Course ▫Advanced methods of PenTesting with practicals 1. Course Int | [post](https://x.com/thesaurabh___/status/1902333954725933118) |
| 2024-12-26 | @4osp3l | technique | Bug Bounty Advice For Beginners ! Look out for the following vulnerabilities if you're get | [post](https://x.com/4osp3l/status/1872182645381337194) |
| 2024-06-05 | @theXSSrat | technique | Here's a list of 100 web app attack vector techniques that can serve as inspiration for bu | [post](https://x.com/theXSSrat/status/1798346973847642536) |
| 2024-05-21 | @cybernetic_res | technique | The Prime Cross Site Request Forgery (CSRF) Audit and Exploitation Toolkit by | [post](https://x.com/cybernetic_res/status/1792777517377749292) |
| 2024-03-06 | @NahamSec | writeup | In this video we cover Cross-Site Request Forgery (CSRF) and take a look at different ways ([write-up](https://youtu.be/wYazaHJ3l0E)) | [post](https://x.com/NahamSec/status/1765394375901929539) |
| 2023-12-01 | @7h3h4ckv157 | writeup | Hey, Hackers! Bookmark this for Hacking 2FA | [post](https://x.com/7h3h4ckv157/status/1730486423323890168) |
| 2023-05-18 | @theXSSrat | technique | checklist CSRF: Verify token presence on necessary forms (Create, Update, Delet | [post](https://x.com/theXSSrat/status/1659095173601669121) |
| 2023-02-27 | @Ch0pin | writeup | JSON CSRF with method override ([write-up](https://infosecwriteups.com/how-i-exploit-the-json-csrf-with-method-override-technique-71c0a9a7f3b0?source=social.tw)) | [post](https://x.com/Ch0pin/status/1630110175372750848) |
| 2020-03-09 | @PenTesting | writeup | How I exploit the JSON CSRF with method override technique ([write-up](https://medium.com/@secureITmania/how-i-exploit-the-json-csrf-with-method-override-technique-71c0a9a7f3b0)) | [post](https://x.com/PenTesting/status/1236919222841769984) |
| 2019-08-30 | @wugeej | technique | JSON CSRF To FormData Attack 1. Change the Content-Type from application/json to text/plai | [post](https://x.com/wugeej/status/1167294157586493440) |
| 2019-08-05 | @filedescriptor | writeup | A private talk I did few years ago, about how I turned a self-XSS to a site-wide CSRF on T ([write-up](https://speakerdeck.com/filedescriptor/killing-with)) | [post](https://x.com/filedescriptor/status/1158303641918251009) |
| 2017-08-26 | @h1_sp1d3r | tool | Made a GitHub repo for the SWF-based JSON CSRF exploitation: Thanks to for shar | [post](https://x.com/h1_sp1d3r/status/901566530944733184) |

## Techniques shared by tracked researchers

6 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@_jensec](../researchers/_jensec.md#cross-site-request-forgery) (3), [@_nnxxrr_](../researchers/_nnxxrr_.md#cross-site-request-forgery) (1), [@n1m0_](../researchers/n1m0_.md#cross-site-request-forgery) (1), [@suslu7616](../researchers/suslu7616.md#cross-site-request-forgery) (1)
