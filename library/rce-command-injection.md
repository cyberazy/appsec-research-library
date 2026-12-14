# RCE and command injection

- **Research theme:** Server-side injection and input handling
- **Scope:** OS command injection, remote code execution chains and reproductions of public CVEs.
- **Entries:** 21 (2021 to 2026); writeup: 9, technique: 8, advisory: 2, research: 1, learning: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Shell metacharacters in processing pipelines; template->RCE; unsafe deserialization; upload->exec.
- When reproducing "MinIO update RCE" writeups, pin the old image and check MINIO_UPDATE_MINISIGN_PUBKEY.
- On real targets, this is only in play on outdated MinIO with a weak or unset update key; current releases should not accept that path.
- Fingerprint MinIO version banners before spending time on this class.
- After any SQLi or DB creds, enumerate SECURITY DEFINER functions, their search_path, and who owns them.
- Look for unqualified function names inside definer functions.
- List membership in powerful groups (including cloud-vendor admin roles).
- Treat pg_execute_server_program and COPY FROM PROGRAM as RCE, not just "DBA quirks."

## Annotated entries

### Contain Me If You Can (Cloud Security Championship challenge 2) writeup

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-02-01 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/Contain%20Me%20If%20You%20Can%28cloudsecuritychampionship%20challenge%202%29%20writeup

After capturing Postgres credentials he uses database command primitives and a kernel crash-handler container escape to get a host shell. Full annotation under [Cloud misconfiguration](cloud-misconfig.md).

### CVE-2024-5830 reproduction (part 2)

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-01-13 | **Type:** advisory
- **Source:** https://blog.chain0x0.com/blog/CVE-2024-5830%E5%A4%8D%E7%8E%B0%EF%BC%88%E4%B8%8B%EF%BC%89

Part 2 is the V8 sandbox-bypass / renderer follow-on after in-sandbox read/write, ending in a proof command. Full annotation under [Browser and V8 internals](browser-v8-chrome.md).

### Short notes on V8 security

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-01-04 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E6%B5%8F%E8%A7%88%E5%99%A8%E5%AE%89%E5%85%A8%E7%AE%80%E5%8D%95%E8%AE%B0%E5%BD%95

The notes walk addrof/fakeobj/OOB to public V8 CVEs whose end state is renderer command execution. Full annotation under [Browser and V8 internals](browser-v8-chrome.md).

### Spring Boot interceptor tips

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-07-17 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/Spring%20boot%E6%8B%A6%E6%88%AA%E5%99%A8%E7%9A%84%E5%B0%8Ftips

The interceptor bypass was found while reaching an unauthenticated RCE; the post explains why encoded paths then returned HTTP 400. Full annotation under [Authentication bypass and account takeover](auth-bypass-ato.md).

### YAML parser vulnerabilities across languages

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-05-11 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/yaml%E8%A7%A3%E6%9E%90%E5%9C%A8%E5%90%84%E8%AF%AD%E8%A8%80%E7%8E%AF%E5%A2%83%E4%B8%8B%E7%9A%84%E6%BC%8F%E6%B4%9E

Unsafe YAML loaders in Python and Java are shown as object-construction paths to command execution. Full annotation under [Insecure deserialization](deserialization.md).

### Command-injection notes

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-12-10 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%80%BB%E7%BB%93

A short taxonomy of command injection when user input (called `test` in the examples) is concatenated into a shell command such as a curl of a hostname built from that input. - **Unquoted concatenation.

### PostgreSQL JDBC driver arbitrary code execution

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/PostgresQL%20JDBC%20Drive%20%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C

CVE-2022-21724 plus a Spring XML factory ends in process execution from a crafted JDBC URL. Full annotation under [Insecure deserialization](deserialization.md).

### Two RCE methods when a Spring Boot file upload cannot overwrite files

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/Spring%20Boot%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E4%B8%8D%E8%83%BD%E8%A6%86%E7%9B%96%E7%9A%84%E4%B8%A4%E7%A7%8DRCE%E6%96%B9%E6%B3%95

Method 1 writes a new per-user crontab when overwrite of existing files is blocked. Full annotation under [File upload](file-upload.md).

### minio RCE reproduction pitfalls

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/minio%20rce%E5%A4%8D%E7%8E%B0%E8%B8%A9%E5%9D%91

A short "gotcha" note, not a full RCE writeup. While reproducing a known MinIO issue (information leak leading to RCE via the update mechanism, as described by pow1e), every attempt failed with `mc: Unable to update the server`.

### PostgreSQL privilege-escalation notes

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-28 | **Type:** research
- **Source:** https://blog.chain0x0.com/blog/postgresql%E6%9D%83%E9%99%90%E6%8F%90%E5%8D%87%E6%80%BB%E7%BB%93

A study note on escalating a low-privilege database session (for example after SQLi or leaked credentials) inside PostgreSQL. **Recon.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-07 | @samwcyo | writeup | Had some time off of work and was finally able to release a few blog posts: the first is a ([write-up](https://samcurry.net/forgerock)) | [post](https://x.com/samwcyo/status/2119030320171266117) |
| 2026-11-07 | @samwcyo | writeup | The second blog post is about an RCE on a hosting provider that allowed us (, ([write-up](https://samcurry.net/wardogs)) | [post](https://x.com/samwcyo/status/2119030321505079440) |
| 2026-06-26 | @intigriti | technique | Latest Bug Bytes is live! This month's issue is as usual packed with bug bounty tips: | [post](https://x.com/intigriti/status/2070539592684515806) |
| 2025-12-04 | @Bugcrowd | advisory | A critical RCE vulnerability (CVE-2025-55182) in React Server Components was disclosed on | [post](https://x.com/Bugcrowd/status/1996612405829480823) |
| 2025-10-15 | @bughuntar | technique | BUG BOUNTY TIP - RCE Never ignore custom HTTP headers! An RCE bug can hide in plain sigh | [post](https://x.com/bughuntar/status/1978465180389654724) |
| 2025-08-22 | @gabbytech01 | writeup | OS Command Injection done from Burp Suite Writeup on how to exploit it very soon | [post](https://x.com/gabbytech01/status/1958903498356961294) |
| 2022-10-15 | @haxor31337 | writeup | I found an RCE that comes from a secret leak in the JS source file. Always look and mine t | [post](https://x.com/haxor31337/status/1581124709311475712) |
| 2022-06-07 | @0xdea | writeup | Here's my writeup for CVE-2022-26531 and CVE-2022-26532 that covers multiple vulnerabiliti | [post](https://x.com/0xdea/status/1534066216993693696) |
| 2021-09-28 | @CyCatz_Official | technique | OS Command Injection 1. Impact of OS Command Injection 2. How to | [post](https://x.com/CyCatz_Official/status/1442757285143482372) |
| 2021-04-09 | @Virdoex_hunter | learning | First one on ncscnl government vdp Bug : Blind command injection Tip : solve portswigger o | [post](https://x.com/Virdoex_hunter/status/1380544856154632199) |
| 2021-03-17 | @secureitmania | writeup | Checkout my latest BugBounty writeup os command injection | [post](https://x.com/secureitmania/status/1372187015194701824) |

## Techniques shared by tracked researchers

31 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@Zaddyzaddy](../researchers/Zaddyzaddy.md#rce-and-command-injection) (9), [@infosec_au](../researchers/infosec_au.md#rce-and-command-injection) (7), [@_jensec](../researchers/_jensec.md#rce-and-command-injection) (4), [@hacker_](../researchers/hacker_.md#rce-and-command-injection) (3), [@a7mad__n1](../researchers/a7mad__n1.md#rce-and-command-injection) (2), [@migtissera](../researchers/migtissera.md#rce-and-command-injection) (2), [@rez0__](../researchers/rez0__.md#rce-and-command-injection) (2), [@m0chan98](../researchers/m0chan98.md#rce-and-command-injection) (1), [@Paaastha](../researchers/Paaastha.md#rce-and-command-injection) (1)
