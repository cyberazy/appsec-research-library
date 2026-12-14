# Cross-site scripting

- **Research theme:** Client-side and browser security
- **Scope:** Reflected, stored and DOM XSS, CSP and WAF bypasses, and impact escalation.
- **Entries:** 120 (2016 to 2026); technique: 94, writeup: 22, learning: 2, research: 1, tool: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Probe reflected/stored/DOM sinks; try SVG/event handlers, charset tricks, CSP/WAF bypasses; check innerHTML/postMessage.
- Trace download, preview, and "open attachment" helpers, not only search boxes.
- Look for dynamic anchor creation, href assignment, and programmatic clicks around file URLs.
- When a parameter is "filtered," fuzz companion flags that might select another code path (else branches, feature toggles, locale, client type).
- Clobber identifiers that later become script URLs or config objects (id + name pairs).
- If a sanitizer uses a "up to the first `>`" tag regex, try `>` inside attributes to desynchronize it from the browser.
- Denylists of event attributes miss new events and parser tricks; prefer testing to trusting the list.
- Re-test old browser path quirks before using them in a 2026 report.

## Annotated entries

### Is finance only races and IDOR?

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-04-11 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E9%87%91%E8%9E%8D%E8%A1%8C%E4%B8%9A%E5%8F%AA%E6%9C%89%E5%B9%B6%E5%8F%91%E5%92%8C%E8%B6%8A%E6%9D%83%EF%BC%9F

Includes a finance customer-service XSS case (entity-encoding bypass after a server-side filter). Full annotation under [Reconnaissance and methodology](recon-methodology.md).

### XSS via an anchor with target=blank

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-03-30 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/a%E6%A0%87%E7%AD%BE%E5%9C%A8target%3D_blank%E6%83%85%E5%86%B5%E7%9A%84XSS

A `javascript:` URL in an anchor with `target="_blank"` did not fire on a normal click in the situation he tested; the victim must hold Command (macOS) or Control (Windows) and then click the anchor (open-in-new-tab / modified click). To make that realistic, he overlays a huge, nearly invisible iframe that scales and positions a small page so the clickable…

### Two low-severity bugs leading to stored XSS

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-03-25 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/%E4%B8%A4%E4%B8%AA%E4%BD%8E%E5%8D%B1%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4%E7%9A%84%E5%AD%98%E5%82%A8xss

A chain that turns two "low" issues into stored XSS on a core origin. **1.

### Hidden DOM XSS

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-03-07 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E9%9A%90%E8%94%BD%E7%9A%84dom%20xss

Two very short cases (mostly screenshots): **Case 1 (crowdsourced project).** In a customer-service chat, uploaded files can be downloaded.

### Securitymb XSS challenges 1–2 writeup

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-12-23 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/Securitymb

Writeup of two SecurityMB XSS challenges that mimic front-end sanitizer and CSP problems. **Challenge 1.

### DOM clobbering (PortSwigger labs)

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-12-10 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/DOM%20clobbering

Both labs turn clobbering into XSS: a clobbered global into innerHTML, and a clobbered attributes object that blinds a sanitizer. Full annotation under [DOM clobbering and client-side attacks](dom-clobbering-client-side.md).

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-18 | @arifwebdev203 | learning | Another XSS lab conquered! Payload: <img src=x onerror=windowal%2Bert("xss done")> | [post](https://x.com/arifwebdev203/status/2122953447112892422) |
| 2026-11-07 | @0xPrayers | technique | DO NOT IGNORE 500 ERR Found Stored XSS in an onboarding portal. Got a 500 error, but the | [post](https://x.com/0xPrayers/status/2119045938794922294) |
| 2026-11-07 | @P0ystick | technique | XSS / Bypass do WAF da Cloudflare com um payload que eu mesmo desenvolvi hoje! payload: %2 | [post](https://x.com/P0ystick/status/2119162472934551982) |
| 2026-11-04 | @Steiner254 | technique | Hunting for DOM-based XSS vulnerabilities: A complete guide Credits: | [post](https://x.com/Steiner254/status/2118115003135877477) |
| 2026-11-02 | @yogsec | technique | Bug Bounty Tip: DOM XSS via Source Signals Look for: Client-side sinks like innerHTML, doc | [post](https://x.com/yogsec/status/2117158546626523279) |
| 2026-10-29 | @ethical_h4ck3r_ | technique | After 2 days of struggling, Bypassed a strong XSS filter on one of the private program. | [post](https://x.com/ethical_h4ck3r_/status/2115644623070634168) |
| 2026-10-27 | @garethheyes | technique | XSS from a response header Firefox will load an XSLT stylesheet from a data: URL in a Li | [post](https://x.com/garethheyes/status/2115088588874650054) |
| 2026-10-27 | @ITx_The_goAt | technique | I’ve just found my FIRST XSS vulnerability in my bug bounty journey ! Huge thanks to my bu | [post](https://x.com/ITx_The_goAt/status/2115143041145360423) |
| 2026-10-16 | @yogsec | writeup | Bug Bounty Tip: Blind XSS Look for: Fields admins view later - support tickets, feedback, ([write-up](https://xss.report/c/yourid)) | [post](https://x.com/yogsec/status/2110962119038669113) |
| 2026-10-13 | @garethheyes | technique | Safari wanted a decryption key. gave it alert(1). Two fresh XSS vectors using | [post](https://x.com/garethheyes/status/2109999115841220737) |
| 2026-10-06 | @garethheyes | technique | Another XSS vector for our cheat sheet, this time using <usermedia> Special mention to | [post](https://x.com/garethheyes/status/2107463389039689908) |
| 2026-10-01 | @garethheyes | technique | Chrome's new <microphone> tag has something to say: Another XSS vector for our cheat sheet | [post](https://x.com/garethheyes/status/2105651444762481000) |
| 2026-09-30 | @garethheyes | technique | Chrome added a <camera> tag. made it an XSS vector: Now in our XSS cheat sheet. | [post](https://x.com/garethheyes/status/2105289062487855361) |
| 2026-09-18 | @pyn3rd | technique | Bypassing & WAF: Exploring the attack surface of a dual-layer w | [post](https://x.com/pyn3rd/status/2100839086106071164) |
| 2026-07-07 | @InfoSecComm | writeup | New Writeup Alert! "Chaining a DOM XSS Sink, WAF Bypass, Cross-Origin Smuggling, and S ([write-up](https://infosecwriteups.com/chaining-a-dom-xss-sink-waf-bypass-cross-origin-smuggling-and-sdk-abuse-into-one-click-account-6c1a7095f8e1)) | [post](https://x.com/InfoSecComm/status/2074471025589563395) |
| 2026-06-21 | @Behailu386494 | writeup | My First Bug Bounty: DOM-based XSS Discovery After diving into web application security, | [post](https://x.com/Behailu386494/status/2068756452177486167) |
| 2026-06-08 | @KN0X55 | technique | Multi Reflection XSS Vectors /alert(1)</Script><Script>/ 'OnLoad=alert(1)><Svg/1=' The d | [post](https://x.com/KN0X55/status/2063962065165848738) |
| 2026-03-18 | @rynosec | technique | Attention !! Just dropped XSPulse - a fast Go-based XSS assessment toolkit for bug hunte | [post](https://x.com/rynosec/status/2034144014245494789) |
| 2026-03-04 | @obscaries | technique | Ever heard of mXSS (Mutation XSS)? Most of us know the classics: • Reflected XSS • Sto | [post](https://x.com/obscaries/status/2029217805065728113) |
| 2026-03-02 | @_casper0x | technique | Simple XSS payload for AngularJS testing. Older AngularJS versions are still vulnerable to | [post](https://x.com/_casper0x/status/2028370968331391328) |
| 2026-02-10 | @garethheyes | technique | New geolocation-based XSS vectors just landed in our XSS cheat sheet. Huge thanks to | [post](https://x.com/garethheyes/status/2021238409101013295) |
| 2025-12-31 | @NullSecurityX | technique | WAF bypass for XSS can be that simple, change the request method from GET to POST. The WAF | [post](https://x.com/NullSecurityX/status/2006272970633711859) |
| 2025-12-14 | @mamunwhh | technique | XSS Akamai WAF Bypass Payload : <!--><svg+onload=%27top%2fal%2f%2esource%2b%2fert%2f%2eso | [post](https://x.com/mamunwhh/status/2000103027546439795) |
| 2025-11-25 | @theXSSrat | technique | 100 Web App Exploits Every Pentester Should Be Able to Sniff Out If your target has even | [post](https://x.com/theXSSrat/status/1993420270871154724) |
| 2025-11-10 | @PortSwiggerRes | technique | We've updated our XSS cheat sheet to include 9 new vectors from ! Here are the | [post](https://x.com/PortSwiggerRes/status/1987881835213316529) |
| 2025-10-12 | @viehgroup | technique | "HTML Sanitizer Bypass Cloudflare leads to XSS" payload: '<00 foo="<a%20href="javascript​: | [post](https://x.com/viehgroup/status/1977293024603652433) |
| 2025-10-05 | @malekmesdour | technique | When testing DOM XSS in redirection sinks, don't use javascript:alert(1) use javascript:// | [post](https://x.com/malekmesdour/status/1974961266361049338) |
| 2025-09-30 | @NullSecurityX | technique | XSS Bypass Method: Payload: ">>>>>><marquee>RXSS</marquee></head><abc></script><script>ale | [post](https://x.com/NullSecurityX/status/1972927453120307490) |
| 2025-08-28 | @garethheyes | technique | Imagine you have a XSS vulnerability but you have a undefined variable before your injecti | [post](https://x.com/garethheyes/status/1961055422770467143) |
| 2025-08-03 | @Ahmad_Halabi_ | writeup | Chain of Vulnerability Sequence (Stored XSS Privilege Escalation Admin Takeover Sens | [post](https://x.com/Ahmad_Halabi_/status/1951987297240408396) |
| 2025-07-24 | @garethheyes | technique | Is your target leaking CSP violations left and right? Mikhail Khramenkov reveals how to hi | [post](https://x.com/garethheyes/status/1948388992908419221) |
| 2025-07-09 | @0x0SojalSec | technique | Bypass XSS Mod Security Normal Payload XSS : <img src=x onerror=alert(1)> Status 406 | [post](https://x.com/0x0SojalSec/status/1943032193783337261) |
| 2025-06-25 | @NullSecurityX | technique | CSP Bypass via JSONP 1⃣ script-src is strict, but JSONP endpoint allowed 2⃣ Attacker f | [post](https://x.com/NullSecurityX/status/1937791712539074706) |
| 2025-06-09 | @garethheyes | technique | Epic Firefox XSS vectors by . Now available on our XSS cheat sheet includin | [post](https://x.com/garethheyes/status/1932066642026012716) |
| 2025-05-29 | @garethheyes | technique | Crafty JavaScript-context XSS vector using ondevicemotion, setTimeout, and URIError spoofi | [post](https://x.com/garethheyes/status/1928086338043056219) |
| 2025-05-27 | @garethheyes | technique | Firefox now opens the door to URL-based XSS payload smuggling too. Yep, even more ways to | [post](https://x.com/garethheyes/status/1927362878610255966) |
| 2025-05-22 | @ghostlulz1337 | technique | XSS Polyglots - One Shot Payloads If you are fuzzing for XSS make sure you are using X | [post](https://x.com/ghostlulz1337/status/1925368638007062827) |
| 2025-05-07 | @BRuteLogic | technique | This might trick some filters out there, including CloudFlare's. <Svg OnLoad="alert// | [post](https://x.com/BRuteLogic/status/1920143750010900735) |
| 2025-05-07 | @CristiVlad25 | technique | I'm finding a lot of XSS issues in pentests these days. Not sure what went wrong here, but | [post](https://x.com/CristiVlad25/status/1920095611023438135) |
| 2025-04-09 | @theXSSrat | technique | Things to Try With XSS (Beyond Stealing Cookies) 1. LocalStorage / SessionStorage Theft Ev | [post](https://x.com/theXSSrat/status/1910083039323156522) |
| 2025-03-23 | @ctbbpodcast | research | HackerNotes TLDR for episode 115! Link for the entire blog post below. XSS in Excalidraw: | [post](https://x.com/ctbbpodcast/status/1903846708456386661) |
| 2025-01-31 | @namcoder_com | writeup | Discovering DOM-Based XSS on via postMessage Exploitation. I found a DOM XSS | [post](https://x.com/namcoder_com/status/1885225751685042532) |
| 2025-01-30 | @ImanGurung13 | technique | Another blind xss again in Microsoft. Tip : use svg tag | [post](https://x.com/ImanGurung13/status/1885101430522200248) |
| 2025-01-28 | @ImanGurung13 | technique | Blind xss in Microsoft Tip: use bing dorking to find endpoints | [post](https://x.com/ImanGurung13/status/1884326154624262537) |
| 2025-01-27 | @exploit_msf | technique | Third Dom xss I was awarded a $150 bounty on ! | [post](https://x.com/exploit_msf/status/1883950276681650533) |
| 2025-01-24 | @wtf_yodhha | technique | Top 20 Event Handlers to Trigger XSS | [post](https://x.com/wtf_yodhha/status/1882648404901478829) |
| 2025-01-22 | @KN0X55 | technique | New Blind Payload! Crafted to trick some event-based filters and for basic CSP | [post](https://x.com/KN0X55/status/1882074612919623908) |
| 2025-01-18 | @h0x88 | writeup | New Writeup How i turned a medium-severity stored xss due to httponly session cookie to a | [post](https://x.com/h0x88/status/1880623035012816990) |
| 2025-01-01 | @0x0SojalSec | technique | R-XSS : - - false - - true | [post](https://x.com/0x0SojalSec/status/1874527482017378738) |
| 2024-12-05 | @garethheyes | writeup | State of the art XSS using the ISO-2022-JP charset ([write-up](https://hackvertor.co.uk/hack-pad/2)) | [post](https://x.com/garethheyes/status/1864708902928908553) |
| 2024-11-22 | @cybernetic_res | technique | "HTML Sanitizer Bypass Cloudflare leads to XSS" payload: '<00 foo="<a%20href="javascript | [post](https://x.com/cybernetic_res/status/1859961687442702415) |
| 2024-11-21 | @0x0SojalSec | technique | "HTML Sanitizer Bypass Cloudflare leads to XSS" payload: '<00 foo="<a%20href="javascript | [post](https://x.com/0x0SojalSec/status/1859713548538216736) |
| 2024-11-20 | @garethheyes | technique | Struggling with WAFs that seem to block every XSS attempt? Here’s a lesser-known trick fro | [post](https://x.com/garethheyes/status/1859250353839263862) |
| 2024-11-12 | @garethheyes | technique | "Digging for XSS Gold: Unearthing Browser Quirks with Shazzer" is now live on YouTube! Dis | [post](https://x.com/garethheyes/status/1856343695844409539) |
| 2024-11-12 | @Yaseen11211 | technique | Blind XSS in Private Target Tip : use Triple Encoded payload while browsing website. | [post](https://x.com/Yaseen11211/status/1856279027302183035) |
| 2024-11-06 | @garethheyes | technique | Exploit XSS in hidden inputs with no user-interaction, using this amazing new auto-executi | [post](https://x.com/garethheyes/status/1854191120277733760) |
| 2024-10-30 | @garethheyes | writeup | Want to discover advanced XSS vectors like this? I'll be presenting "Digging for XSS Gold: ([write-up](https://portswigger.net/research/talks)) | [post](https://x.com/garethheyes/status/1851614921936552330) |
| 2024-10-09 | @ImanGurung13 | technique | Blind xss again Tip: use svg tag payload | [post](https://x.com/ImanGurung13/status/1843965003306877267) |
| 2024-10-08 | @deusx_45 | technique | Here's a neat XSS trick I picked up from portswigger: If all HTML tags are blocked but eve | [post](https://x.com/deusx_45/status/1843572965104820515) |
| 2024-05-19 | @Sharo_k_h | technique | Discovered an XSS vulnerability but Imperva WAF blocked it? Try this XSS payload to bypass | [post](https://x.com/Sharo_k_h/status/1792235995154514276) |
| 2024-05-08 | @WllGates | technique | Cloudflare WAF Bypass Leads to Reflected XSS Payload Used : "> Blocked By Cloudflare | [post](https://x.com/WllGates/status/1788179564943860126) |
| 2024-03-08 | @PortSwiggerRes | technique | We've had another quality contribution to our XSS cheat sheet from . This one | [post](https://x.com/PortSwiggerRes/status/1766087129908576760) |
| 2024-03-06 | @PortSwiggerRes | technique | The onloadstart event no longer works with image tags, but discovered video t | [post](https://x.com/PortSwiggerRes/status/1765407730502713360) |
| 2024-01-13 | @0x0SojalSec | technique | XSS payload with Alert Obfuscation, for bypass RegEx filters : <img src="X" onerror=top | [post](https://x.com/0x0SojalSec/status/1746222881779167607) |
| 2024-01-11 | @ctbbpodcast | writeup | Our boy has been TEARING IT UP lately in the bug bounty scene with 500k made in ([write-up](https://ctbb.show/53)) | [post](https://x.com/ctbbpodcast/status/1745460820937695442) |
| 2024-01-05 | @TheMsterDoctor1 | technique | Quick tip to find reflected xss: 1- python3 --domain 2- cat .txt / kxss / grep "< >" / tee | [post](https://x.com/TheMsterDoctor1/status/1743122490610565324) |
| 2023-10-23 | @TodayCyberNews | technique | XSS Cloudflare bypass WAF Payload: <inpuT autofocus oNFocus="setTimeout(function() { / | [post](https://x.com/TodayCyberNews/status/1716443207524093985) |
| 2023-10-12 | @PortSwiggerRes | writeup | The new reportError() function enables a quite amusing XSS vector: | [post](https://x.com/PortSwiggerRes/status/1712432146726392112) |
| 2023-07-17 | @ehsayaan | technique | Recently, and I discovered a stored XSS vulnerability in an application. Despite | [post](https://x.com/ehsayaan/status/1680968480252887042) |
| 2023-05-02 | @theXSSrat | technique | A list of 84 things to learn about XSS: Definition and history of XSS Types of XSS: Stored | [post](https://x.com/theXSSrat/status/1653493655808753664) |
| 2023-03-14 | @PortSwiggerRes | technique | We've found the experimental navigation object contains a new DOM XSS source! navigation.c | [post](https://x.com/PortSwiggerRes/status/1635641934705463296) |
| 2023-01-25 | @PortSwiggerRes | technique | We've had a few contributions to the XSS cheat sheet. One to show autofocus now works on c | [post](https://x.com/PortSwiggerRes/status/1618247460572352513) |
| 2023-01-16 | @PortSwiggerRes | technique | Chrome has removed the path property from events. This meant our AngularJS CSP bypasses no | [post](https://x.com/PortSwiggerRes/status/1614944067569291266) |
| 2022-09-12 | @0x0SojalSec | technique | Cross Site Scripting (XSS) Akamai WAF Bypass try this payload : <!--><svg+onload=%27top%2 | [post](https://x.com/0x0SojalSec/status/1569216700704489478) |
| 2022-07-27 | @Pethuraj | writeup | Microsoft Bug Bounty Writeup – Stored XSS Vulnerability | [post](https://x.com/Pethuraj/status/1552303825104412673) |
| 2022-05-11 | @Bugcrowd | technique | When it comes to XSS, what's your number 1⃣ tip? | [post](https://x.com/Bugcrowd/status/1524408492152475650) |
| 2022-01-02 | @zapstiko | technique | XSS payload to bypass WAF With interaction: <h1/%6f%6e/oNclicK=alert>XSS Without | [post](https://x.com/zapstiko/status/1477757621872390144) |
| 2021-12-03 | @omespino | writeup | SLACK Bug Bounty: XSS stored in via XML/SVG file (iOS) - 1,000 USD A short story | [post](https://x.com/omespino/status/1466873478682845184) |
| 2021-10-28 | @omespino | writeup | Atlassian Bug Bounty: XSS stored in via MS OFFICE DOC file (ios) A short story ab | [post](https://x.com/omespino/status/1453785820788244482) |
| 2021-10-25 | @_Y000_ | technique | XSS payload to bypass WAF. With interaction: <h1/%6f%6e/oNclicK=alert>XSS Without intera | [post](https://x.com/_Y000_/status/1452471477740003336) |
| 2021-10-08 | @IamRenganathan | technique | Blind XSS POC in Ikea Android App Credits: Unknown 's tip worked :D | [post](https://x.com/IamRenganathan/status/1446299789562241025) |
| 2021-09-08 | @IamRenganathan | technique | A Thread about Blind XSS tips Pro Tip: Bookmark this tweet! | [post](https://x.com/IamRenganathan/status/1435457081377648641) |
| 2021-07-15 | @bishal0x01 | technique | Blind XSS tip: If an email changing field is disabled from the frontend Try to change by s | [post](https://x.com/bishal0x01/status/1415593620745297922) |
| 2021-07-12 | @PortSwiggerRes | technique | The XSS cheat sheet is constantly evolving and has had some great contributions from the c | [post](https://x.com/PortSwiggerRes/status/1414585342246592515) |
| 2021-01-25 | @PortSwiggerRes | technique | We know our XSS cheat sheet is one of the most-shared documents on our website, so we thou | [post](https://x.com/PortSwiggerRes/status/1353643717417193472) |
| 2021-01-07 | @PortSwiggerRes | technique | We've updated the XSS Cheat Sheet to relegate Chrome's now-defunct <discard tag to the XSS | [post](https://x.com/PortSwiggerRes/status/1347206547705888770) |
| 2020-12-23 | @filedescriptor | writeup | Find an XSS on an out-of-scope/sandboxed domain? Check how Cookie Tossing helps demonstrat ([write-up](https://www.youtube.com/watch?v=tl6JCLAj5os)) | [post](https://x.com/filedescriptor/status/1341702530317709314) |
| 2020-12-18 | @filedescriptor | technique | Looking forward to more successful XSS exploitations with Untrusted Types. | [post](https://x.com/filedescriptor/status/1339777396384264192) |
| 2020-08-26 | @_Y000_ | technique | Xss payload to waf bypass No way detectado: '-(a=alert,b="Y000!",b.find(a))-' Es detec | [post](https://x.com/_Y000_/status/1298647040440770560) |
| 2020-08-17 | @PortSwiggerRes | technique | This event fires when your selection changes. It's on our XSS cheat sheet. | [post](https://x.com/PortSwiggerRes/status/1295346391062056960) |
| 2020-08-07 | @PortSwiggerRes | technique | We've updated our XSS cheat sheet! Here's one of the new vectors. oncuechange fires when t | [post](https://x.com/PortSwiggerRes/status/1291755281945436161) |
| 2020-07-08 | @filedescriptor | learning | Another walk-through video on how to solve 's June XSS challenge! A real life bu | [post](https://x.com/filedescriptor/status/1280793637878501376) |
| 2020-07-02 | @PortSwiggerRes | technique | The XSS cheat sheet now lets you select multiple events/tags/attributes. | [post](https://x.com/PortSwiggerRes/status/1278612193970401280) |
| 2020-07-02 | @PortSwiggerRes | technique | We have another new vector for the XSS cheat sheet! This one requires user interaction and | [post](https://x.com/PortSwiggerRes/status/1278675684144156673) |
| 2020-06-11 | @PortSwiggerRes | technique | Ever encounter a WAF where you can't use parenthesis without it going off? That's what our | [post](https://x.com/PortSwiggerRes/status/1271069799083323397) |
| 2020-05-26 | @_Y000_ | technique | Xss payload waf bypass Hh'><script>alert(1)</script> = waf Hh'><marquee loop=1 width=0 on | [post](https://x.com/_Y000_/status/1265120057216110594) |
| 2020-05-22 | @filedescriptor | writeup | I've become a YouTuber (not really)! My first video on on how to solve ([write-up](https://www.youtube.com/watch?v=0-sA_kAVw74)) | [post](https://x.com/filedescriptor/status/1263860325515882496) |
| 2020-04-24 | @RenwaX23 | technique | autofocus/onfocus trick now works with <a> tag too (Chrome), before this was only possible | [post](https://x.com/RenwaX23/status/1253617923266154496) |
| 2020-04-11 | @_Y000_ | technique | Sql inyection payload waf bypass + inyección dentro de xss %55nion(%53elect+1,2,3,/!50000 | [post](https://x.com/_Y000_/status/1248988735405993984) |
| 2020-03-11 | @Jhaddix | technique | Didn't start till late. Switched to a new program and walked a friend thro | [post](https://x.com/Jhaddix/status/1237638609127129090) |
| 2020-01-28 | @PortSwiggerRes | technique | SVG animate XSS vector by | [post](https://x.com/PortSwiggerRes/status/1222171040786370561) |
| 2019-11-11 | @PortSwiggerRes | technique | Here is a nice Bootstrap vector that has recently been added to the XSS cheat sheet by | [post](https://x.com/PortSwiggerRes/status/1193805829113360385) |
| 2019-10-02 | @PortSwiggerRes | tool | We've published the XSS cheat sheet data on Github and we are now accepting submissions vi | [post](https://x.com/PortSwiggerRes/status/1179323512412086272) |
| 2019-09-23 | @securitum_com | writeup | We have published a writeup of latest DOMPurify bypass with mutation XSS ([write-up](https://www.securitum.com/resources/pentest-chronicles/)) | [post](https://x.com/securitum_com/status/1176097361258602496) |
| 2019-07-04 | @s0md3v | technique | DOM XSS in a tweet :) Source: Method to get user input Sink: Method that uses user input I | [post](https://x.com/s0md3v/status/1146776002397233153) |
| 2019-03-14 | @omespino | writeup | $1,000 USD in 5 min, XSS Stored in (iOS browsers) Short story about Microsof bug | [post](https://x.com/omespino/status/1106339435786977287) |
| 2018-09-05 | @filedescriptor | writeup | Do you still remember the XSS Polyglot challenge and test-bed? Well, it's back with new co ([write-up](https://polyglot.innerht.ml/)) | [post](https://x.com/filedescriptor/status/1037383190699098112) |
| 2018-08-08 | @BRuteLogic | technique | Just in case you didn't know this trick to bypass Auditor. </script><svg><script>al | [post](https://x.com/BRuteLogic/status/1027230663420858368) |
| 2018-07-16 | @omespino | writeup | Telegram Bugbounty – Whatsapp N/A "Blind" XSS stored iOS in messengers twins, who | [post](https://x.com/omespino/status/1018925138610450432) |
| 2018-07-03 | @R4ven4rc | technique | A little trick to try to bypass some filters and pop an : Use %0D! <!--/!'/!>%0D<svg | [post](https://x.com/R4ven4rc/status/1014241760313266177) |
| 2018-06-05 | @filedescriptor | writeup | Finally written up the RPO XSS on Google RPO definitely deserves more attention as I've fo ([write-up](https://blog.innerht.ml/internet-explorer-has-a-url-problem/#rpoingooglefusiontable)) | [post](https://x.com/filedescriptor/status/1003941130742853632) |
| 2017-06-16 | @jobertabma | technique | Pro tip: when you give a talk about XSS, use <script src=//yourserver.com/a>// title here< | [post](https://x.com/jobertabma/status/875764599215112194) |
| 2016-12-01 | @garethheyes | technique | Bypassing CSP using polyglot JPEGs | [post](https://x.com/garethheyes/status/804320779764637697) |
| 2016-11-25 | @garethheyes | technique | JSON hijacking for the modern web | [post](https://x.com/garethheyes/status/802090677358227456) |

## Techniques shared by tracked researchers

111 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@zseano](../researchers/zseano.md#cross-site-scripting) (17), [@xssdoctor](../researchers/xssdoctor.md#cross-site-scripting) (11), [@suslu7616](../researchers/suslu7616.md#cross-site-scripting) (9), [@ofjaaah](../researchers/ofjaaah.md#cross-site-scripting) (8), [@_godiego__](../researchers/_godiego__.md#cross-site-scripting) (6), [@bountywriteups](../researchers/bountywriteups.md#cross-site-scripting) (6), [@lostsec_](../researchers/lostsec_.md#cross-site-scripting) (6), [@a7mad__n1](../researchers/a7mad__n1.md#cross-site-scripting) (5), [@GodfatherOrwa](../researchers/GodfatherOrwa.md#cross-site-scripting) (5), [@_jensec](../researchers/_jensec.md#cross-site-scripting) (4), [@aacle_](../researchers/aacle_.md#cross-site-scripting) (4), [@d00xing](../researchers/d00xing.md#cross-site-scripting) (4), [@hacker_](../researchers/hacker_.md#cross-site-scripting) (4), [@m0chan98](../researchers/m0chan98.md#cross-site-scripting) (4), [@alicanact60](../researchers/alicanact60.md#cross-site-scripting) (3), [@05__Yash](../researchers/05__Yash.md#cross-site-scripting) (2), [@_nnxxrr_](../researchers/_nnxxrr_.md#cross-site-scripting) (2), [@infosec_au](../researchers/infosec_au.md#cross-site-scripting) (2), [@secseth_](../researchers/secseth_.md#cross-site-scripting) (2), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#cross-site-scripting) (2), [@deb_security](../researchers/deb_security.md#cross-site-scripting) (1), [@ide9x](../researchers/ide9x.md#cross-site-scripting) (1), [@n1m0_](../researchers/n1m0_.md#cross-site-scripting) (1), [@Paaastha](../researchers/Paaastha.md#cross-site-scripting) (1), [@rez0__](../researchers/rez0__.md#cross-site-scripting) (1)
