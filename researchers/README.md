# Researcher perspective

A second view of the same research space: instead of starting from a vulnerability class, start from the practitioners. This section follows 31 public bug bounty and security researcher accounts on X and indexes 873 techniques, tools and write-ups they shared, each summarised in my own words and mapped onto the [library taxonomy](../README.md#taxonomy).

Why a second dimension? Category pages show *what* is known about a bug class. Researcher pages show *how* individual practitioners actually work: which classes they return to, how their methods change over time (for example the shift toward AI-assisted hunting in 2025 and 2026), and which tricks travel between people.

[Back to the library index](../README.md)

## Researchers

| Researcher | Focus areas (my summary) | Items | Period | Main classes |
| --- | --- | ---: | --- | --- |
| [@05__Yash](05__Yash.md) ([X](https://x.com/05__Yash)) | iOS+Burp proxy guide, no-jailbreak iOS testing, reFlutter, logout POST-to-GET, X-Forwarded-Host | 11 | 2021 to 2025 | [Reconnaissance and methodology](../library/recon-methodology.md), [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md), [Cross-site scripting](../library/xss.md) |
| [@_godiego__](_godiego__.md) ([X](https://x.com/_godiego__)) | Azure/Beanstalk takeover PoCs, overwritten-JS XSS, h1-templates, GitHub token rate-limit, Firefox captive-portal Burp tip | 41 | 2018 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Cross-site scripting](../library/xss.md), [Subdomain takeover](../library/subdomain-takeover.md) |
| [@_jensec](_jensec.md) ([X](https://x.com/_jensec)) | Mobile reversing, Firebase/CORS, Debug:true, AI prompt injection | 59 | 2018 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [IDOR / BOLA](../library/idor-bola.md) |
| [@_N0xi0us_](_N0xi0us_.md) ([X](https://x.com/_N0xi0us_)) | First-month manual/wordlist/OSINT takeaways, Bugcrowd N/A + AI-slop critique, Google AI Overview poisoning | 6 | 2020 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [File upload](../library/file-upload.md) |
| [@_nnxxrr_](_nnxxrr_.md) ([X](https://x.com/_nnxxrr_)) | Form-field XSS this.id spray, amr_id IDOR, banned-user 403 vs 200, Kibana CVE-2026-0543 | 8 | 2024 to 2026 | [IDOR / BOLA](../library/idor-bola.md), [Cross-site scripting](../library/xss.md), [Cross-site request forgery](../library/csrf.md) |
| [@a7mad__n1](a7mad__n1.md) ([X](https://x.com/a7mad__n1)) | Email-param XSS, default login pairs, PHP list[select] SQLi | 27 | 2023 to 2026 | [Business logic flaws](../library/business-logic.md), [Cross-site scripting](../library/xss.md), [SQL injection](../library/sqli.md) |
| [@aacle_](aacle_.md) ([X](https://x.com/aacle_)) | Cache poisoning / XFH parse splits, GCP metadata SSRF, JSON ATO, AI deny-agent | 63 | 2022 to 2026 | [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md), [Reconnaissance and methodology](../library/recon-methodology.md) |
| [@alicanact60](alicanact60.md) ([X](https://x.com/alicanact60)) | Akamai WAF HPP+double-encode XSS, open-redirect IP/allowlist bypasses, CSP-bypass XSS write-up, H1 invitations + Automattic IDOR, 2026 high/crit vs AI slop | 5 | 2018 to 2021 | [Cross-site scripting](../library/xss.md), [Reconnaissance and methodology](../library/recon-methodology.md) |
| [@bountywriteups](bountywriteups.md) ([X](https://x.com/bountywriteups)) | Writeup aggregator, 403-bypass header list, OAuth/2FA and GraphQL MFA write-ups | 67 | 2023 to 2026 | [Authentication bypass and account takeover](../library/auth-bypass-ato.md), [Reconnaissance and methodology](../library/recon-methodology.md), [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md) |
| [@d00xing](d00xing.md) ([X](https://x.com/d00xing)) | Fastly subdomain-only takeover, classic Azure cloudapp.net, cloud-init user-data, JWT/BOLA write-up shares | 29 | 2015 to 2021 | [Reconnaissance and methodology](../library/recon-methodology.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md), [Cross-site scripting](../library/xss.md) |
| [@deb_security](deb_security.md) ([X](https://x.com/deb_security)) | AWS SSRF chain talk + eko2023 metadata repo, OBB impact vs self-XSS, recon automation with manual submit | 9 | 2017 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Cross-site scripting](../library/xss.md), [Subdomain takeover](../library/subdomain-takeover.md) |
| [@GodfatherOrwa](GodfatherOrwa.md) ([X](https://x.com/GodfatherOrwa)) | sitemap.xml SQLi, Base64 403 bypass, workspace recon, cgi-bin RCE, entity XSS | 44 | 2023 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [SQL injection](../library/sqli.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md) |
| [@hacker_](hacker_.md) ([X](https://x.com/hacker_)) | SSRF tip thread, cable JSESSIONID, render-to-AWS, gau/subjs, Collaborator/oastify | 39 | 2016 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [SQL injection](../library/sqli.md), [Server-side request forgery](../library/ssrf.md) |
| [@ide9x](ide9x.md) ([X](https://x.com/ide9x)) | UI vs API hidden fields, encoded-slash WAF, Directus unauth PII write-up, Discord /isadmin 403 flip, JS undocumented endpoints | 7 | 2025 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [GraphQL and API security](../library/graphql-api.md), [Cross-site scripting](../library/xss.md) |
| [@infosec_au](infosec_au.md) ([X](https://x.com/infosec_au)) | SSRF chains, XXE/WAF bypasses, pre-auth RCE research, Assetnote wordlists | 53 | 2015 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md), [Server-side request forgery](../library/ssrf.md) |
| [@inzo____](inzo____.md) ([X](https://x.com/inzo____)) | Next.js middleware bypass CVE-2025-29927, cache-poisoning DoS CVE-2025-49826 | 17 | 2024 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Web cache poisoning and deception](../library/cache-poisoning-deception.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md) |
| [@jaytezer](jaytezer.md) ([X](https://x.com/jaytezer)) | Code-reuse attribution, CCleaner/APT17 supply chain, DPRK family links, YARA talks | 21 | 2017 to 2019 | [Reconnaissance and methodology](../library/recon-methodology.md), Outside the web taxonomy, [LFI and path traversal](../library/lfi-path-traversal.md) |
| [@lostsec_](lostsec_.md) ([X](https://x.com/lostsec_)) | crt.name / Subfaster, Amazon WAF ontoggle XSS, 403 and SSRF guides | 40 | 2024 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [SQL injection](../library/sqli.md), [Cross-site scripting](../library/xss.md) |
| [@m0chan98](m0chan98.md) ([X](https://x.com/m0chan98)) | Bug-bounty cheatsheet, Azure CDN takeover, file-upload XSS, SPF hijack via missing rate-limit, puredns/dnsgen + Assetnote | 28 | 2019 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Subdomain takeover](../library/subdomain-takeover.md), [Cross-site scripting](../library/xss.md) |
| [@mdp_sec](mdp_sec.md) ([X](https://x.com/mdp_sec)) | Path/auth bypass, sort-field SQLi, AI hunting OS, BB Arena / HuntDeck | 37 | 2026 to 2026 | [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [Reconnaissance and methodology](../library/recon-methodology.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md) |
| [@migtissera](migtissera.md) ([X](https://x.com/migtissera)) | Not primarily bug bounty (Tess/LLMs); Drost CE MCP offsec agent, Msty prompt-pack RCE, DrostBench + attack-path series, WhiteRabbitNeo | 10 | 2025 to 2026 | [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [RCE and command injection](../library/rce-command-injection.md), [Server-side request forgery](../library/ssrf.md) |
| [@n1m0_](n1m0_.md) ([X](https://x.com/n1m0_)) | WAF script-tag 2FA bypass, IDOR priv-esc + CSRF, ATO, niche-expert collab approach | 6 | 2020 to 2025 | [Reconnaissance and methodology](../library/recon-methodology.md), [Cross-site scripting](../library/xss.md), [Cross-site request forgery](../library/csrf.md) |
| [@ofjaaah](ofjaaah.md) ([X](https://x.com/ofjaaah)) | Next.js BUILD_MANIFEST paths, geojson file:// LFI, crt.sh to /.git/HEAD, KingOfBugBountyTips one-liners | 29 | 2020 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Cross-site scripting](../library/xss.md), [Server-side request forgery](../library/ssrf.md) |
| [@Paaastha](Paaastha.md) ([X](https://x.com/Paaastha)) | Env-var API-path RCE, team-transfer authz bypass, login-portal ATO, hardware command execution | 14 | 2025 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md), [RCE and command injection](../library/rce-command-injection.md) |
| [@rez0__](rez0__.md) ([X](https://x.com/rez0__)) | CSRF sec-fetch-site bypass, intent-based AI guardrails, unpredictable IDORs, short XSS/SSRF domains, agentic hackbots | 36 | 2019 to 2026 | [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [Reconnaissance and methodology](../library/recon-methodology.md), [RCE and command injection](../library/rce-command-injection.md) |
| [@secseth_](secseth_.md) ([X](https://x.com/secseth_)) | Burp Repeater export, Cloudflare grepcidr, JS-chunk monitoring, agent pipelines / context engineering | 19 | 2022 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [Cross-site scripting](../library/xss.md) |
| [@suslu7616](suslu7616.md) ([X](https://x.com/suslu7616)) | YAML-suffix metadata SSRF, Next.js __nextDataReq cache poison, lab JWT crack / alg=none, IDOR write-up | 34 | 2025 to 2026 | [Cross-site scripting](../library/xss.md), [Authentication bypass and account takeover](../library/auth-bypass-ato.md), [SQL injection](../library/sqli.md) |
| [@xssdoctor](xssdoctor.md) ([X](https://x.com/xssdoctor)) | PDF/JS polyglot CSP bypass, window.name+opener, CSPT tab WAF bypass, iOS OAuth deeplink ATO | 18 | 2023 to 2026 | [Cross-site scripting](../library/xss.md), [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [DOM clobbering and client-side attacks](../library/dom-clobbering-client-side.md) |
| [@Zaddyzaddy](Zaddyzaddy.md) ([X](https://x.com/Zaddyzaddy)) | Multi-model AI hunting, TXT/dig refusal trick, IDOR HAR pairs, MAPTA / BugBunny | 45 | 2021 to 2026 | [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md), [RCE and command injection](../library/rce-command-injection.md), [Reconnaissance and methodology](../library/recon-methodology.md) |
| [@zonduu1](zonduu1.md) ([X](https://x.com/zonduu1)) | Meta GraphRAG root RCE + cloud takeover, session-cookie IDOR ATO, OTP rate-limit mass ATO, AWS SSRF creds | 5 | 2020 to 2026 | [Reconnaissance and methodology](../library/recon-methodology.md), [Subdomain takeover](../library/subdomain-takeover.md) |
| [@zseano](zseano.md) ([X](https://x.com/zseano)) | Parameter mining, XSS/WAF bypasses, open-redirect to ATO, TUT 1–5 | 46 | 2015 to 2026 | [Cross-site scripting](../library/xss.md), [Reconnaissance and methodology](../library/recon-methodology.md), [IDOR / BOLA](../library/idor-bola.md) |

## Coverage by research theme

| Theme | Items | Researchers |
| --- | ---: | ---: |
| Reconnaissance and black-box methodology | 276 | 29 |
| Authentication, authorization and logic | 154 | 22 |
| Server-side injection and input handling | 143 | 21 |
| Client-side and browser security | 131 | 25 |
| AI / LLM security | 104 | 13 |
| Protocol, infrastructure and network-edge security | 50 | 18 |
| Outside the web taxonomy (threat intelligence, malware analysis, Windows/AD) | 15 | 4 |

## Items by type

| Type | Items |
| --- | ---: |
| technique | 597 |
| writeup | 167 |
| tool | 103 |
| learning | 6 |

## Items by year

| Year | Items |
| --- | ---: |
| 2015 | 9 |
| 2016 | 15 |
| 2017 | 35 |
| 2018 | 24 |
| 2019 | 38 |
| 2020 | 80 |
| 2021 | 35 |
| 2022 | 25 |
| 2023 | 78 |
| 2024 | 85 |
| 2025 | 147 |
| 2026 | 278 |
| unkn | 24 |

## Method

1. **Selection.** Public X accounts of bug bounty hunters and security researchers whose posts regularly contain technical content.
2. **Collection.** Original posts, and where needed replies, were collected per account through the X API in early December 2026, paging from account creation to the collection date. Retweets were excluded.
3. **Filtering.** Only posts with a reusable technique, tool, write-up or methodology insight were kept. Milestone and earnings posts, career chatter, platform disputes, jokes and posts without a source link were dropped.
4. **Summarising.** Each kept item is summarised in my own words with a link to the original post and any linked write-up. Screenshot-only details are not transcribed.
5. **Classification.** Items are mapped to one library category by topic and keyword rules, followed by spot checks. Items outside web security (for example malware attribution) are grouped as *outside the web taxonomy*.
6. **Dates.** Item dates are UTC and come from the post ID (X snowflake timestamp) where available, otherwise from the collected text.

## Limitations

- The selection of accounts is my own. It is not a ranking or a representative sample of the community.
- Keyword-based classification will misplace some items, especially general methodology posts.
- Short posts often omit reproduction details; summaries say so where the original left them out.
- Profiles contain only public, professional information: the handle, a link to the public profile and the shared techniques. No personal data is included.

## Data

- [`data/researchers.csv`](../data/researchers.csv): one row per researcher.
- [`data/researcher_techniques.csv`](../data/researcher_techniques.csv): one row per indexed item.
- [`scripts/stats.py`](../scripts/stats.py) reproduces the numbers on this page.
