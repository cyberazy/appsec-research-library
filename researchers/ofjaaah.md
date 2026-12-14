# @ofjaaah

- **Public profile:** [https://x.com/ofjaaah](https://x.com/ofjaaah)
- **Focus areas:** Next.js BUILD_MANIFEST paths, geojson file:// LFI, crt.sh to /.git/HEAD, KingOfBugBountyTips one-liners
- **Items indexed:** 29 (technique: 25, tool: 4), dated 2020-08-24 to 2026-11-22
- **Public posts reviewed at collection:** 881
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (16), [Cross-site scripting](#cross-site-scripting) (8), [Server-side request forgery](#server-side-request-forgery) (3), [SQL injection](#sql-injection) (1), [Cloud misconfiguration](#cloud-misconfiguration) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **RAG Memory site** (2026-11-22, tool): Pinned post. He shared a "RAG Memory" built from years of vulnerability hunting, meant to help other people build their own hackbots and tools, at https://mind.ofjaaah.com/en. [source](https://x.com/ofjaaah/status/2124475749432500343) | [link 1](https://mind.ofjaaah.com/en)
- **Dump Next.js routes from __BUILD_MANIFEST** (2025-10-11, technique): For a Next.js site, open DevTools console and log `__BUILD_MANIFEST.sortedPages`, or run a `javascript:` snippet that joins those paths with newlines. He credits [0xsojalsec](https://bd.linkedin.com/in/0xsojalsec). [source](https://x.com/ofjaaah/status/1977133907209290087) | [link 1](https://bd.linkedin.com/in/0xsojalsec)
- **Enumrust** (2025-06-21, tool): He announced a recon tool written in Rust: [KingOfBugbounty/enumrust](https://github.com/KingOfBugbounty/enumrust/). Later posts (not kept separately) were updates of the same repo. [source](https://x.com/ofjaaah/status/1936555145313038809) | [link 1](https://github.com/KingOfBugbounty/enumrust/)
- **Wordlist downloader bot around newclei** (2023-06-13, tool): He recommended [tr3ss/newclei](https://github.com/tr3ss/newclei) and shared a small bot that downloads those lists: [KingOfBugBountyTips/bot.py](https://github.com/KingOfBugbounty/KingOfBugBountyTips/blob/master/bot.py). Screenshots in the tweet are not transcribed here. [source](https://x.com/ofjaaah/status/1668631205754064902) | [link 1](https://github.com/tr3ss/newclei) | [link 2](https://github.com/KingOfBugbounty/KingOfBugBountyTips/blob/master/bot.py)
- **Build a wordlist from hakrawler plus haklistgen** (2022-07-04, technique): A pipeline that stores subfinder / httpx / hakrawler output, then runs haklistgen on fetched page bodies and on the collected URL lists to grow a custom wordlist. [source](https://x.com/ofjaaah/status/1543843548000387073)
- **Waymore for historical URLs** (2022-06-28, technique): He pointed at [xnl-h4ck3r/waymore](https://github.com/xnl-h4ck3r/waymore) as a way to collect a target's historical URLs. [source](https://x.com/ofjaaah/status/1541861593897746434) | [link 1](https://github.com/xnl-h4ck3r/waymore)
- **Gospider URL harvest** (2021-01-13, technique): Run gospider against a placeholder `DOMAIN`, blacklist static file types, and keep unique http(s) URLs. [source](https://x.com/ofjaaah/status/1349150060018343942)
- **KingOfBugBountyTips one-liner repo** (2020-12-28, technique): He published the recon automation he used to GitHub, now at [KingOfBugbounty/KingOfBugBountyTips](https://github.com/KingOfBugbounty/KingOfBugBountyTips) (an earlier tweet also used the OfJAAH fork of the same repo name). He also linked a Telegram invite. He later posted many "new oneliners in my repo" bumps; those are not listed separately. [source](https://x.com/ofjaaah/status/1343568035207139336) | [link 1](https://github.com/KingOfBugbounty/KingOfBugBountyTips) | [link 2](https://x.com/ofjaaah/status/2011149403764199679)
- **Dnsgen from an existing domain list** (2020-11-20, technique): Feed a list of domains (he mentioned first enriching that list with Amass) into dnsgen, then probe the generated names with httpx. [source](https://x.com/ofjaaah/status/1329799316786081794)
- **Search engines he listed for recon** (2020-11-19, technique): A list of OSINT / asset-search sites: Censys, Shodan, GreyNoise, ZoomEye, Onyphe, Wigle, Intelligence X, FOFA, Hunter, Zorexeye, Pulsedive, Netograph, Vigilante, Pipl, abuse.ch, Maltiverse, and Insecam. [source](https://x.com/ofjaaah/status/1329455885274451976)
- **Google-dork helper site** (2020-10-14, technique): He pointed at https://dorks.faisalahmed.me/# as a dork-building helper. [source](https://x.com/ofjaaah/status/1316452870691139584) | [link 1](https://dorks.faisalahmed.me/#)
- **Shodan hosts into Jaeles** (2020-09-01, technique): He said a critical finding that day came from a simple chain: `shodan domain` output, httpx, then Jaeles against a signatures directory. Credit in the post goes to @zeroc00I and @j3ssie. [source](https://x.com/ofjaaah/status/1300821167956258822) | [link 1](https://x.com/ofjaaah/status/1300982637675380737)
- **Anubis subdomain dump into httpx** (2020-08-27, technique): Parse hostnames out of a jldc.me Anubis subdomain page (example path used acronis.com) and probe them with httpx (title, status 200, web server, websocket). [source](https://x.com/ofjaaah/status/1298839793472811008)
- **Certificate Transparency names to /.git/HEAD** (2020-08-26, technique): Pull name values from a crt.sh JSON query (his example used a `%25.tesla.com` search), run them through assetfinder (subs only), append `/.git/HEAD`, and probe with httpx (status, length, a short timeout, ports 80/8080/443). Treat the hostname in the example as an illustration. [source](https://x.com/ofjaaah/status/1298709748720603142) | [link 1](https://x.com/ofjaaah/status/1302796845027131392)
- **GitHub-mentioned subdomains, then JS URLs** (2020-08-25, technique): He used [gwen001/github-search](https://github.com/gwen001/github-search) (`github-subdomains.py`) with a placeholder API token, probed hits with httpx, crawled with gospider, and kept JavaScript URLs that still matched the target. The example domain is att.com. Do not treat the `APIKEY` token in the tweet as a real secret. [source](https://x.com/ofjaaah/status/1298290692343685120) | [link 1](https://github.com/gwen001/github-search)
- **Hakrawler after subdomain resolution** (2020-08-24, technique): Subfinder plus httpx, then hakrawler (linkfinder, depth 5) on each live host, grepping the output. The example domain in the command is tesla.com. [source](https://x.com/ofjaaah/status/1297939097005240322)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Reflect-check helper for cPanel XSS (CVE-2023-29489)** (2023-04-28, technique): He shared a nuclei-style template, [OFJAAAH-cpanelXSS.yaml](https://github.com/KingOfBugbounty/KingOfBugBountyTips/blob/master/OFJAAAH-cpanelXSS.yaml), and said to inspect each reflection because of false positives. The tweet tags @pdnuclei, @wellpunk, and @m4cddr. Screenshot details are not invented here. [source](https://x.com/ofjaaah/status/1651738000085090305) | [link 1](https://github.com/KingOfBugbounty/KingOfBugBountyTips/blob/master/OFJAAAH-cpanelXSS.yaml)
- **Subfinder to Gxss to airixss** (2023-04-14, technique): Subfinder, httpx, deep katana, `gf xss`, Gxss, qsreplace with the same `svg onload=confirm(1)` payload, then airixss, dropping lines that say `Not`. Example host: vulnweb.com. [source](https://x.com/ofjaaah/status/1646880383680610305)
- **Katana query URLs into dalfox** (2022-11-10, technique): Katana (`-jc`, query URLs, depth 5, also robots/sitemap) piped to dalfox in pipe mode with `--skip-bav`. Example host: testphp.vulnweb.com. [source](https://x.com/ofjaaah/status/1590800226180542464)
- **Urldedupe plus bhedak plus airixss** (2022-04-27, technique): Waybackurls, [ameenmaali/urldedupe](https://github.com/ameenmaali/urldedupe), [R0X4R/bhedak](https://github.com/R0X4R/bhedak), then airixss. Same example host. [source](https://x.com/ofjaaah/status/1519413198138531841) | [link 1](https://github.com/ameenmaali/urldedupe) | [link 2](https://github.com/R0X4R/bhedak)
- **Same family with airixss** (2022-03-19, technique): A close variant adds httpx and qsreplace with an `svg onload=confirm(1)` payload, then [ferreiraklet/airixss](https://github.com/ferreiraklet/airixss). Same example host. [source](https://x.com/ofjaaah/status/1505312524186570754) | [link 1](https://github.com/ferreiraklet/airixss)
- **Wayback XSS params into freq** (2022-03-18, technique): Waybackurls, `gf xss`, uro, then qsreplace with a simple `img onerror` payload, piped to [takshal/freq](https://github.com/takshal/freq). Example host: testphp.vulnweb.com. [source](https://x.com/ofjaaah/status/1504932805431767046) | [link 1](https://github.com/takshal/freq)
- **Wingman crawl for reflected / DOM XSS** (2021-03-31, technique): He pointed at @xsswingman and a one-liner that runs `wingman -u <host> --crawl` over a domain list and sends hits to notify. The screenshot is not transcribed here. [source](https://x.com/ofjaaah/status/1377238266508947456)
- **Early gospider plus qsreplace XSS one-liner** (2020-08-28, technique): An older harvest: gospider URLs, qsreplace with a basic XSS payload. This tweet also linked the early [OfJAAH/KingOfBugBountyTips](https://github.com/OfJAAH/KingOfBugBountyTips) repo. [source](https://x.com/ofjaaah/status/1299379972159799297) | [link 1](https://github.com/OfJAAH/KingOfBugBountyTips)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **file:// on a geojson URL, after looking at IP ranges** (2022-01-08, technique): He recommended reviewing a target's IP ranges, and showed the path `/api/geojson?url=file:///etc/passwd` as the probe. He did not name a program in the text. [source](https://x.com/ofjaaah/status/1479862083227377672)
- **Replace parameter values with a Burp collaborator URL** (2021-01-08, technique): Findomain (placeholder `DOMAIN`), httpx, gau, keep URLs with `=`, then qsreplace with a collaborator host (`YOUR.burpcollaborator.net` in the tweet). [source](https://x.com/ofjaaah/status/1347595522106925057)
- **Linked write-up on automating SSRF** (2020-12-16, technique): He shared [dant0x65's Medium post on automating SSRF](https://dant0x65.medium.com/bug-bounty-tip-automating-ssrf-ea344ec59962) without adding extra steps in the tweet text. [source](https://x.com/ofjaaah/status/1339016706757439488) | [link 1](https://dant0x65.medium.com/bug-bounty-tip-automating-ssrf-ea344ec59962)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **Wayback URLs into gf sqli and sqlmap** (2021-02-05, technique): Findomain on an example host (testphp.vulnweb.com), httpx, waybackurls, `gf sqli` written to a file, then sqlmap in batch mode with a random user-agent and level 1. He also linked the [KingOfBugBountyTips](https://github.com/KingOfBugbounty/KingOfBugBountyTips) repo. This is a lab-style illustration, not a live-target run I performed. [source](https://x.com/ofjaaah/status/1357704709021302787) | [link 1](https://github.com/KingOfBugbounty/KingOfBugBountyTips)

## Cloud misconfiguration

Library page: [Cloud misconfiguration](../library/cloud-misconfig.md)

- **S3tk** (2025-09-13, tool): He announced a new S3-related tool: [KingOfBugbounty/s3tk](https://github.com/KingOfBugbounty/s3tk). [source](https://x.com/ofjaaah/status/1966670177904271712) | [link 1](https://github.com/KingOfBugbounty/s3tk)
