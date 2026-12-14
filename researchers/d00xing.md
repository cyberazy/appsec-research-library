# @d00xing

- **Public profile:** [https://x.com/d00xing](https://x.com/d00xing)
- **Focus areas:** Fastly subdomain-only takeover, classic Azure cloudapp.net, cloud-init user-data, JWT/BOLA write-up shares
- **Items indexed:** 29 (technique: 20, tool: 6, writeup: 3), dated 2015-04-05 to 2021-11-29
- **Public posts reviewed at collection:** 225
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (13), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (4), [Cross-site scripting](#cross-site-scripting) (4), [Cloud misconfiguration](#cloud-misconfiguration) (3), [Subdomain takeover](#subdomain-takeover) (3), [Information disclosure and secrets](#information-disclosure-and-secrets) (1), [SQL injection](#sql-injection) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Collaboration** (2021-11-29, technique): He posted that he earned $1 for a Bugcrowd submission, linking his Bugcrowd profile (expanded `https://bugcrowd.com/d0xing`, unwound `https://bugcrowd.com/h/d0xing`). [tweet](https://x.com/d00xing/status/1465429640831541250) [source](https://x.com/d00xing/status/1465429640831541250) | [link 1](https://bugcrowd.com/d0xing) | [link 2](https://bugcrowd.com/h/d0xing)
- **Cero (certificate host enumeration)** (2021-03-30, technique): He replied to @Random_Robbie with [glebarez/cero](https://github.com/glebarez/cero). The tweet has no usage notes beyond the link. [tweet](https://x.com/d00xing/status/1376825026985480193) [source](https://x.com/d00xing/status/1376825026985480193) | [link 1](https://github.com/glebarez/cero)
- **What he says actually worked** (2020-05-26, technique): Asked what had worked for him, on 26 May 2020 he answered recon and automation. There are no tool names or a playbook in that reply. [tweet](https://x.com/d00xing/status/1265110905790005253) [source](https://x.com/d00xing/status/1265110905790005253) | [link 1](https://x.com/d00xing/status/1265522810459480066)
- **AS lookup** (2019-10-19, technique): He replied to a thread involving @Jhaddix with a link to [aslookup.com](https://aslookup.com/). The tweet itself has no extra commentary. [tweet](https://x.com/d00xing/status/1185671431302144001) [source](https://x.com/d00xing/status/1185671431302144001) | [link 1](https://aslookup.com/)
- **HackerOne milestones** (2019-10-09, technique): He said he had reached 1k reputation on HackerOne with a signal of 5+. [tweet](https://x.com/d00xing/status/1181967560104972296) [source](https://x.com/d00xing/status/1181967560104972296) | [link 1](https://hackerone.com/last-month) | [link 2](https://x.com/d00xing/status/1223406836080091136) | [link 3](https://x.com/d00xing/status/1265011887772766208)
- **GitHub and S3, not only GitHub** (2019-10-02, technique): He told @Random_Robbie that it was not only GitHub, but S3 buckets as well. The parent tweet is not in this collection, so the exact context (what was being searched) is not invented here. [tweet](https://x.com/d00xing/status/1179351873037488129) [source](https://x.com/d00xing/status/1179351873037488129)
- **Program and report-handling comments** (2019-08-18, technique): He remarked that a program might mark something "won't fix", give 5 points, and then fix it anyway. [tweet](https://x.com/d00xing/status/1163129961437380613) [source](https://x.com/d00xing/status/1163129961437380613) | [link 1](https://x.com/d00xing/status/1430610730332655617) | [link 2](https://x.com/d00xing/status/1430612375980412930) | [link 3](https://x.com/d00xing/status/1561762992236089344)
- **Massdns** (2019-07-22, technique): He replied to @HusseiN98D with a single word: Massdns. There is no command line or wordlist in the tweet. [tweet](https://x.com/d00xing/status/1153354853009240064) [source](https://x.com/d00xing/status/1153354853009240064)
- **Learning path and early hunting** (2019-05-06, technique): He said he learned a lot about recon, reverse shells, and privilege escalation while trying to root machines on Hack The Box. [tweet](https://x.com/d00xing/status/1125493297429012482) [source](https://x.com/d00xing/status/1125493297429012482) | [link 1](https://x.com/d00xing/status/1140737900776218624)
- **PagerDuty security training for engineers** (2018-05-05, tool): He shared PagerDuty's [Security training for engineers](https://sudo.pagerduty.com/for_engineers/). [tweet](https://x.com/d00xing/status/992667888128614402) [source](https://x.com/d00xing/status/992667888128614402) | [link 1](https://sudo.pagerduty.com/for_engineers/)
- **Hacker101** (2018-01-26, tool): He posted a link to [Hacker101](https://www.hacker101.com) with `#hackerone` and `#websec`. [tweet](https://x.com/d00xing/status/956927837956640768) [source](https://x.com/d00xing/status/956927837956640768) | [link 1](https://www.hacker101.com)
- **Docker seccomp** (2017-05-28, tool): He shared Docker's documentation on [seccomp for containers](https://docs.docker.com/engine/security/seccomp/), tagged `#docker`, `#container`, and `#security`. [tweet](https://x.com/d00xing/status/868768960266764289) [source](https://x.com/d00xing/status/868768960266764289) | [link 1](https://docs.docker.com/engine/security/seccomp/)
- **Node security resources (2016)** (2016-03-20, tool): He shared [nodesecurity.io/resources](https://nodesecurity.io/resources) under `#nodejs` and `#sec`. The tweet is a link share, not a walkthrough. [tweet](https://x.com/d00xing/status/711497295469158400) [source](https://x.com/d00xing/status/711497295469158400) | [link 1](https://nodesecurity.io/resources)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **BOLA deep-dive** (2020-01-12, technique): He shared a piece titled "A Deep Dive On The Most Critical API Vulnerability — BOLA". The tweet link expands to the Medium short URL `https://link.medium.com/cX6InVK1U2`. A follow of that short link from this box went through an `rsci.app.link` interstitial and did not produce a stable Medium article URL, so the destination slug is not invented here. [tweet](https://x.com/d00xing/status/1216380016935735297) [source](https://x.com/d00xing/status/1216380016935735297) | [link 1](https://link.medium.com/cX6InVK1U2)
- **JWT security article** (2019-11-24, technique): He posted a bare link that expands first to `https://research.securitum.com/jwt-json-web-token-security/`. That URL later redirected (and the API unwind pointed) at Securitum's general pentest-chronicles page (`https://securitum.com/pentest-chronicles.html` / a 404 on the older chronicles path). The first expanded path is the one recorded here. The tweet text has no additional commentary. [source](https://x.com/d00xing/status/1198717998648958976) | [link 1](https://research.securitum.com/jwt-json-web-token-security/) | [link 2](https://securitum.com/pentest-chronicles.html)
- **Kubernetes-related HackerOne report** (2019-07-31, writeup): He replied in a thread with @IanColdwater and linked [HackerOne report 341876](https://hackerone.com/reports/341876), saying "this one involves k8s". The tweet does not summarize the report, and the report may require a HackerOne login, so the contents are not invented here. [tweet](https://x.com/d00xing/status/1156456329973776384) [source](https://x.com/d00xing/status/1156456329973776384) | [link 1](https://hackerone.com/reports/341876)
- **Telia "mitt telia" app: SMS and cleartext passwords (2017)** (2017-08-06, writeup): He replied to @TeliaSverige that the issue was in the "mitt telia" app, and asked them to change to secure password handling as soon as possible, without relying on SMS and cleartext passwords. This is a public complaint / disclosure request, not a step-by-step exploit. [tweet](https://x.com/d00xing/status/894107741433802752) [source](https://x.com/d00xing/status/894107741433802752)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Intercepting proxy: broxy** (2020-12-06, tool): He replied to @0xsha with a link to [rhaidiz/broxy](https://github.com/rhaidiz/broxy). The tweet has no further description. [tweet](https://x.com/d00xing/status/1335619851747028994) [source](https://x.com/d00xing/status/1335619851747028994) | [link 1](https://github.com/rhaidiz/broxy)
- **Headless Chrome detection (article share)** (2018-01-18, technique): He posted a bare link to Intoli's article [It is *not* possible to detect and block Chrome headless](https://intoli.com/blog/not-possible-to-block-chrome-headless/). The tweet has no extra notes. [tweet](https://x.com/d00xing/status/954059232252514306) [source](https://x.com/d00xing/status/954059232252514306) | [link 1](https://intoli.com/blog/not-possible-to-block-chrome-headless/)
- **Broken Browser (Edge)** (2017-06-09, technique): He replied that a find was "cool" and that "edge is messed up", linking [brokenbrowser.com](http://www.brokenbrowser.com). He does not name a specific Edge bug in the tweet. [tweet](https://x.com/d00xing/status/873200535884767232) [source](https://x.com/d00xing/status/873200535884767232) | [link 1](http://www.brokenbrowser.com)
- **XSS training sites (2015)** (2015-08-03, technique): He posted "Learn the basics of XSS" with a link to [xss-game.appspot.com](https://xss-game.appspot.com/). [tweet](https://x.com/d00xing/status/628078878167310336) [source](https://x.com/d00xing/status/628078878167310336) | [link 1](https://xss-game.appspot.com/) | [link 2](http://www.xss-payloads.com/) | [link 3](https://x.com/d00xing/status/628566251963596800)

## Cloud misconfiguration

Library page: [Cloud misconfiguration](../library/cloud-misconfig.md)

- **Cloud-init user-data on disk** (2020-06-23, technique): He replied to @Random_Robbie with the path `/var/lib/cloud/instance/user-data.txt`. There is no extra exploit write-up in the tweet; the tip is the file location itself (cloud-init user-data, which can hold secrets or bootstrap scripts). [tweet](https://x.com/d00xing/status/1275414453002088449) [source](https://x.com/d00xing/status/1275414453002088449)
- **AWS audit tools: barq and Prowler** (2019-09-29, technique): He suggested two tools to @nnwakelam: [barq](https://github.com/Voulnet/barq) (first expanded path) and [Prowler](https://github.com/toniblyx/prowler) (first expanded path; that second link later unwound to `https://github.com/prowler-cloud/prowler`). He does not describe a specific finding from either tool. [tweet](https://x.com/d00xing/status/1178239755949166592) [source](https://x.com/d00xing/status/1178239755949166592) | [link 1](https://github.com/Voulnet/barq) | [link 2](https://github.com/toniblyx/prowler) | [link 3](https://github.com/prowler-cloud/prowler)
- **AWS ALB built-in authentication (article share)** (2018-05-31, technique): He shared the AWS blog post [Built-in Authentication in ALB](https://aws.amazon.com/blogs/aws/built-in-authentication-in-alb/) under an `#aws` tag. No additional exploit notes are in the tweet. [tweet](https://x.com/d00xing/status/1002104535228219392) [source](https://x.com/d00xing/status/1002104535228219392) | [link 1](https://aws.amazon.com/blogs/aws/built-in-authentication-in-alb/)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **Fastly: subdomain-only setups can still be taken over** (2020-05-07, technique): He wrote that Fastly takeovers are possible. [tweet](https://x.com/d00xing/status/1258334297041354752) [source](https://x.com/d00xing/status/1258334297041354752) | [link 1](https://x.com/d00xing/status/1258335729614303235)
- **Classic Azure / cloudapp.net** (2019-08-10, technique): He told @Random_Robbie that `azure vm create <name> ...` will create `<name>.cloudapp.net`. [tweet](https://x.com/d00xing/status/1160274286080339968) [source](https://x.com/d00xing/status/1160274286080339968) | [link 1](http://cloudapp.net) | [link 2](https://x.com/d00xing/status/1160105116571242497) | [link 3](https://x.com/d00xing/status/1160268161184411649)
- **Akamai: a CNAME that "shouldn't" be vulnerable** (2019-07-29, technique): He wrote that he was not sure how a takeover had been done: the subdomain had a CNAME to Akamai, which should not have been vulnerable according to EdOverflow's [can-i-take-over-xyz](https://github.com/EdOverflow/can-i-take-over-xyz). He does not describe the actual claim steps. This is recorded as an observation with uncertainty, not as a confirmed Akamai technique. [source](https://x.com/d00xing/status/1155797432720068608) | [link 1](https://github.com/EdOverflow/can-i-take-over-xyz)

## Information disclosure and secrets

Library page: [Information disclosure and secrets](../library/info-disclosure-secrets.md)

- **Pm2-webshell (exposed browser terminal)** (2015-06-11, tool): He shared an article about pm2-webshell exposing a fully capable terminal in the browser. The first expanded URL is `https://keymetrics.io/2015/06/10/pm2-ssh-expose-a-fully-capable-terminal-within-your-browser/`. This is a 2015 development-tool share, recorded because an exposed browser shell is useful attack-surface context; he does not describe a bounty finding. [source](https://x.com/d00xing/status/609108037090062336) | [link 1](https://keymetrics.io/2015/06/10/pm2-ssh-expose-a-fully-capable-terminal-within-your-browser/)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **SQL injection cheatsheet (2015 link share)** (2015-04-05, writeup): He shared a "SQL-injections cheatsheet" linking `http://ferruh.mavituna.com/sql-injection-cheatsheet-oku/`. The tweet is a resource share, not his own payload list. [tweet](https://x.com/d00xing/status/584677858100060160) [source](https://x.com/d00xing/status/584677858100060160) | [link 1](http://ferruh.mavituna.com/sql-injection-cheatsheet-oku/)
