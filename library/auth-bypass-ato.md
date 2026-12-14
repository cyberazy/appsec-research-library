# Authentication bypass and account takeover

- **Research theme:** Authentication, authorization and logic
- **Scope:** 2FA/MFA bypass, OAuth and JWT flaws, password-reset abuse and account takeover chains.
- **Entries:** 40 (2020 to 2026); writeup: 20, technique: 14, research: 3, learning: 1, advisory: 1, tool: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Test password-reset binding, host-header reset poisoning, OAuth redirect_uri, JWT alg/none/confusion, 2FA/MFA skip, pre-2FA session issuance.
- For every startsWith / equals / `*` / `**` / regex rule, try trailing slashes, `/;`, `/..;`, extra suffixes, and encoded line breaks.
- Map both the filter's view of the URI and the DispatcherServlet's view.
- When `/admin` is protected but `/admin/` or `/admin.json` is not, treat that as a finding if the same controller serves it.
- For every JWT, test: embedded JWK, JKU to your JWKS, kid traversal to empty/null key material or a file you control, and RS256-to-HS256 confusion.
- If JWKS is public, try confusion first; if not, recover the public key from observed tokens.
- Always change sub (or role claims) and verify a privileged response, not only a changed signature.
- Compare interceptor predicates (`startsWith`, `equals`, regex) with Spring's actual mapping after decoding, semicolon, and extra slashes.

## Annotated entries

### Spring Boot interceptor tips

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-07-17 | **Type:** research
- **Source:** https://blog.chain0x0.com/blog/Spring%20boot%E6%8B%A6%E6%88%AA%E5%99%A8%E7%9A%84%E5%B0%8Ftips

Two practical notes on Spring interceptors. **URL-encoding bypass.

### Java path-matching authorization bypasses

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/java%E8%B7%AF%E5%8C%B9%E9%85%8D%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87

A compact matrix of Java authorization bypasses when the security matcher and the servlet container disagree about the path. **Custom filter** - Equals-check on `/admin`: a trailing slash (`/admin/`) may miss the check and still hit the resource.

### JWT Burp lab writeup

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/jwt%20burp%20lab%20writeup

Click-by-click notes for five PortSwigger JWT labs using a Burp JWT extension (screenshots of installing the add-on, generating keys, and signing). 1.

### Here is my first writeup link about 2FA bypass I posted recently:)

- **Author:** @roohaa_n | **Date:** 2023-09-20 | **Type:** writeup
- **Source:** https://x.com/roohaa_n/status/1704384912885989640
- **Linked write-up:** https://roohaan.medium.com/tricky-2fa-bypass-leads-to-4-digit-bounty-3a148bc7d4a

Here is my first writeup link about 2FA bypass I posted recently:) #BugBounty #bugbountytips #infosec #Tips #hacker #CyberSecurity

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-06 | @yogsec | technique | Bug Bounty Tip: Broken Authentication via Password Reset Token Leakage in Auth Flow Look f | [post](https://x.com/yogsec/status/2118514134434316482) |
| 2026-08-04 | @DsokeyyV | learning | Real-world scenario 1: (JWT Led to 2FA Bypass) | [post](https://x.com/DsokeyyV/status/2084616342603203028) |
| 2026-07-18 | @whotfbunny | research | Advanced Bug Bounty Tip: JWT algorithm confusion isn't dead. Most researchers stop after | [post](https://x.com/whotfbunny/status/2078550134754095323) |
| 2026-06-07 | @rootxvishal | technique | Day 25 / 30 — JWT ATTACKS — TOOLS + TECHNIQUES Tools: → jwttool () — → JSON Web T | [post](https://x.com/rootxvishal/status/2063527097415655493) |
| 2026-04-19 | @WebSecAcademy | writeup | Full account takeover via 2FA bypass! Follow along as we perform a 2FA bypass against Carl ([write-up](https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-broken-logic)) | [post](https://x.com/WebSecAcademy/status/2045797662088106162) |
| 2026-04-17 | @whoareme33 | writeup | Chained CSPT into full account takeover using a 2FA bypass technique I hadn't seen used in ([write-up](https://whoareme.com/blog/cspt-account-takeover-2fa-bypass/)) | [post](https://x.com/whoareme33/status/2045229464779456679) |
| 2026-03-25 | @bugbountywizard | writeup | How I Found a Critical Account Takeover (ATO) Vulnerability in a Password Reset Flow by Fe | [post](https://x.com/bugbountywizard/status/2036638415157166092) |
| 2026-02-27 | @ashoKumar89 | technique | This is possible only if the JWT is not properly verified. JWT payload is just | [post](https://x.com/ashoKumar89/status/2027325534548762739) |
| 2026-02-26 | @ctbbpodcast | technique | Episode 163 HackerNotes TLDR — ►⠀Parser differentials: duplicate JSON keys or double Autho | [post](https://x.com/ctbbpodcast/status/2026976792095977940) |
| 2026-01-26 | @infinitelogins | research | A new AI research safe harbor framework published by HackerOne and multiple new LLM-adjace | [post](https://x.com/infinitelogins/status/2015786991724478729) |
| 2026-01-16 | @rgjny_ | writeup | $X,XXX / 2FA Bypass Found an OAuth endpoint in an app where 2FA was not enforced under s ([write-up](https://rgjny.me)) | [post](https://x.com/rgjny_/status/2012037081938477380) |
| 2025-09-17 | @tsxninja200 | writeup | 2Fa Bypass Writeup Here ! Thank You !! ([write-up](https://infosecwriteups.com/2fa-bypass-via-request-handling-flaw-e4cf21bb4c55)) | [post](https://x.com/tsxninja200/status/1968213793475080200) |
| 2025-08-24 | @KhaledAhmed107 | writeup | My first writeup. I found 5 OAuth misconfigurations in public programs on Bugcrowd that co | [post](https://x.com/KhaledAhmed107/status/1959558811951178179) |
| 2025-06-27 | @0xOverlord_ | writeup | Hi everyone New Writeup about One of the first bugs I found — a misconfigured OAuth flow t | [post](https://x.com/0xOverlord_/status/1938673049034797310) |
| 2025-06-26 | @bountywriteups | technique | How to Exploit Account Takeover via Password Reset Flaw | [post](https://x.com/bountywriteups/status/1938192557323804802) |
| 2025-04-23 | @theXSSrat | technique | 100 web app exploits for hunters === Authentication & Authorization === 1. User | [post](https://x.com/theXSSrat/status/1914997624886661523) |
| 2025-02-14 | @YShahinzadeh | writeup | CSS Data Exfiltration leads to Account Takeover (2x$4850 in two different routes). the inp | [post](https://x.com/YShahinzadeh/status/1890432250967154919) |
| 2025-02-08 | @bountywriteups | writeup | Just a Writeup about 2FA Bypass at a Private Program :) ([write-up](https://0xoverlord.medium.com/just-a-writeup-about-2fa-bypass-at-a-private-program-509238a0a3a1?source=rss------bug_bounty-5)) | [post](https://x.com/bountywriteups/status/1888364030986698927) |
| 2024-12-21 | @impratikdabhi | writeup | Read “2FA Bypass via OAuth Linking“ by Sharat Kaikolamthuruthil on Medium: ([write-up](https://medium.com/@sharp488/2fa-bypass-via-oauth-linking-c8a640519ae8)) | [post](https://x.com/impratikdabhi/status/1870526172540633413) |
| 2024-09-06 | @bountywriteups | writeup | $12000 3 Critical 0-click TikTok Account Takeover Vulnerabilities, 2FA bypass & more sec ([write-up](https://vojtechcekal.medium.com/12000-3-critical-0-click-tiktok-account-takeover-vulnerabilities-2fa-bypass-more-security-78554827cfc3?source=rss------bug_bounty-5)) | [post](https://x.com/bountywriteups/status/1832012648164073557) |
| 2024-06-23 | @cybernetic_res | writeup | Account Takeover - Password Reset Poisioning Leads To Token Theft Credit: | [post](https://x.com/cybernetic_res/status/1804973432641310878) |
| 2024-04-19 | @Bug_X_hunter | writeup | Random account takeover via misconfigured OAuth Writeup : | [post](https://x.com/Bug_X_hunter/status/1781178672835408040) |
| 2024-03-17 | @ctbbpodcast | technique | Here's a weird bug for y'all! discovered a bug in an OAuth flow where sending con | [post](https://x.com/ctbbpodcast/status/1769427269204705576) |
| 2024-01-16 | @buffaloverflow | advisory | I reproduced the full chain of Ivanti Connect Secure CVE-2023-46805 (auth bypass) + CVE-20 | [post](https://x.com/buffaloverflow/status/1747245319425786027) |
| 2023-11-27 | @bugbounty0 | writeup | 2FA bypass techniques Pre-Denial Of Service (set-up 2FA ([write-up](https://medium.com/@kalvik/pre-denial-of-service-set-up-2fa-on-unverified-account-8399af52ea2d)) | [post](https://x.com/bugbounty0/status/1729112261992878330) |
| 2023-08-10 | @3nc0d3dGuY | writeup | I just finished the writeup for my 2FA bypass report, which was paid 5.5k$. Here's the lin ([write-up](https://rashahacks.com/5000-for-easy-2fa-bypass/)) | [post](https://x.com/3nc0d3dGuY/status/1689663853339308032) |
| 2023-01-06 | @RootxRavi | technique | Account Takeover Tricks via Password Reset | [post](https://x.com/RootxRavi/status/1611249825546407937) |
| 2022-11-30 | @samwcyo | technique | It returned "200 OK" and returned a bearer token! This was exciting, we were generating so | [post](https://x.com/samwcyo/status/1597792145691246593) |
| 2022-11-30 | @samwcyo | technique | With the account takeover, you could access everything on the user’s SiriusXM | [post](https://x.com/samwcyo/status/1597819277436162050) |
| 2022-09-08 | @bugbounty0 | writeup | 2FA Bypass via Google Identity & OAuth Login ([write-up](https://medium.com/@sharp488/2fa-bypass-via-google-identity-oauth-login-6c991ac837af)) | [post](https://x.com/bugbounty0/status/1567819912466563073) |
| 2021-12-28 | @daffainfo | tool | A simple website to guess API Key / OAuth Token When you do pentest / Github recon and fin | [post](https://x.com/daffainfo/status/1475725873575698437) |
| 2021-02-20 | @sivanesh_hacker | technique | 2FA bypass :- 1) Create account and enable 2FA. 2)Now add your social account in profile 3 | [post](https://x.com/sivanesh_hacker/status/1363084774206758912) |
| 2020-10-10 | @cry__pto | writeup | Red Team: How to embed Golang tools in C#: 2FA Bypass Techniques — Only Checklists Hacking ([write-up](https://medium.com/@shantanukhande/red-team-how-to-embed-golang-tools-in-c-e269bf33876a)) | [post](https://x.com/cry__pto/status/1314825423369523201) |
| 2020-08-22 | @chiraggupta8769 | technique | Account takeover using password reset By | [post](https://x.com/chiraggupta8769/status/1297102892135063552) |
| 2020-06-24 | @zonduu1 | technique | Yesterday I used this payload to bypass IE11 XSS filter/WAF. And got a nice IE11 only XSS | [post](https://x.com/zonduu1/status/1275853604914692096) |
| 2020-04-22 | @iambharat18 | technique | Bug: 2FA Bypass->Account Takeover -- Sometimes | [post](https://x.com/iambharat18/status/1252875115953418242) |

## Techniques shared by tracked researchers

77 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@bountywriteups](../researchers/bountywriteups.md#authentication-bypass-and-account-takeover) (15), [@infosec_au](../researchers/infosec_au.md#authentication-bypass-and-account-takeover) (12), [@aacle_](../researchers/aacle_.md#authentication-bypass-and-account-takeover) (10), [@GodfatherOrwa](../researchers/GodfatherOrwa.md#authentication-bypass-and-account-takeover) (8), [@suslu7616](../researchers/suslu7616.md#authentication-bypass-and-account-takeover) (5), [@d00xing](../researchers/d00xing.md#authentication-bypass-and-account-takeover) (4), [@_jensec](../researchers/_jensec.md#authentication-bypass-and-account-takeover) (3), [@a7mad__n1](../researchers/a7mad__n1.md#authentication-bypass-and-account-takeover) (3), [@mdp_sec](../researchers/mdp_sec.md#authentication-bypass-and-account-takeover) (3), [@_godiego__](../researchers/_godiego__.md#authentication-bypass-and-account-takeover) (2), [@hacker_](../researchers/hacker_.md#authentication-bypass-and-account-takeover) (2), [@inzo____](../researchers/inzo____.md#authentication-bypass-and-account-takeover) (2), [@Paaastha](../researchers/Paaastha.md#authentication-bypass-and-account-takeover) (2), [@zseano](../researchers/zseano.md#authentication-bypass-and-account-takeover) (2), [@_nnxxrr_](../researchers/_nnxxrr_.md#authentication-bypass-and-account-takeover) (1), [@ide9x](../researchers/ide9x.md#authentication-bypass-and-account-takeover) (1), [@lostsec_](../researchers/lostsec_.md#authentication-bypass-and-account-takeover) (1), [@xssdoctor](../researchers/xssdoctor.md#authentication-bypass-and-account-takeover) (1)
