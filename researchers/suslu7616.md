# @suslu7616

- **Public profile:** [https://x.com/suslu7616](https://x.com/suslu7616)
- **Focus areas:** YAML-suffix metadata SSRF, Next.js __nextDataReq cache poison, lab JWT crack / alg=none, IDOR write-up
- **Items indexed:** 34 (technique: 34), dated 2025-11-30 to 2026-10-26
- **Public posts reviewed at collection:** 586
- **Vulnerability classes:** [Cross-site scripting](#cross-site-scripting) (9), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (5), [SQL injection](#sql-injection) (5), [Server-side template injection](#server-side-template-injection) (3), [CORS misconfiguration](#cors-misconfiguration) (2), [LFI and path traversal](#lfi-and-path-traversal) (2), [Server-side request forgery](#server-side-request-forgery) (2), [Web cache poisoning and deception](#web-cache-poisoning-and-deception) (1), [Cross-site request forgery](#cross-site-request-forgery) (1), [IDOR / BOLA](#idor--bola) (1), [Business logic flaws](#business-logic-flaws) (1), [Open redirect](#open-redirect) (1), [Reconnaissance and methodology](#reconnaissance-and-methodology) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Jackson unknown-property reflection on a password-reset endpoint** (2026-05-29, technique): He said unknown JSON keys were reflected unescaped in a text/html `UnrecognizedPropertyException` from Jackson, on a password-reset endpoint. The probe key was a `<script>alert(1)</script>` field name, and the error text echoed "Unrecognized field" plus that key. He asked whether to treat it as a reflected XSS primitive. The screenshot is not transcribed. [source](https://x.com/suslu7616/status/2060277173089423745)
- **oncontentvisibilityautostatechange** (2026-02-02, technique): A newer event: `content-visibility:auto` plus `oncontentvisibilityautostatechange=alert(1)` on a custom element. He asked how to raise impact or chain it. [source](https://x.com/suslu7616/status/2018307935256916015)
- **onpointerover calling alert via a variable** (2026-01-17, technique): A custom-tag payload: `><whatever/onpointerover='var a=alert;a(1)'>`. [source](https://x.com/suslu7616/status/2012568088617668945)
- **<? plus an <a href> to an svg onload** (2025-12-29, technique): A shorter ecommerce payload: `<?` then an anchor whose `href` value is `><svg/onload=alert(1337)>`. [source](https://x.com/suslu7616/status/2005604694648086630)
- **Break a <style> block with an img title** (2025-12-26, technique): A style-context breaker: open `<style>`, start an `img title` that closes the style, then an `img` with `onerror=alert(1)`. [source](https://x.com/suslu7616/status/2004497903193387456)
- **Post labeled CVE-2025-55182 with a CSS expression example** (2025-12-03, technique): He posted under the heading "New React Vulnerability: CVE-2025-55182" and showed a PoC that assigns `x:expression(alert(1))` into a React `style` prop. That is what the tweet contains; this note does not add a separate CVE write-up. [source](https://x.com/suslu7616/status/1996249160899797121)
- **Split alert through regex-style string slices** (2025-12-02, technique): A comment-break plus `svg onload` that rebuilds `alert` from sliced `/al/` and `/ert/` sources, then calls it with `origin`. He said the XSS triggered. [source](https://x.com/suslu7616/status/1995885858134917362)
- **XSS in Swagger UI (video only)** (2025-12-01, technique): He said he found XSS on a Swagger UI. The demonstration is a video, which is not transcribed here. [source](https://x.com/suslu7616/status/1995456931339579568)
- **Break out of a tag, then a script, then alert(origin)** (2025-11-30, technique): A long breaker he used on a health site: several `>` characters, a `<marquee>` marker, a fake `</head>`, a dummy tag, a `</script>`, then `<script>alert(origin)</script>` and a trailing `<meta`. Tagged as a WAF bypass. [source](https://x.com/suslu7616/status/1995144188607033696)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Pinned: unauthenticated CRUD on a production admin panel** (2026-10-07, technique): Pinned post, addressed to @Hacker0x01: "Unauthenticated Full CRUD Access to Production Admin Panel (Broken Access Control)". The evidence is a screenshot, which is not transcribed here. No program name appears in the text. [source](https://x.com/suslu7616/status/2107737564899876967)
- **Crack a lab HS256 JWT, then raise the role** (2026-04-14, technique): The long post walks a lab JWT: find the token, crack the HMAC secret with hashcat mode 16500 and rockyou, then re-sign the payload with `"role":"admin"` and call an admin panel. Treat this as a lab walkthrough, not a live target. [source](https://x.com/suslu7616/status/2044056506425815340)
- **alg: none plus a role change (same lab token)** (2026-04-14, technique): A follow-up on the same lab token, labeled "algorithm confusion": set the header algorithm to `none`, change `role` from `user` to `admin`, and replay the token at the admin panel. (He used that label for an `alg=none` change, not a full RS-to-HS confusion.) [source](https://x.com/suslu7616/status/2044073941031919616)
- **Two authorization values read by different layers** (2026-04-11, technique): A short trick: he said the first authorization line (a "fake admin token") is what a frontend layer such as Nginx, Cloudflare or an API gateway reads, while the second line (a normal user token) is what the backend application reads, and that the order can be swapped. The illustration is only in a screenshot, which is not transcribed here. [source](https://x.com/suslu7616/status/2042901563618865165)
- **Password change body with email swapped in** (2026-02-26, technique): He captured a `PATCH /api/auth/v1/user-info/user_id/password` request in Burp, replaced the password field with an email value (and put an email address in that field), and said the request still succeeded. He asked whether that is a security issue. The host in the example is a placeholder `target-site.com`. Screenshot or further response details are not invented here. [source](https://x.com/suslu7616/status/2027120289906409792)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **Union to version()** (2026-09-28, technique): A union-based example prefixed with junk input: `-djsb '+union+select+1,2,version()--+`. [source](https://x.com/suslu7616/status/2104643326641414599)
- **URL-encoded stacked sleep** (2026-08-16, technique): A time-based payload written as a URL-encoded `+` around a `select sleep(5)` subquery: `'%2b(select*from(select(sleep(5)))a)%2b'`. [source](https://x.com/suslu7616/status/2088948091139289141)
- **XOR-wrapped sleep** (2026-07-28, technique): Another time-based shape: `0'XOR(if(now()=sysdate(),sleep(20),0))XOR'Z`. [source](https://x.com/suslu7616/status/2082092790905811306)
- **Delay functions by database** (2026-03-08, technique): A short list of time-based primitives: SQL Server `WAITFOR DELAY '0:0:10'`, MySQL `BENCHMARK()` and `sleep(10)`, PostgreSQL `pg_sleep(10)`. [source](https://x.com/suslu7616/status/2030663124919910844)
- **Error-based ExtractValue** (2025-12-06, technique): He reported an error-based SQL injection and showed `ExtractValue` concatenated with a `SELECT database()` subquery. [source](https://x.com/suslu7616/status/1997318937982210539)

## Server-side template injection

Library page: [Server-side template injection](../library/ssti.md)

- **Null byte after a Jinja expression** (2026-10-26, technique): A filter-bypass shape that tacks a Unicode null onto a `{{7*7}}` expression: `{{7*7}\u0000}`. [source](https://x.com/suslu7616/status/2114622047108354139)
- **Flask / Jinja arithmetic as a probe** (2026-08-18, technique): A template-injection probe: `{{'7'*7}}+{{7*7}}`, tagged SSTI / Flask / Python. [source](https://x.com/suslu7616/status/2089654737129898475)
- **PyYAML !!python/object/apply sleep** (2026-08-12, technique): For a YAML / `.yml` file upload, he showed a PyYAML gadget `!!python/object/apply:time.sleep [20]` as a time-delay check. [source](https://x.com/suslu7616/status/2087447627977671135)

## CORS misconfiguration

Library page: [CORS misconfiguration](../library/cors.md)

- **A paid CORS finding, evidence only in screenshots** (2026-02-12, technique): He posted that a CORS misconfiguration earned a bounty on Bugcrowd. The evidence is screenshots (and a link to another of his posts). I am not inventing the program name or the exact header values from those images. [source](https://x.com/suslu7616/status/2021992866302898413)
- **Reflected Origin plus credentials** (2026-02-05, technique): He showed a request whose `Origin` is reflected in `Access-Control-Allow-Origin`, together with `Access-Control-Allow-Credentials: true`. The attacker origin in the example is `http://evil.com`. Treat the other host values in the tweet as placeholders. [source](https://x.com/suslu7616/status/2019530402046881831) | [link 1](http://evil.com)

## LFI and path traversal

Library page: [LFI and path traversal](../library/lfi-path-traversal.md)

- **PHP filter wrapper** (2026-08-15, technique): A classic `php://filter/convert.base64-encode/resource=index.php` probe. [source](https://x.com/suslu7616/status/2088650821487428021)
- **LFI write-up with the payload only in a screenshot** (2025-12-14, technique): He said he found LFI on a site and asked what would be needed to reach RCE. The payload is only in the screenshot, which is not transcribed here. [source](https://x.com/suslu7616/status/2000165686346485846)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Markdown image / link wrapping a metadata URL** (2026-10-14, technique): A compact payload that wraps a metadata URL inside Markdown image-and-link syntax, labeled as an XSS-or-SSRF idea: `[![xss-or+ssrf+payload](https://metadata-url)](http://metadata+url)`. [source](https://x.com/suslu7616/status/2110281221838176681) | [link 1](https://metadata-url) | [link 2](http://metadata+url)
- **Decimal IP plus a .yaml query suffix** (2026-07-25, technique): If a sink requires the value to end with `.yaml`, he showed putting an AWS metadata path in a decimal IP URL and appending `?a=example.yaml`. The example targets `/latest/meta-data/iam/security-credentials/target-web-role`. The role name in the path is part of his illustration. [source](https://x.com/suslu7616/status/2080952846472610152)

## Web cache poisoning and deception

Library page: [Web cache poisoning and deception](../library/cache-poisoning-deception.md)

- **Next.js "stale elixir" example with __nextDataReq** (2026-04-11, technique): A long example against a placeholder host (`vulnerable-nextjs-site.com`). A normal `GET /poc` is contrasted with a Repeater request to `GET /poc?__nextDataReq=1` that also sends `x-now-route-matches: 1` and a User-Agent containing an `img onerror` XSS string. [source](https://x.com/suslu7616/status/2042923137377919198)

## Cross-site request forgery

Library page: [Cross-site request forgery](../library/csrf.md)

- **JSON avatar change vs form-urlencoded** (2026-04-11, technique): On a placeholder host (`ornek.com`), he showed a normal `POST /api/change-avatar` with `Content-Type: application/json` and an `avatar_url` body, then the same request as `application/x-www-form-urlencoded`. He said that if the second request still succeeds, CSRF is likely. Cookies in the example are dummy (`session=abc123`). The image URL in the body is an illustration. [source](https://x.com/suslu7616/status/2042982617201422548)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Beginner write-up: IDOR and token leakage** (2025-12-02, technique): He linked a Medium post he described as a beginner-friendly account of finding IDOR and a data leak in three days. The resolved URL is: [source](https://x.com/suslu7616/status/1995779155598713000) | [link 1](https://suslu7616.medium.com/e-ticaret-sitesinde-ke%C5%9Ffetti%C4%9Fim-i%CC%87ki-kritik-g%C3%BCvenlik-a%C3%A7%C4%B1%C4%9F%C4%B1-idor-ve-token-s%C4%B1z%C4%B1nt%C4%B1s%C4%B1-467955eba647)

## Business logic flaws

Library page: [Business logic flaws](../library/business-logic.md)

- **Naive form parser that splits on =** (2026-04-12, technique): He described a backend that splits a raw body on newlines, then treats a line as `key=value` if it contains `=`, or as a key with an empty value if it does not. He said chunked prefixes such as `3x=hello` are therefore stored in a broken way. The tweet includes a short JavaScript sketch of that parser and a MongoDB `updateOne` into a `navigation` collection. [source](https://x.com/suslu7616/status/2043280690184065232)

## Open redirect

Library page: [Open redirect](../library/open-redirect.md)

- **X-Forwarded-Host** (2026-08-21, technique): He pointed at an open redirect via the `X-Forwarded-Host` header, asked how to raise impact, and marked the finding out of scope. The request details are only in screenshots, which are not transcribed here. [source](https://x.com/suslu7616/status/2090763893094203588)

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Probe /.git/HEAD** (2025-12-12, technique): A short reminder to try `/.git/HEAD` on a target, with a defanged example `https://target[.]com/.git/HEAD`. [source](https://x.com/suslu7616/status/1999579965453369538) | [link 1](https://target[)
