# @deb_security

- **Public profile:** [https://x.com/deb_security](https://x.com/deb_security)
- **Focus areas:** AWS SSRF chain talk + eko2023 metadata repo, OBB impact vs self-XSS, recon automation with manual submit
- **Items indexed:** 9 (technique: 6, tool: 3), dated 2017-12-01 to 2026-09-01
- **Public posts reviewed at collection:** 366
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (6), [Cross-site scripting](#cross-site-scripting) (1), [Subdomain takeover](#subdomain-takeover) (1), [Server-side request forgery](#server-side-request-forgery) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Talks and a HackerOne interview** (2020-08-17, technique): He promoted a talk titled “como cazar bugs y vivir de ello?” (“how to hunt bugs and live off it”), saying bug bounty had arrived in LATAM. The tweet quotes an event post; the talk recording is not in this crawl. [tweet](https://x.com/deb_security/status/1295423620467109895) [source](https://x.com/deb_security/status/1295423620467109895) | [link 1](https://x.com/deb_security/status/1300445602665373697) | [link 2](https://x.com/Hacker0x01/status/1385632141871026176) | [link 3](http://ow.ly/ELyD50Ev6xc)
- **Recon, automation, and what he actually submits** (2019-12-17, technique): He compressed his approach to: recon, more recon, more recon, a finding, more recon, a vuln, then more recon. [tweet](https://x.com/deb_security/status/1206906356436996096) [source](https://x.com/deb_security/status/1206906356436996096) | [link 1](https://x.com/deb_security/status/1227194694129590273) | [link 2](https://x.com/deb_security/status/2094783628072874085) | [link 3](https://x.com/deb_security/status/2050597209654055190)
- **Spanish-language community channel** (2019-10-10, technique): He pointed Spanish-speaking hunters to a Telegram channel, first expanded as `http://t.me/joinchat/C7UlGUXIDvoES-LMwX1Psw`. In later replies he used `http://t.me/bugbountyes`. [invite tweet](https://x.com/deb_security/status/1182442954667020288), [later link](https://x.com/deb_security/status/1302065750597939200) [source](https://x.com/deb_security/status/1182442954667020288) | [link 1](http://t.me/joinchat/C7UlGUXIDvoES-LMwX1Psw) | [link 2](http://t.me/bugbountyes) | [link 3](https://x.com/deb_security/status/1302065750597939200)
- **A 2019 tool list** (2019-07-09, tool): In a long mention-thread, he listed the tools he used, in this order: 1. Burp, 2. Firefox, 3. dirsearch, 4. LinkFinder, 5. aquatone (with APIs). No command lines were included. [tweet](https://x.com/deb_security/status/1148677025848352768) [source](https://x.com/deb_security/status/1148677025848352768)
- **Grep context** (2017-12-19, tool): He shared a grep reminder: `grep -A 10 "text" /tmp/massive_text` — `-A` for later lines, `-B` for previous. [tweet](https://x.com/deb_security/status/943143935152619522) [source](https://x.com/deb_security/status/943143935152619522)
- **Training and program lists** (2017-12-01, tool): He posted "study study study" with a link to the [RIPS PHP Security Calendar 2017](https://www.ripstech.com/php-security-calendar-2017/). [tweet](https://x.com/deb_security/status/936623112489177090) [source](https://x.com/deb_security/status/936623112489177090) | [link 1](https://www.ripstech.com/php-security-calendar-2017/) | [link 2](https://www.openbugbounty.org/bugbounty-list/) | [link 3](https://x.com/deb_security/status/1049991807529029632)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **OpenBugBounty beginnings, and what is worth reporting** (2020-12-24, technique): He started on OpenBugBounty. In a December 2020 reply he said he had reported around 14,000 sites there over a year, that some dollars do come in, and that the important thing is to report issues with impact — not self-XSS or sites that are no longer maintained. He pointed at his researcher profile: [openbugbounty.org/researchers/debsec](https://www.openbugbounty.org/researchers/debsec/). [source](https://x.com/deb_security/status/1342189795100008448) | [link 1](https://www.openbugbounty.org/researchers/debsec/) | [link 2](https://x.com/deb_security/status/1003991117082382337) | [link 3](https://x.com/deb_security/status/1003989462462926848)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **What to send (and what not to)** (2026-09-01, technique): He said that about 99% of programs mark open redirects out of scope, and suggested sending an SSRF or a one-click account takeover instead. [tweet](https://x.com/deb_security/status/2094784042088439826) [source](https://x.com/deb_security/status/2094784042088439826) | [link 1](https://x.com/deb_security/status/1245547047345885187)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Ekoparty 2023 TurboTalk** (2023-12-01, technique): He wrote that at the ekoparty Village (BugBountyArg) in November he demonstrated a full SSRF on Amazon AWS by chaining a series of bug-bounty tips, and linked a TurboTalk recording. The tweet expands first to [YouTube: watch?v=1zxdv3uuPD0](https://www.youtube.com/watch?v=1zxdv3uuPD0). The API also unwound that URL through a Google "sorry" / captcha interstitial; [source](https://x.com/deb_security/status/1730607039183728873) | [link 1](https://www.youtube.com/watch?v=1zxdv3uuPD0) | [link 2](https://x.com/deb_security/status/1717969120333832499)
