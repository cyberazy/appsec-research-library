# @m0chan98

- **Public profile:** [https://x.com/m0chan98](https://x.com/m0chan98)
- **Focus areas:** Bug-bounty cheatsheet, Azure CDN takeover, file-upload XSS, SPF hijack via missing rate-limit, puredns/dnsgen + Assetnote
- **Items indexed:** 28 (technique: 23, tool: 3, writeup: 2), dated 2019-02-21 to 2026-06-06
- **Public posts reviewed at collection:** 170
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (11), [Subdomain takeover](#subdomain-takeover) (4), [Cross-site scripting](#cross-site-scripting) (4), [Outside the web taxonomy (threat intelligence, malware analysis, Windows/AD)](#outside-the-web-taxonomy-threat-intelligence-malware-analysis-windowsad) (4), [IDOR / BOLA](#idor--bola) (2), [Mobile reversing and hidden endpoints](#mobile-reversing-and-hidden-endpoints) (1), [Information disclosure and secrets](#information-disclosure-and-secrets) (1), [RCE and command injection](#rce-and-command-injection) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **“Golden era” of bounty** (2026-06-06, technique): He disagreed that bug bounty is dying, pointing at how much app and infrastructure exposure is still out there, and called it a golden era: powerful tooling against a very insecure landscape. No specific technique is named. [source](https://x.com/m0chan98/status/2063208148404420674)
- **Mass-reproducible bugs outside OWASP** (2025-06-26, technique): In a reply about “hackbots,” he said automated hunters would only become a real concern once they can find new techniques and vulnerability classes on their own. He attributed his own bug-bounty success to finding mass-reproducible bug types that sit outside the OWASP standards, and thought hunters would be fine as long as bots stay focused on OWASP. (The API truncated the main text; [source](https://x.com/m0chan98/status/1938240032612995468)
- **Stock tools vs WAFs** (2021-09-21, technique): He said a lot of tools will not work “out of the box” and will be dropped immediately by WAFs. Early the next morning, 22 September 2021, he recommended editing hardcoded user-agents or changing the code and rebuilding from source, because he believed some authors do that on purpose. [source](https://x.com/m0chan98/status/1440313191255318530) | [link 1](https://x.com/m0chan98/status/1440352048571043843)
- **Puredns, dnsgen, and Assetnote lists** (2021-06-15, technique): When asked (in a thread with stokfredrik) he said he used puredns and dnsgen with Assetnote lists. That is the entire technique as stated; no command line is in the tweet. [source](https://x.com/m0chan98/status/1404744456327372801)
- **SecurityTrails reverse-NS API** (2021-04-19, technique): He said SecurityTrails has a decent reverse-nameserver API. [source](https://x.com/m0chan98/status/1384106242025562113)
- **Bug-bounty cheatsheet** (2020-09-15, tool): He said he had added various new items from the previous couple of months to his bug-bounty cheatsheet: [https://m0chan.github.io/2019/12/17/Bug-Bounty-Cheetsheet.html](https://m0chan.github.io/2019/12/17/Bug-Bounty-Cheetsheet.html) (filename spelling as published). The API also unwound that URL to `http://blog.m0chan.co.uk/2019/12/17/Bug-Bounty-Cheetsheet.html`. The tweet does not list the new entries; [source](https://x.com/m0chan98/status/1305809798701645829) | [link 1](https://m0chan.github.io/2019/12/17/Bug-Bounty-Cheetsheet.html) | [link 2](http://blog.m0chan.co.uk/2019/12/17/Bug-Bounty-Cheetsheet.html)
- **Project Discovery Chaos API** (2020-08-27, technique): He asked when Chaos API keys would be released publicly. This is a waiting-list question, not a usage guide. [source](https://x.com/m0chan98/status/1298918120971698176)
- **VPS providers** (2020-07-27, tool): He said he used Linode and OVH for most boxes, and that OVH was not the greatest. [source](https://x.com/m0chan98/status/1287764933585895424)
- **Rapid7 Open Data / Athena for DNS recon** (2020-03-09, technique): He said a similar approach had been painful and that he now used “the Athena method,” which costs money but runs queries almost instantly. Seven minutes later he pointed at Rapid7’s write-up on DNS reconnaissance with Rapid7 Open Data and AWS, [https://blog.rapid7.com/2018/10/16/how-to-conduct-dns-reconnaissance-for-02-using-rapid7-open-data-and-aws/](https://blog.rapid7.com/2018/10/16/how-to-conduct-dns-reconnaissan… [source](https://x.com/m0chan98/status/1237052700757549056) | [link 1](https://blog.rapid7.com/2018/10/16/how-to-conduct-dns-reconnaissance-for-02-using-rapid7-open-data-and-aws/) | [link 2](https://x.com/m0chan98/status/1237054516509450247)
- **Program suggestions (2020)** (2020-03-06, technique): When asked for places to start, he suggested Visma on HackerOne, OpsGenie on Bugcrowd, and the Department of Defense program if money was not the priority. [source](https://x.com/m0chan98/status/1235886606340546560)
- **Check the User-Agent; blind vs output** (2020-03-02, technique): In a short troubleshooting reply, he said to check the User-Agent and take it from there, and asked whether any output could be pulled back or whether it was completely blind. The parent context is not in this crawl, so the bug class is not invented. [source](https://x.com/m0chan98/status/1234431330735337472)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **Cloudflare takeovers** (2021-06-20, technique): He replied that a resource looked great but he was pretty sure Cloudflare (takeover, in context of the thread) is not possible. The parent post is not in this crawl, so no extra claims are added. [source](https://x.com/m0chan98/status/1406561448084623361)
- **SPF takeover and missing rate limiting** (2021-06-07, technique): He announced a $13,000 HackerOne bounty (profile link only). The next morning, 8 June 2021, he replied that the issue was an SPF takeover hijack caused by a lack of rate limiting. No further exploit steps are in the tweets. [source](https://x.com/m0chan98/status/1401837927966154752) | [link 1](https://x.com/m0chan98/status/1401925989651947521)
- **Nameserver takeovers** (2020-09-25, technique): In a short reply, he named “Nameserver Takeovers” as the relevant topic. The collected post does not include a method write-up or target details. [source](https://x.com/m0chan98/status/1309465496912265216)
- **Azure CDN takeover write-up** (2020-01-03, technique): He posted a bare link to his write-up on subdomain takeover involving Azure CDN: [https://m0chan.github.io/2019/12/16/Subdomain-Takeover-Azure-CDN.html](https://m0chan.github.io/2019/12/16/Subdomain-Takeover-Azure-CDN.html). The API also unwound that URL to `http://blog.m0chan.co.uk/2019/12/16/Subdomain-Takeover-Azure-CDN.html`. The tweet has no further technical detail; steps are not copied out of the post here. [source](https://x.com/m0chan98/status/1213219154607722502) | [link 1](https://m0chan.github.io/2019/12/16/Subdomain-Takeover-Azure-CDN.html) | [link 2](http://blog.m0chan.co.uk/2019/12/16/Subdomain-Takeover-Azure-CDN.html)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **CSRF header blocking a CORS PoC** (2020-04-21, technique): He asked zseano whether a CSRF header had ever gotten in the way of a standard CORS exploit. At he followed up that it was the only thing stopping a working PoC, and asked if there was a way around it. No bypass is stated in the collected replies, so none is invented here. [source](https://x.com/m0chan98/status/1252527528889257985) | [link 1](https://x.com/m0chan98/status/1252540985399271424)
- **Parsing JS endpoints from a Burp sitemap** (2020-03-04, tool): He asked zseano for a good plugin to parse JavaScript endpoints from a Burp sitemap, because JSLinkFinder was failing him. No replacement tool is named in the collected posts. [source](https://x.com/m0chan98/status/1235166605509828611)
- **Arbitrary file upload to stored XSS** (2020-03-02, technique): He shared a bug-bounty write-up: [https://m0chan.github.io/2020/02/04/Arbitary-File-Upload-Too-Stored-XSS.html](https://m0chan.github.io/2020/02/04/Arbitary-File-Upload-Too-Stored-XSS.html) (path spelling as published). The tweet is only the pointer; exploit steps are not copied from the post here. [source](https://x.com/m0chan98/status/1234488640824381441) | [link 1](https://m0chan.github.io/2020/02/04/Arbitary-File-Upload-Too-Stored-XSS.html)
- **PortSwigger XSS cheatsheets (shares)** (2019-09-26, technique): He posted two PortSwigger links with no extra commentary: [source](https://x.com/m0chan98/status/1177247154223628288) | [link 1](https://portswigger.net/web-security/cross-site-scripting/cheat-sheet) | [link 2](https://portswigger.net/research/one-xss-cheatsheet-to-rule-them-all) | [link 3](https://x.com/m0chan98/status/1178700298694660096)

## Outside the web taxonomy (threat intelligence, malware analysis, Windows/AD)

- **Win32 SEH overflows and egghunters** (2019-08-28, technique): He published part 2 of a Win32 buffer-overflow series, focused on SEH overflows and egghunters, aimed at people studying for OSCE. He said it was not new material. Link: [https://m0chan.github.io/2019/08/21/Win32-Buffer-Overflow-SEH.html](https://m0chan.github.io/2019/08/21/Win32-Buffer-Overflow-SEH.html), also unwound to `http://blog.m0chan.co.uk/2019/08/21/Win32-Buffer-Overflow-SEH.html`. [source](https://x.com/m0chan98/status/1166799076572221440) | [link 1](https://m0chan.github.io/2019/08/21/Win32-Buffer-Overflow-SEH.html) | [link 2](http://blog.m0chan.co.uk/2019/08/21/Win32-Buffer-Overflow-SEH.html)
- **Kerberos 101** (2019-08-05, technique): He said he had spent a week going through Kerberos attack vectors and written a roughly 10,000-word post covering Kerberoast, AS-REP, delegation, and tickets: [https://m0chan.github.io/2019/07/31/How-To-Attack-Kerberos-101.html](https://m0chan.github.io/2019/07/31/How-To-Attack-Kerberos-101.html). [source](https://x.com/m0chan98/status/1158333080970702848) | [link 1](https://m0chan.github.io/2019/07/31/How-To-Attack-Kerberos-101.html) | [link 2](https://x.com/m0chan98/status/1164568239885770754)
- **H4cks resource repo** (2019-07-30, technique): He said he had committed cyber / red-team resources, scripts, docs, and favourite talks to GitHub: [https://github.com/m0chan/h4cks](https://github.com/m0chan/h4cks). [source](https://x.com/m0chan98/status/1156231665724862464) | [link 1](https://github.com/m0chan/h4cks)
- **Evilginx2 experience post** (2019-07-26, technique): He said he had been playing with Evilginx2, which can intercept sessions / 2FA on platforms including Office 365, Outlook, and Facebook, and had written about that experience: [https://m0chan.github.io/Bypassing-2FA-For-Fun-With-Evilginx2](https://m0chan.github.io/Bypassing-2FA-For-Fun-With-Evilginx2). This collection only records the pointer, not a walkthrough. [source](https://x.com/m0chan98/status/1154762704378314752) | [link 1](https://m0chan.github.io/Bypassing-2FA-For-Fun-With-Evilginx2)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Guessable numeric IDs** (2020-07-24, technique): In a related-looking reply, he said an identifier was not a GUID but a pretty easily guessable numeric value. The parent tweet is not in this crawl. [source](https://x.com/m0chan98/status/1286672086048690190)
- **Low-privilege user-ID in a PDF export** (2020-07-23, technique): He described an app with several privilege levels where the lowest level could read full information on all users by changing `{{USERID}}`. The results came back in an exported PDF. [source](https://x.com/m0chan98/status/1286268306505240576)

## Mobile reversing and hidden endpoints

Library page: [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md)

- **Mix of web vs mobile, and time-to-results** (2020-07-08, technique): He said his work was around 75% web and 25% mobile. A minute later he said he had been actively hacking programs for about a year, after about two or three years of lurking, reading, and learning. [source](https://x.com/m0chan98/status/1280803580841254912) | [link 1](https://x.com/m0chan98/status/1280803986719813632)

## Information disclosure and secrets

Library page: [Information disclosure and secrets](../library/info-disclosure-secrets.md)

- **Sam Curry — reading ASP secrets** (2019-07-22, writeup): He shared [https://samcurry.net/reading-asp-secrets-for-17000/](https://samcurry.net/reading-asp-secrets-for-17000/) with no extra commentary. The article is not rewritten here. [source](https://x.com/m0chan98/status/1153322979000049664) | [link 1](https://samcurry.net/reading-asp-secrets-for-17000/)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **Microsoft Edge RCE (Leucosite)** (2019-02-21, writeup): He shared [https://leucosite.com/Microsoft-Edge-RCE/](https://leucosite.com/Microsoft-Edge-RCE/), again with no added detail in the tweet. [source](https://x.com/m0chan98/status/1098620838138601479) | [link 1](https://leucosite.com/Microsoft-Edge-RCE/)
