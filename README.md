# AppSec Research Library

An annotated, taxonomy-driven bibliography of offensive web and application security research. It covers 737 entries from 276 researchers and practitioners, published between 2016 and 2026 and grouped into 35 vulnerability classes under 7 research themes.

I maintain this library alongside my own bug bounty work. It is how I track where real-world vulnerability research is heading, which techniques keep recurring across bug classes, and where open research questions remain.

## Why this library exists

Most practical web security knowledge is published outside academic venues: researcher blogs, conference talks, disclosed bug bounty reports and short technical threads. That knowledge is scattered, short-lived and hard to cite. This repository organizes it the way a literature review would, with a fixed taxonomy, consistent metadata for each entry, a machine-readable dataset and an explicit curation method.

The themes match my research interests:

- **AI / LLM security:** prompt injection, agent and tool abuse, and AI-assisted vulnerability discovery
- **Web application and API security:** injection classes, client-side security, access control and business logic
- **Protocol-level and network-edge security:** HTTP request smuggling (desync), cache poisoning, host and header attacks
- **Black-box testing methodology:** reconnaissance, attack-surface discovery and mobile-API reversing
- **Vulnerability disclosure:** how findings are reported, triaged and published

## Taxonomy

| Theme | Focus | Categories (entries) | Total |
| --- | --- | --- | ---: |
| **AI / LLM security** | Security of LLM-integrated applications and AI agents; AI-assisted vulnerability discovery. | [LLM / AI security and prompt injection](library/llm-ai-prompt-injection.md) (12) | 12 |
| **Server-side injection and input handling** | Classic web vulnerability classes where untrusted input reaches an interpreter, parser or file system. | [SQL injection](library/sqli.md) (35), [NoSQL injection](library/nosqli.md) (9), [LDAP / XPath injection](library/ldap-xpath-injection.md) (22), [Server-side template injection](library/ssti.md) (20), [RCE and command injection](library/rce-command-injection.md) (21), [XML external entities (XXE)](library/xxe.md) (10), [Insecure deserialization](library/deserialization.md) (12), [LFI and path traversal](library/lfi-path-traversal.md) (9), [Server-side request forgery](library/ssrf.md) (27), [File upload](library/file-upload.md) (23) | 188 |
| **Client-side and browser security** | Vulnerabilities that live in the browser security model: origins, the DOM and JavaScript runtimes. | [Cross-site scripting](library/xss.md) (120), [DOM clobbering and client-side attacks](library/dom-clobbering-client-side.md) (15), [Prototype pollution](library/prototype-pollution.md) (19), [Clickjacking and UI redressing](library/clickjacking-ui.md) (11), [CORS misconfiguration](library/cors.md) (9), [Cross-site request forgery](library/csrf.md) (18), [Open redirect](library/open-redirect.md) (16), [Browser and V8 internals](library/browser-v8-chrome.md) (4) | 212 |
| **Protocol, infrastructure and network-edge security** | Flaws in how HTTP intermediaries, caches, DNS and cloud infrastructure interpret traffic. | [HTTP request smuggling / desync](library/request-smuggling.md) (40), [Web cache poisoning and deception](library/cache-poisoning-deception.md) (27), [Host header attacks](library/host-header.md) (4), [CRLF and header injection](library/crlf-header-injection.md) (11), [WebSocket security](library/websocket.md) (11), [Subdomain takeover](library/subdomain-takeover.md) (11), [Cloud misconfiguration](library/cloud-misconfig.md) (9) | 113 |
| **Authentication, authorization and logic** | Identity, access-control and application-logic flaws, mostly in APIs. | [Authentication bypass and account takeover](library/auth-bypass-ato.md) (40), [IDOR / BOLA](library/idor-bola.md) (19), [Business logic flaws](library/business-logic.md) (12), [Race conditions](library/race-condition.md) (19), [GraphQL and API security](library/graphql-api.md) (31), [Information disclosure and secrets](library/info-disclosure-secrets.md) (6) | 127 |
| **Reconnaissance and black-box methodology** | How attack surface is discovered and tested without source code. | [Reconnaissance and methodology](library/recon-methodology.md) (60), [Mobile reversing and hidden endpoints](library/mobile-reversing-endpoints.md) (24) | 84 |
| **Emerging areas** | Areas outside classic web security covered by a small number of entries. | [Smart contract security](library/smart-contract.md) (1) | 1 |

## Corpus at a glance

**Entries by type**

| Type | Entries | Meaning |
| --- | ---: | --- |
| writeup | 220 | Vulnerability write-up or disclosed report |
| technique | 375 | Technique, payload or methodology note |
| research | 56 | Primary research: talks, whitepapers, papers or research announcements |
| tool | 45 | Tool or tooling release |
| learning | 36 | Lab, course or training material |
| advisory | 5 | Advisory, CVE or security news |

**Entries by publication year**

| Year | Entries |
| --- | ---: |
| 2016 | 2 |
| 2017 | 4 |
| 2018 | 11 |
| 2019 | 27 |
| 2020 | 51 |
| 2021 | 45 |
| 2022 | 66 |
| 2023 | 66 |
| 2024 | 109 |
| 2025 | 180 |
| 2026 | 176 |

Most entries come from 2024 to 2026. Two trends stand out: AI and LLM attack surfaces have emerged as a bug class of their own, and protocol-level research such as HTTP desync and cache attacks continues to move from conference talks into day-to-day hunting practice.

The figures above can be regenerated from [`data/entries.csv`](data/entries.csv) with [`scripts/stats.py`](scripts/stats.py).

## Research notes

Longer write-ups where I analyse a single piece of research in depth:

- [Smashing the token limit with overlapping fragments](notes/smashing-the-token-limit.md): CSS-injection token exfiltration reframed as graph reconstruction from overlapping n-grams (Alex Craig, PortSwigger Research, 2026).

## Curation method

1. **Collection.** Public posts and linked articles were gathered in November 2026 through bug-class-specific searches of X (Twitter), with pagination and a second, deeper query pass. Where a post linked to a blog article or report, the article was recorded as a linked write-up.
2. **Filtering.** Only high-signal entries were kept: write-ups, techniques, research, tools and training material. Congratulatory posts, motivational posts and event reminders were removed, and near-duplicate reshares were merged.
3. **Classification.** Each entry is assigned one primary vulnerability class and one entry type. Entries relevant to more than one class are cross-listed.
4. **Annotation.** 93 entries carry an annotation written in my own words. The others are indexed with date, author, type, a short identifying excerpt of the title and a link to the original.
5. **Validity.** Offensive techniques age quickly. Every category page reminds readers to verify a technique against current browsers, frameworks and defences.

## Repository layout

```
library/        one page per vulnerability class (annotations + index table)
notes/          in-depth research notes
data/           entries.csv: one row per entry (machine-readable)
scripts/        stats.py: reproduces the corpus statistics
```

## Dataset schema (`data/entries.csv`)

| Column | Description |
| --- | --- |
| `category` | Vulnerability class (matches the file name in `library/`) |
| `theme` | Research theme: ai, server, client, protocol, access, recon, emerging |
| `date` | Publication date of the source (YYYY-MM-DD, UTC) |
| `author` | Author handle or name as shown on the source |
| `type` | research, writeup, technique, tool, learning, advisory |
| `title` | Short identifying excerpt of the source title |
| `source_url` | Link to the original post or article |
| `writeup_urls` | Linked blog posts or reports, space-separated |
| `annotated` | `yes` if the entry has an own-words annotation |

## Limitations

- The corpus is biased toward content shared on X by the bug bounty community. Academic papers are underrepresented and will be added over time.
- Entry types are assigned by keyword rules followed by spot checks, so some entries may be misclassified.
- Links can rot. The original URL is kept as the citation of record.

## Copyright and licensing

- All original content belongs to its authors. This repository does **not** republish third-party articles or posts. It contains bibliographic metadata, short identifying excerpts, my own summaries and links to the originals.
- My own annotations, notes, taxonomy and dataset are licensed under [CC BY 4.0](LICENSE).
- If you are an author and want an entry corrected or removed, please contact me.

## Author

Hossein Abbasi Sardari ([@cyberazy](https://github.com/cyberazy)): security researcher and bug bounty hunter (HackerOne: `cyberazy`), M.Sc. in Computer Systems Architecture.
