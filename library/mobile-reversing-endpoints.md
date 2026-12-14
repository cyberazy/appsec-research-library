# Mobile reversing and hidden endpoints

- **Research theme:** Reconnaissance and black-box methodology
- **Scope:** Reversing Android/iOS apps to find internal APIs, secrets and pinning bypasses.
- **Entries:** 24 (2018 to 2026); writeup: 12, technique: 8, tool: 2, research: 1, learning: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Grep DEX strings and apktool output for key/secret/password/URL/Authorization patterns before manual JADX reading.
- Reuse any recovered credential only against in-scope backends, and report the access it grants.
- After decompile, inventory exported components, debug flags, and custom trust managers, not only API URLs.
- A host-override or TrustAllCerts hook in a production app is both a finding and a hint that intercept/setup may be easier than expected.
- In JADX, systematically search for jwt, api version prefixes, secrets, and similar keywords — not only for 'http'.
- Hardcoded credentials recovered from an app can be more than info disclosure; follow them to the backend action they authorize.
- Pair the static pass with a pinning-bypass plan so the same secrets can be used in live API calls.
- Search decompiled clients for hardcoded keys and for custom request-signing or HMAC schemes the website never shows.

## Annotated entries

### Don't ignore mobile apps: decompile and grep for keys, secrets, and URLs

- **Author:** @gustavorobertux | **Date:** 2026-11-20 | **Type:** technique
- **Source:** https://x.com/gustavorobertux/status/2123778402901508597

A short bug-bounty tip: do not ignore mobile apps. Decompile the APK and search DEX strings and unpacked resources for API keys, secrets, passwords, and http URLs, and grep the apktool output for Authorization-related material.

### Hidden mobile JSON field to $6,800 privilege escalation (mass assignment)

- **Author:** @Bug_Breakdown | **Date:** 2026-09-24 | **Type:** writeup
- **Source:** https://x.com/Bug_Breakdown/status/2103173124447723598

This writeup-style post is a clean example of the 'internal field discovered in the app, then reused against the API' pattern. A normal profile-update endpoint (PATCH /api/v2/users/me) bound the entire JSON body onto the backend model with no field allowlist (mass assignment).

### The leftovers live in the API behind the company's mobile app

- **Author:** @theXSSrat | **Date:** 2026-08-01 | **Type:** writeup
- **Source:** https://x.com/theXSSrat/status/2083449525675429921

The XSS Rat's framing matches @_jensec's method closely: most hunters pound the public website, while far fewer look at the API behind the same company's mobile app, even when that API is in scope. That is where leftover, less-reviewed behavior tends to sit.

### Decompile obfuscated APKs and recover Retrofit/OkHttp/GraphQL endpoints

- **Author:** @HexQuant | **Date:** 2026-07-25 | **Type:** technique
- **Source:** https://x.com/HexQuant/status/2081062005943746812

HexQuant describes a recurring obstacle: R8 obfuscation makes manual API-documentation recovery from Android apps slow. The post is also an announcement of a Claude Code skill that drives JADX over APK or XAPK files and tries to extract endpoints without source, targeting Retrofit, OkHttp, and newer stacks such as Ktor and Apollo GraphQL.

### Recovering a hidden API token from React Native Hermes bytecode

- **Author:** @0xMoError | **Date:** 2026-07-19 | **Type:** technique
- **Source:** https://x.com/0xMoError/status/2078823566162706540

During an Android security assessment, the author recovered a Lokalise API token from a React Native app by decompiling Hermes bytecode (not plain Java/DEX strings). The token was not stored in cleartext but was still recoverable with an hbc decompiler.

### SSL pinning bypass on Play Store Android emulators without Frida

- **Author:** @hackermater11 | **Date:** 2026-05-21 | **Type:** writeup
- **Source:** https://x.com/hackermater11/status/2057331012963533099
- **Linked write-up:** http://www.mfumis.com/posts/bypassing-ssl-pinning-on-play-store-avds-without-frida

The author argues that Frida is often painful against modern RASP (runtime application self-protection) and shares a personal method for bypassing SSL pinning on official Play Store Android Virtual Devices without Frida, aimed at mobile bug bounty. The post itself is a pointer to the writeup rather than a full in-thread guide.

### Production APK review: TrustAllCerts, exported components, debug activity

- **Author:** @MetaFinancialAI | **Date:** 2026-04-13 | **Type:** technique
- **Source:** https://x.com/MetaFinancialAI/status/2043709813641601265

Not a bug-bounty payout post, but a public Android-app review that uses the same static-reversing workflow (apktool and JADX on a production APK, package name given as com.mexcpro.

### Android recon for bug bounty: extract APKs, hidden endpoints, and secrets

- **Author:** @androidmalware2 | **Date:** 2025-11-28 | **Type:** writeup
- **Source:** https://x.com/androidmalware2/status/1994327621610430602
- **Linked write-up:** https://www.yeswehack.com/learn-bug-bounty/android-recon-bug-bounty-guide

A widely bookmarked pointer to YesWeHack's 'Android Recon for Bug Bounty' guide. The post summarizes the goal: extract APKs and find hidden endpoints and secrets before exploitation.

### JADX keyword hunting and a hardcoded-credential case that led to RCE

- **Author:** @Omarzzu | **Date:** 2025-10-13 | **Type:** research
- **Source:** https://x.com/Omarzzu/status/1977836305510793356

A course-recap post (Mobile Application Penetration Testing Techniques) that still contains a concrete bounty-relevant case. Topics taught: APK structure (manifest, res, lib), static analysis with JADX, and keyword hunting for values such as jwt, api/v1, and secrets.

### Hunting log: Frida intercept, JADX GraphQL endpoints, new API subdomains

- **Author:** @daffailhamr127 | **Date:** 2025-08-25 | **Type:** writeup
- **Source:** https://x.com/daffailhamr127/status/1959946774111818060

A short, practical log of someone applying this methodology on a live bounty target (no program named). Day 12: first time hacking Android.

### Surgical Frida hooks to extract an mTLS client cert from a hardened banking app

- **Author:** @Tur24Tur | **Date:** 2025-08-19 | **Type:** writeup
- **Source:** https://x.com/Tur24Tur/status/1957906730299306301

A high-signal bounty-hunting writeup about a banking app that stacked Frida detection, root detection, SafetyNet/Play Integrity, runtime hooking checks, and APK tamper protection (the app crashed if repackaged). Aggressive Frida hooks on KeyStore operations triggered anti-hooking on one device but not another, which is what led the authors to change…

### @jensec asks how to intercept Flutter apps with Burp — community answers

- **Author:** @_jensec | **Date:** 2025-08-10 | **Type:** learning
- **Source:** https://x.com/_jensec/status/1954517568368112010

In August 2025, Jenish asked the community how to intercept Flutter-based mobile apps with Burp Suite. Flutter apps often ignore the system HTTP proxy and ship their own TLS stack, so the usual Android 'user CA + Burp' setup fails.

### IDOR in a mobile API: predictable IDs and missing authorization

- **Author:** @NullSecurityX | **Date:** 2025-06-21 | **Type:** writeup
- **Source:** https://x.com/NullSecurityX/status/1936356728246808756

A compact illustration of why mobile APIs found in the app are worth authorization testing. The described pattern: a mobile client calls a route such as `/api/user/<incremental id>`, the server does not re-check that the caller owns that ID, and changing the ID exposes other users' PII, up to account takeover.

### Tool hint from @jensec: JADX decompiler

- **Author:** @_jensec | **Date:** 2025-05-30 | **Type:** tool
- **Source:** https://x.com/_jensec/status/1928349742112596336

Months after the $131k post, the same conversation was still active. @micael_papa replied to @sam_burns_tech and @_jensec that Jenish was 'certainly not telling' how he worked.

### Decompile APK, recover keys, rebuild to bypass pinning, then hit protected APIs

- **Author:** @phth0nus | **Date:** 2025-04-12 | **Type:** writeup
- **Source:** https://x.com/phth0nus/status/1910932752691589504

A first-person bounty-report narrative (program unnamed) that chains static reversing with traffic intercept. The hunter decompiled an APK, found hardcoded API keys, and reversed a custom double-SHA1 authentication signature.

### $500k+ on one HackerOne program: 16% from mobile apps APIs

- **Author:** @_jensec | **Date:** 2025-02-17 | **Type:** writeup
- **Source:** https://x.com/_jensec/status/1891420700940128676

In February 2025, Jenish posted statistics from a single HackerOne program over two years: more than $500k in bounties, 359 reports, 280 paid, 22 duplicates. Severity mix included 23 Critical, 88 High, 168 Medium, and 69 Low.

### Don't skip Android apps: hidden endpoints not visible in the web UI

- **Author:** @Jayesh25 | **Date:** 2024-10-04 | **Type:** technique
- **Source:** https://x.com/Jayesh25/status/1842121989357535445

Jayesh argues that many hunters skip Android apps because they lack confidence, and that this leaves bugs on the table. Mobile clients often call hidden endpoints or API methods that never appear in the website.

### Logical bounty findings via mobile reversing and internal endpoints (~$131k month)

- **Author:** @_jensec | **Date:** 2024-10-02 | **Type:** writeup
- **Source:** https://x.com/_jensec/status/1841529336186180004

This is the source post for this collection. In October 2024, Jenish Sojitra posted that the previous month was his highest bug-bounty month so far: almost $131k paid, 18 rewarded reports, average reward about $7.

### SSL pinning bypass on Android by modifying and rebuilding the APK

- **Author:** @swaroopsy | **Date:** 2024-06-03 | **Type:** technique
- **Source:** https://x.com/swaroopsy/status/1797486086022664639

A short thread intro on bypassing SSL pinning in Android apps so that traffic can be inspected. Swaroop notes that Frida and APK modification are both common options, and this thread focuses on modifying and rebuilding the APK rather than hooking at runtime.

### Find extra web directories and Swagger files by extracting them from the APK

- **Author:** @TodayCyberNews | **Date:** 2023-09-07 | **Type:** technique
- **Source:** https://x.com/TodayCyberNews/status/1699704641272029353

A bug-bounty tips thread on discovering additional directories in a web application. Besides brute-forcing Swagger/OpenAPI files and mining JavaScript, one of the listed sources is the mobile APK: decompile or unpack with JADX or apktool, then grep.

### apkurlgrep: extract endpoints from APK files (example /admin, /merchants)

- **Author:** @0x0SojalSec | **Date:** 2023-05-14 | **Type:** writeup
- **Source:** https://x.com/0x0SojalSec/status/1657806969485553664
- **Linked write-up:** https://github.com/ndelphit/apkurlgrep

SojalSec demonstrates apkurlgrep (by @delphit33 / ndelphit) as a way to pull endpoints out of Android applications without a full manual decompile pass. The example output in the post includes parameterized paths and interesting-looking routes such as `/admin` and `/merchants`.

### reFlutter: reverse-engineering and certificate-pinning bypass for Flutter apps

- **Author:** @payloadartist | **Date:** 2022-05-22 | **Type:** writeup
- **Source:** https://x.com/payloadartist/status/1528449409629175808
- **Linked write-up:** https://github.com/Impact-I/reFlutter

An earlier announcement-style post for reFlutter, a reverse-engineering framework for Flutter applications that can also bypass some Flutter certificate-pinning implementations, useful for both Android and iOS app testing. This is the tool most often named in the later @_jensec Flutter/Burp thread (August 2025) and is the usual first stop when a target's…

### SSL pinning bypass with Frida, recommended as an Android bounty resource

- **Author:** @Fozisimi143 | **Date:** 2021-12-16 | **Type:** technique
- **Source:** https://x.com/Fozisimi143/status/1471446028163428353

A short recommendation of a 'SSL pinning bypass by Frida' resource, explicitly framed as useful for Android penetration testing and bug bounty. It does not add a new technique beyond 'use Frida to unpin', but it is an early, widely liked pointer that hunters circulated for the intercept step of mobile-API work.

### Diggy: extract endpoints from APK files

- **Author:** @s0md3v | **Date:** 2018-05-02 | **Type:** tool
- **Source:** https://x.com/s0md3v/status/991728988794929152

An early, short pointer from s0md3v to his tool Diggy, which extracts endpoints from APK files. The same tool was also circulated by @PentestToolz in April 2018 (https://x.

## Techniques shared by tracked researchers

20 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@_jensec](../researchers/_jensec.md#mobile-reversing-and-hidden-endpoints) (4), [@bountywriteups](../researchers/bountywriteups.md#mobile-reversing-and-hidden-endpoints) (3), [@zseano](../researchers/zseano.md#mobile-reversing-and-hidden-endpoints) (3), [@05__Yash](../researchers/05__Yash.md#mobile-reversing-and-hidden-endpoints) (2), [@aacle_](../researchers/aacle_.md#mobile-reversing-and-hidden-endpoints) (2), [@mdp_sec](../researchers/mdp_sec.md#mobile-reversing-and-hidden-endpoints) (2), [@lostsec_](../researchers/lostsec_.md#mobile-reversing-and-hidden-endpoints) (1), [@m0chan98](../researchers/m0chan98.md#mobile-reversing-and-hidden-endpoints) (1), [@Paaastha](../researchers/Paaastha.md#mobile-reversing-and-hidden-endpoints) (1), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#mobile-reversing-and-hidden-endpoints) (1)
