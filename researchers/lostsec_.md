# @lostsec_

- **Public profile:** [https://x.com/lostsec_](https://x.com/lostsec_)
- **Focus areas:** crt.name / Subfaster, Amazon WAF ontoggle XSS, 403 and SSRF guides
- **Items indexed:** 40 (technique: 32, tool: 5, writeup: 3), dated 2024-03-28 to 2026-10-25
- **Public posts reviewed at collection:** 568
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (19), [SQL injection](#sql-injection) (7), [Cross-site scripting](#cross-site-scripting) (6), [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (3), [Mobile reversing and hidden endpoints](#mobile-reversing-and-hidden-endpoints) (1), [Server-side request forgery](#server-side-request-forgery) (1), [Outside the web taxonomy (threat intelligence, malware analysis, Windows/AD)](#outside-the-web-taxonomy-threat-intelligence-malware-analysis-windowsad) (1), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (1), [Information disclosure and secrets](#information-disclosure-and-secrets) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Crt.name: every subdomain on file, with first-seen dates** (2026-08-13, technique): He recommended crt.name for subdomain enumeration: it returns every subdomain on file plus the date each one was first seen, and he said results come back within seconds. Expanded examples in the tweet pointed at `/v1/search?apex=microsoft.com` and the same query with `dates=1`. [source](https://x.com/lostsec_/status/2087783044132573472) | [link 1](http://crt.name) | [link 2](https://crt.name/v1/search?apex=microsoft.com) | [link 3](https://crt.name/v1/search?apex=microsoft.com&dates=1)
- **Subfaster instead of Subfinder** (2026-08-13, technique): He suggested Subfaster as a faster Subfinder alternative, using keyless sources he listed as thc, submd, crt, shodanct, rapiddns, hackertarget, and sitedossier, with an option to resolve and keep only live hosts so a separate httpx pass is unnecessary. [source](https://x.com/lostsec_/status/2087785650716316107) | [link 1](https://github.com/melvinsh/subfaster)
- **Shodan Certificate Transparency API** (2026-07-28, technique): He showed enumerating a target’s subdomains from Shodan’s CT API, alongside crt.sh. The tweet named two patterns: `/api/v1/domain/{domain}` (certificates matching a domain) and `/api/v1/domain/{domain}/hostnames` (hostnames). A concrete example resolved to tesla.com hostnames on ctl.shodan.io. [source](https://x.com/lostsec_/status/2082087514937176504) | [link 1](http://crt.sh) | [link 2](https://ctl.shodan.io/api/v1/domain/tesla.com/hostnames)
- **WP2Shell video (theory, lab, nuclei template, dorks)** (2026-07-28, tool): A video on “WP2Shell” covering theory, a hands-on lab, a Nuclei template, and dorks for finding bounty targets. [source](https://x.com/lostsec_/status/2082000975272059390) | [link 1](https://youtu.be/vgi4l-9LIWI)
- **IIS and ASP.NET, from recon to fuzzing** (2026-02-21, writeup): He called this his longest Medium article at the time: IIS and ASP.NET vulnerabilities from basics to advanced techniques, written so someone with no IIS background could still follow through to practical testing. [source](https://x.com/lostsec_/status/2025073696969494663) | [link 1](https://infosecwriteups.com/hacking-microsoft-iis-from-recon-to-advanced-fuzzing-013989524fe2)
- **Httpx tech-detect, then a named 2025 CVE template** (2025-12-12, technique): He recommended filtering live hosts with `httpx-toolkit -silent -sc -td` and grepping for `Next.js` or `React`, then piping those URLs into nuclei using a local template path he wrote as `.local/nuclei-templates/http/cves/2025/CVE-2025-55182.yaml`. After automation, he said to follow up with manual payloads and bypass methods, or an extension. The tweet does not spell out the CVE beyond that filename; [source](https://x.com/lostsec_/status/1999372431023329660)
- **Wayback URL finder extension** (2025-10-19, technique): He released a WaybackURLs browser extension for gathering archive URLs, supporting main domains, wildcards, specific paths, and sensitive file extensions. [source](https://x.com/lostsec_/status/1979797043142135905) | [link 1](https://github.com/coffinxp/wayback-url-finder)
- **Wayback URL finder** (2025-10-19, tool): Browser extension for archive URL collection (main domains, wildcards, paths, sensitive extensions). See [recon.md](recon.md). [source](https://x.com/lostsec_/status/1979797043142135905) | [link 1](https://github.com/coffinxp/wayback-url-finder)
- **HTTP headers every hacker should know (bypass techniques)** (2025-08-18, technique): One of his highest-engagement posts was a screenshot titled “HTTP Headers Every Hacker Should Know (Bypass Techniques).” The header names themselves were not in the recovered tweet text. [source](https://x.com/lostsec_/status/1957389001461313635)
- **Recon-to-master checklist (pinned)** (2025-07-16, technique): His pinned post pointed beginners at a “recon to exploitation” checklist article, saying he had covered every step in detail and would add more later. [source](https://x.com/lostsec_/status/1945511014264361208) | [link 1](https://infosecwriteups.com/recon-to-master-the-complete-bug-bounty-checklist-95b80ea55ff0)
- **Ffuf for sensitive JS and backup files across subdomains** (2025-03-08, technique): He posted an ffuf command that takes a subdomain wordlist and a “sensitive JS” payload list, requests `https://SUB/FILE`, keeps 200s, and can be replayed through Burp. The exact payload file path was `payloads/senstivejs.txt` (his spelling). The remaining flags are in the tweet text; a screenshot may show more and is not transcribed here. [source](https://x.com/lostsec_/status/1898252918710849938) | [link 1](https://SUB/FILE) | [link 2](https://x.com/lostsec_/status/1898263523031187634) | [link 3](https://github.com/coffinxp/payloads/blob/main/backup_files_only.txt)
- **Lostsec.xyz as a command / toolkit hub** (2024-11-30, technique): He announced a site for the hunting community at lostsec.xyz (team credit to @1hehaq and @javxfps in the tweet). [source](https://x.com/lostsec_/status/1862720945929994701) | [link 1](http://lostsec.xyz) | [link 2](https://x.com/lostsec_/status/1913461500318015998) | [link 3](https://lostsec.xyz/)
- **Lostsec.xyz hub** (2024-11-30, tool): And later updates: command/toolkit site. See [methodology.md](methodology.md). [source](https://x.com/lostsec_/status/1862720945929994701) | [link 1](https://lostsec.xyz/)
- **Extracting IPs from Shodan without a premium account** (2024-11-12, technique): A short post, “Extract all ip from shodan without any premium account,” pointed at a screenshot. The method steps were not in the recovered text. [source](https://x.com/lostsec_/status/1856322965232603546)
- **Loxs (Cloudflare bypass payload detection)** (2024-11-04, tool): See [waf-bypass.md](waf-bypass.md). [source](https://x.com/lostsec_/status/1853397822361440419) | [link 1](https://github.com/coffinxp/loxs)
- **Google dorks for sensitive files, uploads, and mailbox dumps** (2024-09-22, technique): He shared a site-scoped dork (the example host was `*.dell.com`) for common document, archive, log, backup, config, and SQL extensions. [source](https://x.com/lostsec_/status/1837781920094048495) | [link 1](https://x.com/lostsec_/status/1956634545840599223) | [link 2](https://x.com/lostsec_/status/2099478559622627456)
- **Mass hunting of exposed /.git** (2024-06-29, technique): He posted a pipeline: take a file of earlier “SUCCESS” git hits, extract URLs, then httpx to `/ .git/` looking for HTTP 200 and an “Index of” body. A Telegram channel link was attached; the command is in the tweet. [source](https://x.com/lostsec_/status/1806968737309856074)
- **Katana for juicy / parameterized endpoints** (2024-05-22, technique): A short post recommended Katana as an effective way to crawl “juicy” endpoints. The command itself was only in a screenshot. [source](https://x.com/lostsec_/status/1793180368910041472) | [link 1](https://x.com/lostsec_/status/1782653051935011280)
- **Early “bug hunting methodology” graphic** (2024-04-25, technique): A short post titled “BUG HUNTING METHODOLOGY BY COFFIN” linked only a screenshot. The steps themselves were not in the recovered text, so they are not transcribed here. [source](https://x.com/lostsec_/status/1783370385276494155)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **Cloudflare / ModSecurity bypass with ProxyChains and tamper scripts, then mass SQLi** (2025-04-16, technique): A video post said he demonstrated live Cloudflare and ModSecurity bypasses using ProxyChains plus tamper scripts, then mass-hunting SQLi. [source](https://x.com/lostsec_/status/1912397335901962562) | [link 1](https://youtu.be/uM07x4GNcWE) | [link 2](https://x.com/lostsec_/status/1918526808187662805)
- **Write-up: path injection, GET/POST SQLi, origin-IP bypass, IDOR** (2025-01-24, technique): A longer note said a write-up demonstrated URL path injection, GET- and POST-based SQLi, an “origin IP bypass” SQLi method, IDOR, and sensitive-data disclosure, and linked the article for free. [source](https://x.com/lostsec_/status/1882936624012493179) | [link 1](https://infosecwriteups.com/sql-injection-in-largest-electricity-board-of-sri-lanka-1a55c12104bd)
- **Sri Lanka electricity-board write-up (SQLi, origin-IP, IDOR)** (2025-01-24, writeup): Already summarized in [sqli.md](sqli.md): path injection, GET/POST SQLi, origin-IP bypass, IDOR, and disclosure. [source](https://x.com/lostsec_/status/1882936624012493179) | [link 1](https://infosecwriteups.com/sql-injection-in-largest-electricity-board-of-sri-lanka-1a55c12104bd)
- **Oneliner to collect classic SQLi endpoints** (2024-11-10, technique): He called this his best method for hunting SQLi on bounty/VDP programs: a oneliner that fetches endpoints most often associated with SQL, naming php, asp, aspx, jsp, and jspx. The command itself was only in the attached screenshot. [source](https://x.com/lostsec_/status/1855486692280373582)
- **“SQL Injection in microsoft?”** (2024-06-09, technique): A short, high-engagement post with that title and a screenshot. The query, host, and impact were not in the recovered text, so they are not guessed here. [source](https://x.com/lostsec_/status/1799754321653084306)
- **Ghauri vs sqlmap for easier WAF bypass, and time-based graphics** (2024-05-15, technique): He posted “Difference between Ghauri and Sqlmap Easy waf Bypass,” again with the comparison in a screenshot. [source](https://x.com/lostsec_/status/1790722008776310936) | [link 1](https://x.com/lostsec_/status/1783381802754904128)
- **Aggressive WPScan** (2024-05-14, technique): He posted what he called the best way to aggressively scan a WordPress site: `wpscan` with TLS checks disabled, an API token, and plugin/user enumeration flags. The example URL in the entities was a placeholder-style host; do not treat it as a live target instruction. [source](https://x.com/lostsec_/status/1790366089345700116)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Gau → gf → httpx/content-type → Gxss (and a similar Katana/dalfox oneliner)** (2025-10-16, technique): He posted an XSS methodology oneliner: collect URLs with gau, keep potential XSS parameters with gf, use httpx and grep to keep content types commonly involved in XSS testing, then Gxss to find reflected parameters. The recovered text cuts off at “Finally, k” (likely the start of a last tool name); the rest of the pipeline was not recovered and is not invented. [source](https://x.com/lostsec_/status/1978771132602843183) | [link 1](https://x.com/lostsec_/status/1780160887443403126) | [link 2](https://x.com/lostsec_/status/1857091017826054411) | [link 3](https://x.com/lostsec_/status/1855566043391119576)
- **RFC 822 email validator** (2025-05-04, tool): See [xss.md](xss.md). [source](https://x.com/lostsec_/status/1918887838776541500) | [link 1](https://github.com/coffinxp/RFC822-Email-Validator)
- **RFC 822 email validator for email-based XSS payloads** (2025-05-04, technique): He published a small RFC 822 email validator intended for testing email-based XSS payloads. [source](https://x.com/lostsec_/status/1918887838776541500) | [link 1](https://github.com/coffinxp/RFC822-Email-Validator)
- **ModSecurity “easy” bypass, and loxs Cloudflare payloads** (2025-03-08, technique): A short post, “ModSecurity WAF are so easy to Bypass !,” pointed at a screenshot. The payload or script was not in the recovered text. [source](https://x.com/lostsec_/status/1898338719385706887) | [link 1](https://x.com/lostsec_/status/1853397822361440419) | [link 2](https://github.com/coffinxp/loxs)
- **Pdf.js exploits (alert, cookie popup, calculator / RCE)** (2024-06-23, technique): He uploaded pdf.js exploit samples he described as including a domain alert, a cookie popup, and a “calculator rce,” plus a YouTube video. [source](https://x.com/lostsec_/status/1804698234935509388) | [link 1](https://github.com/coffinxp/pdFExploits) | [link 2](https://youtu.be/VxgEYQyx5EU)
- **Amazon WAF bypass with a <details ontoggle> cookie prompt** (2024-06-05, technique): A high-engagement post titled “Amazon WAF Bypass” gave a public HTML payload: a `<details>` tag with a long `x=` attribute, `open`, and `ontoggle="prompt(document.cookie);"`. The idea is a markup/event-handler form that may slip a WAF which is watching more obvious `<script>` XSS. A screenshot was attached; the payload itself is in the tweet text. [source](https://x.com/lostsec_/status/1798285648547471739)

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **Claude Code + DeepSeek setup for bounty hunting** (2026-08-05, technique): He published a step-by-step video on setting up Claude Code for bug bounty hunting and using the DeepSeek API at what he called a very affordable cost, including a look at DeepSeek V4 Flash for real hunting tasks. He said he had not seen a complete beginner guide for that combination. [source](https://x.com/lostsec_/status/2085025382827483613) | [link 1](https://www.youtube.com/watch?v=j-0muQXnmE0) | [link 2](https://x.com/lostsec_/status/2087176482221380054) | [link 3](https://odysee.com/@Lostsecc:b/get-deepseek-v4-pro%2C-v4-flash-100%2B:8)
- **Hunting exposed Gemini / Google API keys** (2026-07-30, technique): He shared the tools from a previous video for finding exposed Gemini API keys, and asked people to use them responsibly on self-hosted bounty programs. [source](https://x.com/lostsec_/status/2082687059480006994) | [link 1](https://www.youtube.com/watch?v=3KMUnLdlOSE) | [link 2](https://github.com/coffinxp/Gemini-api-key-hunter) | [link 3](https://github.com/coffinxp/Google-api-key-scanner)
- **A one-place API-key validator** (2025-09-29, technique): He recommended a site (shown in a screenshot) for quickly validating many kinds of API keys and tokens in one place. The site URL was not in the recovered tweet text, only in the image, so it is not recorded here. [source](https://x.com/lostsec_/status/1972634855105323374)

## Mobile reversing and hidden endpoints

Library page: [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md)

- **Android Firebase database takeover and leaked private-app chat** (2024-03-28, technique): An early standalone original reported an Android Firebase database takeover that he said also leaked chat and login details for a private app. The tweet is a public disclosure-style message directed at @wrkmanHQ, saying he had already emailed customer support. No further chain or console URL was in the recovered text (a screenshot was attached and is not transcribed). [source](https://x.com/lostsec_/status/1773248182912225346)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Ultimate SSRF hunting guide** (2026-10-25, technique): A standalone post announced “The Ultimate SSRF Guide,” covering discovery, exploitation, and filter bypasses, aimed at taking hunters from basics to practical SSRF work on modern bounty targets. This was the newest standalone original in the crawl. [source](https://x.com/lostsec_/status/2114371521900925232) | [link 1](https://lostsec.medium.com/the-ultimate-guide-to-ssrf-hunting-bypassing-and-exploiting-in-modern-bug-bounty-a43fa34ba324)

## Outside the web taxonomy (threat intelligence, malware analysis, Windows/AD)

- **Dependency confusion with cloud metadata and multi-channel exfil** (2026-04-18, technique): A video post was titled “Dependency Confusion / FULL SYSTEM + CLOUD METADATA HARVESTING & MULTI-CHANNEL EXFILT…” The video itself was not transcribed; only that title is recorded here. [source](https://x.com/lostsec_/status/2045496920458805414)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **403 Forbidden bypass guide (2025)** (2025-05-02, technique): He published a write-up he described as collecting the 403-bypass techniques that had consistently worked for him in real programs, and said he would keep updating it so readers would not need another article or video on the topic. [source](https://x.com/lostsec_/status/1918155125882867767) | [link 1](https://osintteam.blog/the-ultimate-guide-to-403-forbidden-bypass-2025-edition-1b2e852e503e)

## Information disclosure and secrets

Library page: [Information disclosure and secrets](../library/info-disclosure-secrets.md)

- **Information-disclosure hunting video** (2025-01-16, writeup): A video post said it would change how viewers look for information-disclosure bugs. The techniques themselves are in the video, not in the tweet text. [source](https://x.com/lostsec_/status/1879778055801163986) | [link 1](https://youtu.be/abk7wT1EMzw)
