# @infosec_au

- **Public profile:** [https://x.com/infosec_au](https://x.com/infosec_au)
- **Focus areas:** SSRF chains, XXE/WAF bypasses, pre-auth RCE research, Assetnote wordlists
- **Items indexed:** 53 (writeup: 26, technique: 22, tool: 5), dated 2015-07-16 to 2026-11-07
- **Public posts reviewed at collection:** 602
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (16), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (12), [Server-side request forgery](#server-side-request-forgery) (10), [RCE and command injection](#rce-and-command-injection) (7), [XML external entities (XXE)](#xml-external-entities-xxe) (4), [SQL injection](#sql-injection) (2), [Cross-site scripting](#cross-site-scripting) (2)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Remotely unlocking cars (with @samwcyo), AU and US write-ups —** (2026-11-07, writeup) [source](https://x.com/infosec_au/status/2119025620969828598)
- **Hyoketsu — vendor dependencies when reversing large apps** (2026-03-18, tool): The team got frustrated with vendor dependencies while reverse-engineering large applications. @ITSecurityguard built Hyoketsu (the tweet's spelling was "Hyoktesu"; the repo is `hyoketsu`) to deal with that problem. [source](https://x.com/infosec_au/status/2034064237434441904) | [link 1](https://github.com/assetnote/hyoketsu) | [link 2](https://slcyber.io/research-center/hyoketsu-solving-the-vendor-dependency-problem-in-re/)
- **Prefer server-side impact over long client-side chains** (2023-09-03, technique): In a long post he explained why he invests so heavily in server-side research. Looking at why companies actually took serious damage, he said it was usually server-side issues in their infrastructure, not client-side bugs. [source](https://x.com/infosec_au/status/1698322940159557987)
- **Azure DNS hosted-zone takeover when the NS number is high** (2022-08-16, technique): For hosted-zone takeovers on Azure DNS where the nameserver looks like `ns-37` or `ns-38` (a high `ns-{number}`), he said you can get there by signing up for Azure's trial and then doing the takeover. This is a setup hint, not a full runbook. [source](https://x.com/infosec_au/status/1559466224794632192)
- **Other resources he boosted** (2021-10-22, writeup): - Hibernate injection examples for Java audits: https://blog.sonarsource.com/exploiting-hibernate-injections — https://x.com/infosec_au/status/1451488305778872324 [source](https://x.com/infosec_au/status/1451488305778872324) | [link 1](https://blog.sonarsource.com/exploiting-hibernate-injections)
- **HTTP Archive GET parameters, ranked by frequency** (2020-11-21, technique): After a request from James Kettle (@albinowax), he published a list of GET parameter names sorted by frequency from the HTTP Archive dataset, hoping a subset would be useful in Param Miner or similar tools. [source](https://x.com/infosec_au/status/1330263362719125514) | [link 1](https://s3.amazonaws.com/assetnote-wordlists/data/automated/httparchive_parameters_top_1m_2020_11_21.txt) | [link 2](https://x.com/infosec_au/status/1339356643012661248) | [link 3](https://wordlists.assetnote.io)
- **How not to win bug bounties** (2017-12-24, technique): A short list of things that do not help: treating the people who triage reports badly, and angrily writing a blog post that shames a company because you could not find valid, non-duplicate issues. He linked two HackerOne report comment threads and a Hacker News discussion as examples of the first and second points. [source](https://x.com/infosec_au/status/945048806290321408)
- **URL shorteners as a way to find sensitive assets** (2015-09-22, technique): With @0xkitty he wrote about abusing URL shorteners to discover sensitive resources or assets. [source](https://x.com/infosec_au/status/646393833127809024) | [link 1](https://shubh.am/exploiting-url-shortners-to-discover-sensitive-resources-2/)
- **URL shorteners to find sensitive assets:  —** (2015-09-22, writeup) [source](https://x.com/infosec_au/status/646393833127809024) | [link 1](https://shubh.am/exploiting-url-shortners-to-discover-sensitive-resources-2/)
- **X-Forwarded-For tricks to get past 403s** (2015-07-16, technique): An early post pointing at his write-up on enumerating IPs in `X-Forwarded-For` (and related) headers to bypass 403 restrictions. [source](https://x.com/infosec_au/status/621607513830469632) | [link 1](https://shubh.am/enumerating-ips-in-x-forwarded-headers-to-bypass-403-restrictions/)
- **Assetnote / Searchlight wordlists** (date unknown, tool): Covered in [recon.md](recon.md). Site: https://wordlists.assetnote.io and https://tools.slcyber.io. [source](https://wordlists.assetnote.io) | [link 1](https://tools.slcyber.io)
- **X** (date unknown, writeup) [source](https://x.com/infosec_au)
- **Assetnote** (date unknown, writeup) [source](https://assetnote.io)
- **Personal posts under  and older** (date unknown, writeup) [source](https://shubs.io) | [link 1](https://shubh.am)
- **Wordlists** (date unknown, writeup) [source](https://wordlists.assetnote.io)
- **Tools** (date unknown, writeup) [source](https://tools.slcyber.io)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Salesforce Marketing Cloud: unauthenticated PII and email leak** (2026-05-05, technique): Searchlight's research team disclosed a bug that leaked PII and emails stored in Salesforce Marketing Cloud instances for any customer, without authentication. [source](https://x.com/infosec_au/status/2051608640109613380) | [link 1](https://slcyber.io/research-center/ghosts-of-encryption-past-salesforce-exacttarget/)
- **Salesforce Marketing Cloud unauth PII/email leak:  —** (2026-05-05, writeup) [source](https://x.com/infosec_au/status/2051608640109613380) | [link 1](https://slcyber.io/research-center/ghosts-of-encryption-past-salesforce-exacttarget/)
- **CPanel / WHM auth bypass — high-fidelity check** (2026-04-30, technique): He said public PoCs for CVE-2026-41940 (cPanel/WHM authentication bypass) produced false negatives and were not reliable. The team released a high-fidelity scanner plus notes. [source](https://x.com/infosec_au/status/2049766960880320805) | [link 1](https://slcyber.io/research-center/high-fidelity-check-for-the-cpanel-authentication-bypass-cve-2026-41940/) | [link 2](https://github.com/assetnote/cpanel2shell-scanner)
- **Finding critical bugs in AEM (BSides Canberra talk + post):  —** (2025-10-14, writeup) [source](https://x.com/infosec_au/status/1977916711295709253) | [link 1](https://slcyber.io/assetnote-security-research-center/finding-critical-bugs-in-adobe-experience-manager)
- **Hopgoblin (AEM research tooling)** (2025-09-25, tool): Ahead of a BSides Canberra talk on pre-auth bugs in Adobe Experience Manager, he pointed at hopgoblin as the tooling to grab in the meantime. [source](https://x.com/infosec_au/status/1971051620080419079) | [link 1](https://github.com/assetnote/hopgoblin)
- **PAN-OS: nginx / Apache path confusion to auth bypass** (2025-02-12, technique): While researching Palo Alto PAN-OS, the Assetnote team found an authentication bypass caused by architectural flaws (nginx / Apache path confusion), not just a surface-level CVE. [source](https://x.com/infosec_au/status/1889807258315628923) | [link 1](https://slcyber.io/blog/nginx-apache-path-confusion-to-auth-bypass-in-pan-os/)
- **PAN-OS path-confusion auth bypass:  —** (2025-02-12, writeup) [source](https://x.com/infosec_au/status/1889807258315628923) | [link 1](https://slcyber.io/blog/nginx-apache-path-confusion-to-auth-bypass-in-pan-os/)
- **Sitecore: Server.Execute to bypass IIS auth controls** (2023-05-11, technique): A later Sitecore research round included several critical issues, some pre-auth. His favourite abused `Server.Execute` to bypass IIS controls (an auth bypass). [source](https://x.com/infosec_au/status/1656583035339575297) | [link 1](https://blog.assetnote.io/2023/05/10/sitecore-round-two/)
- **Sitecore round two, including Server.Execute IIS auth bypass:  —** (2023-05-11, writeup) [source](https://x.com/infosec_au/status/1656583035339575297) | [link 1](https://blog.assetnote.io/2023/05/10/sitecore-round-two/)
- **120 bugs in 120 days** (2016-07-29, technique): Early in his public bug-bounty writing he said he had found 120 bugs in 120 days and published a transparent post about that stretch. [source](https://x.com/infosec_au/status/759053308711403521) | [link 1](https://shubs.io/high-frequency-security-bug-hunting-120-days-120-bugs/)
- **120 bugs in 120 days:  —** (2016-07-29, writeup) [source](https://x.com/infosec_au/status/759053308711403521) | [link 1](https://shubs.io/high-frequency-security-bug-hunting-120-days-120-bugs/)
- **X-Forwarded-For / 403 bypass:  —** (2015-07-16, writeup) [source](https://x.com/infosec_au/status/621607513830469632) | [link 1](https://shubh.am/enumerating-ips-in-x-forwarded-headers-to-bypass-403-restrictions/)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Turn blind SSRF into a full response with redirect loops** (2025-06-23, technique): The Assetnote / Searchlight research team described a way to turn "bad" (blind) SSRF into "good" (full-response) SSRF using HTTP redirect loops and incremental status codes that leaked the full HTTP response. He said the idea might work elsewhere, not only in the original target. [source](https://x.com/infosec_au/status/1937103837334323472) | [link 1](https://slcyber.io/assetnote-security-research-center/novel-ssrf-technique-involving-http-redirect-loops/)
- **Fully blind SSRF to RCE on Ivanti Pulse Connect Secure** (2024-02-03, technique): He called CVE-2024-21893 (SSRF / auth bypass in Ivanti Pulse Connect Secure) a good example of what a fully blind SSRF can become (RCE), and pointed at the Assetnote post for a reliable payload and generation steps. [source](https://x.com/infosec_au/status/1753666094546780326) | [link 1](https://www.assetnote.io/resources/research/ivantis-pulse-connect-secure-auth-bypass-round-two)
- **Ivanti Pulse Connect Secure blind SSRF / auth bypass to RCE:  —** (2024-02-03, writeup) [source](https://x.com/infosec_au/status/1753666094546780326) | [link 1](https://www.assetnote.io/resources/research/ivantis-pulse-connect-secure-auth-bypass-round-two)
- **Surf — find hosts worth targeting for SSRF** (2023-12-17, technique): He noted that Surf, Assetnote's SSRF-candidate discovery tool, had passed 400 GitHub stars and said that despite its simplicity it had led him to critical SSRF findings. [source](https://x.com/infosec_au/status/1736363391487545367) | [link 1](https://github.com/assetnote/surf) | [link 2](https://tools.slcyber.io) | [link 3](https://x.com/infosec_au/status/1954910103649567014)
- **Chaining "bad" SSRF toward WebSphere Portal RCE** (2021-12-28, technique): An Assetnote post on turning a weak SSRF into a useful one: several SSRF bugs, a failed XXE chain, and a post-auth RCE in WebSphere Portal. [source](https://x.com/infosec_au/status/1475939436831514624) | [link 1](https://blog.assetnote.io/2021/12/26/chained-ssrf-websphere/)
- **Image-only blind SSRF: fetch Confluence's linkext7.gif** (2021-06-14, technique): If a blind SSRF can fetch images but not ICO files, look for Confluence on the internal network and request `/images/icons/linkext7.gif`. A successful fetch is a clean proof that you can reach internal resources. [source](https://x.com/infosec_au/status/1404302038964457472)
- **Talks** (2021-03-10, technique): At NahamCon he gave a short talk on approaching IIS testing, including a complex XXE that used local DTDs and a side-channel leak (the same class he used on an airline network in 2020; see [xxe-ssrf.md](xxe-ssrf.md)). The tweet itself only carried a photo, not a recording URL. [source](https://x.com/infosec_au/status/1369788605372100608) | [link 1](https://x.com/infosec_au/status/1794414615889424491) | [link 2](https://youtu.be/0OMmWtU2Y_g)
- **Glossary of Blind SSRF Chains** (2021-01-14, technique): After a public discussion started by @Rhynorater, Assetnote published a glossary of blind SSRF chains as a community reference. [source](https://x.com/infosec_au/status/1349817057873850368) | [link 1](https://blog.assetnote.io/2021/01/13/blind-ssrf-chains/) | [link 2](https://x.com/infosec_au/status/1434328794861432834) | [link 3](https://blog.assetnote.io/2021/01/13/blind-ssrf-chains/#confluence)
- **Surf (SSRF candidate discovery)** (date unknown, tool): Covered in [ssrf.md](ssrf.md). Repo: https://github.com/assetnote/surf — later also via https://tools.slcyber.io. [source](https://github.com/assetnote/surf) | [link 1](https://tools.slcyber.io)
- **React2shell-scanner and cpanel2shell-scanner** (date unknown, tool): Covered in [xxe-ssrf.md](xxe-ssrf.md) and [auth-bypass.md](auth-bypass.md). [source](https://github.com/assetnote/react2shell-scanner) | [link 1](https://github.com/assetnote/cpanel2shell-scanner)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **Magento PolyShell unauth upload to RCE (actively exploited):  —** (2026-03-26, writeup) [source](https://x.com/infosec_au/status/2037039373041230264) | [link 1](https://slcyber.io/research-center/magento-polyshell-unauthenticated-file-upload-to-rce-in-magento-apsb25-94/)
- **Sitecore XP 10.4 pre-auth RCE, CVE-2025-27218:  —** (2025-03-06, writeup) [source](https://x.com/infosec_au/status/1897563989770752199) | [link 1](https://slcyber.io/blog/sitecore-unsafe-deserialization-again-cve-2025-27218/)
- **Craft CMS pre-auth RCE from a PHP footgun, CVE-2024-56145 (~150k sites, figure as he po…** (2024-12-19, writeup) [source](https://x.com/infosec_au/status/1869565874807673308) | [link 1](https://www.assetnote.io/resources/research/how-an-obscure-php-footgun-led-to-rce-in-craft-cms)
- **Metabase pre-auth RCE via JDBC, CVE-2023-38646:  —** (2023-07-28, writeup) [source](https://x.com/infosec_au/status/1684723462919933952) | [link 1](https://blog.assetnote.io/2023/07/22/pre-auth-rce-metabase/)
- **Citrix ADC / NetScaler pre-auth RCE, CVE-2023-3519, part 2 (correct vulnerable endpoint…** (2023-07-24, writeup) [source](https://x.com/infosec_au/status/1683438211471933440) | [link 1](https://blog.assetnote.io/2023/07/24/citrix-rce-part-2-cve-2023-3519/)
- **Citrix ShareFile pre-auth RCE from a crypto flaw, CVE-2023-24489:  —** (2023-07-11, writeup) [source](https://x.com/infosec_au/status/1678578779571236865) | [link 1](https://blog.assetnote.io/2023/07/04/citrix-sharefile-rce/)
- **Sitecore pre-auth RCE (2021):  —** (2021-11-03, writeup) [source](https://x.com/infosec_au/status/1455816906691125254) | [link 1](https://blog.assetnote.io/2021/11/02/sitecore-rce/)

## XML external entities (XXE)

Library page: [XML external entities (XXE)](../library/xxe.md)

- **Next.js / RSC RCE WAF bypasses and react2shell-scanner** (2025-12-04, technique): For the Next.js / RSC RCE, he said it was possible to bypass both Vercel and Cloudflare, and most WAFs, and that people should patch rather than trust provider WAFs. Assetnote added WAF-aware checks that morning. [source](https://x.com/infosec_au/status/1996729020428538337) | [link 1](https://x.com/infosec_au/status/1996737719356297595) | [link 2](https://x.com/infosec_au/status/1997063075422429657) | [link 3](https://github.com/assetnote/react2shell-scanner)
- **AEM Forms: two pre-auth RCEs and one pre-auth XXE (at the time, one RCE and the XXE sti…** (2025-07-29, writeup) [source](https://x.com/infosec_au/status/1950107185414910264) | [link 1](https://slcyber.io/assetnote-security-research-center/struts-devmode-in-2025-critical-pre-auth-vulnerabilities-in-adobe-experience-manager-forms/)
- **HTML-encode the SYSTEM entity to get past Akamai's XXE filters** (2022-06-11, technique): He said you can bypass Akamai WAF XXE filters by HTML-encoding the `SYSTEM` entity inside the payload (he started a `<!DOCTYPE foo [ <!ENTITY % a "` example, then omitted the rest). He called it a neat trick and said he had used it that day. The post had no expanded article link in this crawl. [source](https://x.com/infosec_au/status/1535518959684157441)
- **Local DTDs plus a side channel: XXE to SSRF-with-response on IIS** (2020-12-24, technique): One of his favourite hacks of 2020: an XXE on an IIS server in a large airline network, using local DTDs and a side-channel leak to get SSRF *with* a response, which then led him to an Elasticsearch server. [source](https://x.com/infosec_au/status/1342051223554289665)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **MOVEit Transfer SQLi to RCE (they reproduced the vector and wrote it up with a slightly…** (2023-06-09, writeup) [source](https://x.com/infosec_au/status/1667002799593521153)
- **Bug Bounty Redacted episodes (method on camera)** (2022-05-17, technique): Episode 3 walked through reports on a Swagger API that led to XSS, SQL injection, and a WAF bypass in a regional web app. [source](https://x.com/infosec_au/status/1526706201483825152) | [link 1](https://youtu.be/vaA6Sj7huWg) | [link 2](https://x.com/infosec_au/status/1537601103352967168) | [link 3](https://www.youtube.com/watch?v=F7QvhHJB-ck)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Persistent XSS on every AEM Cloud instance, three times:  —** (2025-07-01, writeup) [source](https://x.com/infosec_au/status/1939951347991732247) | [link 1](https://slcyber.io/assetnote-security-research-center/how-we-got-persistent-xss-on-every-aem-cloud-site-thrice/)
- **Citrix Gateway pre-auth XSS, CVE-2023-24488 (he said 50k+ installs):  —** (2023-06-30, writeup) [source](https://x.com/infosec_au/status/1674786106381070342) | [link 1](https://blog.assetnote.io/2023/06/29/binary-reversing-citrix-xss/)
