# Insecure deserialization

- **Research theme:** Server-side injection and input handling
- **Scope:** Gadget chains and unsafe object deserialization in Java, PHP, .NET and others.
- **Entries:** 12 (2018 to 2026); technique: 5, writeup: 3, research: 3, advisory: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Serialized blobs in cookies/params/viewstate; gadget availability; integrity checks.
- Hunt configuration import, "test connection," and JDBC URL fields in admin consoles and CI.
- Look for old org.postgresql:postgresql versions (before the CVE-2022-21724 fixes) and Spring or other factory classes on the classpath.
- SSRF plus a JDBC gadget can also appear in "connect to this database" features.
- Hunt file/import APIs, CI configs, Helm-like templates, and "paste YAML" admin tools.
- Identify the language and loader (safe vs unsafe PyYAML, SnakeYAML constructors, current js-yaml defaults).
- For Java, check whether gadget classes exist; for Node, look for load results used as functions or concatenated into code.

## Annotated entries

### YAML parser vulnerabilities across languages

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-05-11 | **Type:** research
- **Source:** https://blog.chain0x0.com/blog/yaml%E8%A7%A3%E6%9E%90%E5%9C%A8%E5%90%84%E8%AF%AD%E8%A8%80%E7%8E%AF%E5%A2%83%E4%B8%8B%E7%9A%84%E6%BC%8F%E6%B4%9E

A compact cheat-sheet (the only post that names in the Notion authors field) showing unsafe YAML loaders in three ecosystems. The post gives short proof payloads; below is the idea only, not a drop-in chain.

### Two RCE methods when a Spring Boot file upload cannot overwrite files

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/Spring%20Boot%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E4%B8%8D%E8%83%BD%E8%A6%86%E7%9B%96%E7%9A%84%E4%B8%A4%E7%A7%8DRCE%E6%96%B9%E6%B3%95

Method 2 (called weak) plants a class on the load path and uses Fastjson type-name construction. Full annotation under [File upload](file-upload.md).

### PostgreSQL JDBC driver arbitrary code execution

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-29 | **Type:** advisory
- **Source:** https://blog.chain0x0.com/blog/PostgresQL%20JDBC%20Drive%20%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C

A local reproduction of the PostgreSQL JDBC driver issue commonly tracked as CVE-2022-21724: if an attacker can control the JDBC URL, query parameters `socketFactory` and `socketFactoryArg` can instantiate an arbitrary class with a string argument. Combined with Spring's ClassPathXmlApplicationContext, the argument can be a URL of a malicious Spring XML…

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-09-01 | @bountywriteups | writeup | Bug Bounty Writeup One Open Endpoint, 1,760 Files: How I Exposed MTN’s Staff Directory a | [post](https://x.com/bountywriteups/status/2094847891621969938) |
| 2026-07-13 | @SinSinology | technique | > gotta advertise the training > gotta advertise the training i'll cover 20 detailed CVEs | [post](https://x.com/SinSinology/status/2076602743670653200) |
| 2025-06-19 | @bountywriteups | writeup | Hacking APIs: Exploit Insecure Deserialization ([write-up](https://iaraoz.medium.com/hacking-apis-exploit-insecure-deserialization-10335afccde6?source=rss------bug_bounty-5)) | [post](https://x.com/bountywriteups/status/1935806909522886841) |
| 2021-05-30 | @srini0x00 | writeup | I was working on re-creating a ysoserial payload from scratch and came across this cool bl | [post](https://x.com/srini0x00/status/1398862557478146053) |
| 2021-02-02 | @PortSwiggerRes | research | A new deserialization gadget chain has been submitted to ysoserial by our researcher | [post](https://x.com/PortSwiggerRes/status/1356636420320952320) |
| 2020-12-20 | @infosec_au | technique | Why I love hacking IIS servers: - Case insensitive, amazing for content discovery - IIS Sh | [post](https://x.com/infosec_au/status/1340785029899698181) |
| 2020-01-09 | @pyn3rd | research | MySQL-JDBC unserialization RCE, disclosed in BlackHat Europe 2019.The attack controls the | [post](https://x.com/pyn3rd/status/1215303641944379393) |
| 2019-04-25 | @joaomatosf | technique | An useful payload to exploit the WebLogic 0day: "oracle.toplink.essentials.internal.sessio | [post](https://x.com/joaomatosf/status/1121442263190712323) |
| 2018-08-15 | @roman_soft | technique | Get RCE in PHP via phar:// wrapper. It turns out that its metadata is unserialize()'d lead | [post](https://x.com/roman_soft/status/1029790917358694402) |

