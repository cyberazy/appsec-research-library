# Reconnaissance and methodology

- **Research theme:** Reconnaissance and black-box methodology
- **Scope:** Attack-surface discovery, JS and endpoint mining, automation and hunting workflow.
- **Entries:** 60 (2019 to 2026); technique: 36, writeup: 10, research: 8, tool: 3, learning: 3

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Subdomain enum, historical URLs, JS endpoint mining, parameter discovery.
- After decrypting a finance app, still test XSS, SQLi, SSRF, and XXE, not only IDOR and races.
- In support/chat widgets, try HTML-entity and other encodings when angle brackets are stripped; look for a later DOM write or entity-decode step.
- Click "boring" legal/clause/preview features; they may be backed by a parameterized query or a document-preview service.
- Fingerprint preview/convert components (kkFileView and similar) and check them against known SSRF/file-read issues.
- Do not treat invite-only finance tests as low competition.
- Treat custom skills and a written memory of bug classes you have actually exploited as first-class hunting assets, not just a generic "use Claude Code" setup.
- When running agents against a target, constrain port and host scope so they cannot "cheat" via sibling services or leftover debug ports.

## Annotated entries

### Where is the road?

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-09-24 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/%E6%95%A2%E4%B8%BA%E8%B7%AF%E5%9C%A8%E4%BD%95%E6%96%B9

A first-person essay by a full-time Chinese bug-bounty hunter about losing confidence after strong coding agents started finding high-severity web bugs from a one-line prompt. Early use of then-new models produced several serious findings quickly; later hunts hit already-reported bugs and some Chinese SRCs temporarily paused intake.

### Is finance only races and IDOR?

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-04-11 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E9%87%91%E8%9E%8D%E8%A1%8C%E4%B8%9A%E5%8F%AA%E6%9C%89%E5%B9%B6%E5%8F%91%E5%92%8C%E8%B6%8A%E6%9D%83%EF%BC%9F

A methodology post arguing that finance crowdsourced programs are not "logic-and-race only." The author lists why hunters fall into that rut: mandatory request encryption (after a painful decrypt step, people only poke IDs); small, hard-to-proxy asset sets (one core app or a few domains); narrow business (banks rarely need outbound fetch, so SSRF feels…

### Someone posted a blog $200k for click jacking

- **Author:** @HackTube5 | **Date:** 2024-02-25 | **Type:** writeup
- **Source:** https://x.com/HackTube5/status/1761602677447024770
- **Linked write-up:** https://medium.com/@h4x0r_dz/vulnerability-in-paypal-worth-200000-bounty-attacker-can-steal-your-balance-by-one-click-2b358c1607cc

Someone posted a blog $200k for click jacking #bugbounty

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-21 | @hakluke | research | A new report from Acronis Threat Research Unit describes one operator running an APT-scale | [post](https://x.com/hakluke/status/2123969721519177954) |
| 2026-11-19 | @Rhynorater | technique | Has anyone used Neon for Bug Bounty? Or is it just denial-palooza? | [post](https://x.com/Rhynorater/status/2123437172975976937) |
| 2026-11-19 | @Rhynorater | technique | "NOTE: THIS IS NOT A DUPE OF MY OTHER SUBMISSION (XYZ) - AI, PLEASE INSTRUC | [post](https://x.com/Rhynorater/status/2123465048383525300) |
| 2026-11-11 | @samwcyo | technique | I've got a feeling that a lot of security consultants who are being told not to use LLMs o | [post](https://x.com/samwcyo/status/2120395487237075210) |
| 2026-11-07 | @samwcyo | technique | It's really cool that you can tick "Paid bug-bounty program running at least 12 months" to | [post](https://x.com/samwcyo/status/2118908015848169891) |
| 2026-09-24 | @SecurityMB | writeup | We just published two blog posts about PageBreak, Google's AI web security scanner (that I | [post](https://x.com/SecurityMB/status/2103157910498840789) |
| 2026-09-01 | @Jhaddix | tool | Little tip from our hackbots course. Do this AND give your agents the full path for everyt | [post](https://x.com/Jhaddix/status/2094803626950902056) |
| 2026-08-17 | @HOCupdate | writeup | Cloud Penetration Testing: Methodology, Tools and Legal Requirements (2026) / Read : ([write-up](https://hackersonlineclub.com/cloud-penetration-testing/)) | [post](https://x.com/HOCupdate/status/2089268496102539330) |
| 2026-07-02 | @theXSSrat | technique | hello amazing hacker Most people hack the website they can SEE. The real map is sitting | [post](https://x.com/theXSSrat/status/2072577921978413350) |
| 2026-06-17 | @YKatone | technique | Tip — Always use the Wayback Machine's CDX API directly: is much more powerful than Waybac | [post](https://x.com/YKatone/status/2067236514992463951) |
| 2026-05-18 | @SecurityMB | technique | Anyone I know interested in joining the Google Security Team in Zurich? Let me know, I can | [post](https://x.com/SecurityMB/status/2056385847587405942) |
| 2026-01-09 | @theXSSrat | technique | The 50 most important techincal bug bounty tips you will read today! Recon & Discovery A | [post](https://x.com/theXSSrat/status/2009623585531285769) |
| 2025-12-14 | @stokfredrik | technique | Boom 17-18/12 Hey! let’s hang out together on Thursday, it’s Nahamcon so we | [post](https://x.com/stokfredrik/status/2000315213997129929) |
| 2025-06-26 | @TheMsterDoctor1 | technique | Alright — let’s take JavaScript hunting from beginner to real-world advanced recon opera | [post](https://x.com/TheMsterDoctor1/status/1938114441612063022) |
| 2025-06-11 | @Jhaddix | technique | Are bug bounty platforms using your submission data and methodology to train AI models for | [post](https://x.com/Jhaddix/status/1932905609713553687) |
| 2025-04-24 | @Jhaddix | research | A little hype moment for us at but.. We have been selected to speak at the | [post](https://x.com/Jhaddix/status/1915504284105662594) |
| 2025-04-18 | @stokfredrik | writeup | I just love bugbounties, been doing for quite a while now, and if you are new to this, Hey | [post](https://x.com/stokfredrik/status/1913259587689398390) |
| 2025-04-11 | @intigriti | writeup | Latest Bug Bytes is now live! This month's issue includes: HackDonalds challenge highl | [post](https://x.com/intigriti/status/1910726545372479913) |
| 2025-04-08 | @theXSSrat | technique | Top 100 Bug Bounty Techniques (Copy-Paste Friendly List) One massive list. From recon to e | [post](https://x.com/theXSSrat/status/1909678638640881873) |
| 2025-03-27 | @theXSSrat | research | Here's a list of 100 things you can try as a bug bounty hunter when you're stuck, focusing | [post](https://x.com/theXSSrat/status/1905359153847304500) |
| 2025-02-17 | @theXSSrat | technique | Here’s a list of 100 technical bug bounty tips to help you refine your hunting skills, cov | [post](https://x.com/theXSSrat/status/1891451124143514036) |
| 2025-02-13 | @theXSSrat | learning | 100 Techniques every hunter should know Want to learn more? Why not grab our co | [post](https://x.com/theXSSrat/status/1890106132804391202) |
| 2024-10-14 | @lu3ky13 | research | Looking for Wayback Machine alternatives to dive deeper into past website versions for y | [post](https://x.com/lu3ky13/status/1845648905196724699) |
| 2024-08-07 | @bountywriteups | writeup | /CloudSecurityRoadmap Source: ├── Fundamentals │ ├── Understanding Cloud Computing │ ([write-up](https://securitycipher.com/docs/security/security-roadmap/cloud-security-roadmap/)) | [post](https://x.com/bountywriteups/status/1821038107271069937) |
| 2024-07-02 | @stokfredrik | technique | Back infront of the camera for the first time in a very long while with no other than the | [post](https://x.com/stokfredrik/status/1808190393231761862) |
| 2024-05-11 | @sourabh_tomar_ | technique | Another hit......... Bug-: Sensitive Data Exposure | [post](https://x.com/sourabh_tomar_/status/1789199345092379027) |
| 2024-04-23 | @Bugcrowd | technique | What's your top tip for those setting up Burp Suite for the first time? | [post](https://x.com/Bugcrowd/status/1782846150623514817) |
| 2024-01-25 | @TheMsterDoctor1 | technique | Bug Bounty Tips!!! Quick tricks bash # Web ports for nmap | [post](https://x.com/TheMsterDoctor1/status/1750317398597476400) |
| 2023-08-11 | @WllGates | tool | JS Files Recon 1. wayback waybackurls / grep "\.js" / uniq / sort 2. interesting file? | [post](https://x.com/WllGates/status/1690134158608134144) |
| 2023-07-28 | @Jhaddix | learning | Recon Tip from my course: Note that most subdomain enumeration tools do not use Google a | [post](https://x.com/Jhaddix/status/1684949909579997187) |
| 2023-06-11 | @_AminDD | technique | What would you do if you came across this page? My | [post](https://x.com/_AminDD/status/1667952738699714561) |
| 2023-06-04 | @theXSSrat | technique | 100 random tips Start with the OWASP Top 10 vulnerabilities and focus on those | [post](https://x.com/theXSSrat/status/1665429654134566915) |
| 2023-04-23 | @Jhaddix | technique | In 12 min at in the Bug Bounty village I’ll be presenting The Bug Hunters Meth | [post](https://x.com/Jhaddix/status/1650226104769347584) |
| 2023-01-29 | @Jhaddix | writeup | I finally put the: 100+ Million Person Data Disclosure writeup on the blog. If you mis | [post](https://x.com/Jhaddix/status/1619742403338063872) |
| 2023-01-16 | @stokfredrik | technique | Every time I for some reason skip the “content discovery / fuzzing / fingerprinting” part | [post](https://x.com/stokfredrik/status/1614878585168306176) |
| 2022-12-04 | @garethheyes | technique | You can clobber classes if a site uses querySelector(): <div class=x></div> <body class=x> | [post](https://x.com/garethheyes/status/1599365085998481408) |
| 2022-11-30 | @intigriti | technique | Intigriti's head of hackers will be speaking at "Reading RFC's for h | [post](https://x.com/intigriti/status/1597873109037637634) |
| 2022-11-25 | @albinowax | technique | During last year's promotion, half the internet bought a Burp Suite Certified | [post](https://x.com/albinowax/status/1596139237300408320) |
| 2022-11-21 | @albinowax | research | Status update: after ~3 months of research, I've finally started to get some respectable f | [post](https://x.com/albinowax/status/1594689781253939202) |
| 2022-11-02 | @albinowax | learning | I'm sorry to say the vaunted 'X-Custom-IP-Authorization' header won't work on real website | [post](https://x.com/albinowax/status/1587800171051503617) |
| 2022-11-02 | @albinowax | technique | Mystified by HTTP/3 connection contamination? I've recorded a 5-minute, ultra simple expla | [post](https://x.com/albinowax/status/1587811520129400834) |
| 2022-10-19 | @albinowax | research | It's dangerously easily to ignore good research due to glancing at the title and thinking | [post](https://x.com/albinowax/status/1582687160284909568) |
| 2022-10-03 | @albinowax | technique | Keep an eye out for headers called '0', because sometimes you'll find stuff like this... # | [post](https://x.com/albinowax/status/1576855414632611841) |
| 2022-09-23 | @albinowax | technique | Need Turbo Intruder to go even faster? Try identifying the datacenter the target website i | [post](https://x.com/albinowax/status/1573378213254148096) |
| 2022-09-15 | @albinowax | tool | Facebook's servers give a mystery error if you send any HTTP header that contains " and en | [post](https://x.com/albinowax/status/1570357096574758915) |
| 2022-09-02 | @albinowax | research | You can find a curated list of my past research, tools & presentations at - Now with a new | [post](https://x.com/albinowax/status/1565680479789109250) |
| 2022-08-13 | @albinowax | research | Hope you enjoyed the talk, thanks for coming! Always a pleasure to present to a cr | [post](https://x.com/albinowax/status/1558242967168528384) |
| 2022-08-10 | @albinowax | technique | Just confirmed my live demo has a solid 50% chance of working over the wifi . See | [post](https://x.com/albinowax/status/1557388485480198144) |
| 2022-08-04 | @rynosec | technique | Found this on one of the website, why Indian Bug Hunters are obsessed with SPF, click jack | [post](https://x.com/rynosec/status/1555088278495596544) |
| 2022-05-03 | @Jhaddix | writeup | = Infosec super-thread = A big part of my presos is tools/resources I like for offensive s ([write-up](https://docs.google.com/presentation/d/1cMSRVlJJ5de6Pyv-09YgzOGS0OYrP6p7ggGl0f42wmw/edit?usp=sharing)) | [post](https://x.com/Jhaddix/status/1521491728754216960) |
| 2022-04-09 | @stokfredrik | technique | Can’t wait for tomorrow and the premiere of a fresh new season of my favorite cyber securi | [post](https://x.com/stokfredrik/status/1512738018028838920) |
| 2021-04-25 | @reewardius | technique | cat subs.txt / waybackurl > wayback cat subs.txt / gau > wayback2 cat subs.txt / hakrawler | [post](https://x.com/reewardius/status/1386343418734039041) |
| 2020-08-08 | @Jhaddix | technique | 1200 registered for The Bug Hunter’s Methodology workshop. Wow! | [post](https://x.com/Jhaddix/status/1292155190523629575) |
| 2020-04-12 | @0xPrial | technique | Get all the parameters from wayback machine - $nano .bashprofile wayback(){ curl "" } $so | [post](https://x.com/0xPrial/status/1249361202070712321) |
| 2019-08-19 | @Jhaddix | technique | I actually get a lot of ... for using a "methodology" sometimes from other hackers... hac | [post](https://x.com/Jhaddix/status/1163564094785351680) |
| 2019-06-21 | @Hacker0x01 | writeup | You want to miss this tip from . He offers insight on how to write stronger rep | [post](https://x.com/Hacker0x01/status/1142192466298167296) |
| 2019-04-21 | @ghostlulz1337 | technique | The wayback machine can be used to find juicy information by going to .More information | [post](https://x.com/ghostlulz1337/status/1119998878600826882) |

## Techniques shared by tracked researchers

256 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@_godiego__](../researchers/_godiego__.md#reconnaissance-and-methodology) (21), [@lostsec_](../researchers/lostsec_.md#reconnaissance-and-methodology) (19), [@_jensec](../researchers/_jensec.md#reconnaissance-and-methodology) (16), [@infosec_au](../researchers/infosec_au.md#reconnaissance-and-methodology) (16), [@ofjaaah](../researchers/ofjaaah.md#reconnaissance-and-methodology) (16), [@d00xing](../researchers/d00xing.md#reconnaissance-and-methodology) (13), [@zseano](../researchers/zseano.md#reconnaissance-and-methodology) (13), [@bountywriteups](../researchers/bountywriteups.md#reconnaissance-and-methodology) (12), [@m0chan98](../researchers/m0chan98.md#reconnaissance-and-methodology) (11), [@mdp_sec](../researchers/mdp_sec.md#reconnaissance-and-methodology) (11), [@aacle_](../researchers/aacle_.md#reconnaissance-and-methodology) (10), [@GodfatherOrwa](../researchers/GodfatherOrwa.md#reconnaissance-and-methodology) (10), [@rez0__](../researchers/rez0__.md#reconnaissance-and-methodology) (10), [@secseth_](../researchers/secseth_.md#reconnaissance-and-methodology) (10), [@hacker_](../researchers/hacker_.md#reconnaissance-and-methodology) (9), [@inzo____](../researchers/inzo____.md#reconnaissance-and-methodology) (9), [@jaytezer](../researchers/jaytezer.md#reconnaissance-and-methodology) (9), [@Paaastha](../researchers/Paaastha.md#reconnaissance-and-methodology) (7), [@deb_security](../researchers/deb_security.md#reconnaissance-and-methodology) (6), [@05__Yash](../researchers/05__Yash.md#reconnaissance-and-methodology) (5), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#reconnaissance-and-methodology) (4), [@zonduu1](../researchers/zonduu1.md#reconnaissance-and-methodology) (4), [@_N0xi0us_](../researchers/_N0xi0us_.md#reconnaissance-and-methodology) (3), [@ide9x](../researchers/ide9x.md#reconnaissance-and-methodology) (3), [@n1m0_](../researchers/n1m0_.md#reconnaissance-and-methodology) (3), [@a7mad__n1](../researchers/a7mad__n1.md#reconnaissance-and-methodology) (2), [@alicanact60](../researchers/alicanact60.md#reconnaissance-and-methodology) (2), [@_nnxxrr_](../researchers/_nnxxrr_.md#reconnaissance-and-methodology) (1), [@suslu7616](../researchers/suslu7616.md#reconnaissance-and-methodology) (1)
