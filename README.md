# AppSec Research Library

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/cyberazy/appsec-research-library/badge)](https://scorecard.dev/viewer/?uri=github.com/cyberazy/appsec-research-library)

[![OpenSSF Best Practices Silver](https://www.bestpractices.dev/projects/18908/badge)](https://www.bestpractices.dev/en/projects/18908/silver)

[Architecture and threat model](ARCHITECTURE.md) · [Governance and review](GOVERNANCE.md) · [Local setup](CONTRIBUTING.md#local-checks)

[Browse the bibliography](https://cyberazy.github.io/appsec-research-library/) · [Release downloads](https://github.com/cyberazy/appsec-research-library/releases) · [Data quality](DATA_QUALITY.md)

Search by title or author, filter by year and compare publication counts. To find a source from the BibTeX download, paste its full citation key into search. Capitalization and surrounding spaces are ignored. If the year filter excludes the source, choose **All years**. The first release contains 716 distinct citations from 737 entries. Download the complete JSON, CSV or BibTeX bibliography from the site. [Search the release ZIP offline](docs/offline.md) with Python 3. Bibliographic metadata is provided for attribution and literature review. Check titles against the original before publication.

**Help improve the index.** [Share a reader experience](https://github.com/cyberazy/appsec-research-library/issues/new?template=feedback.yml) or select **Suggest a correction** beside any citation. [Choose a task by skill](CONTRIBUTING.md#choose-a-contribution) or [browse open starter tasks](https://github.com/cyberazy/appsec-research-library/contribute). You can contribute without writing code by testing an import, checking a title or documenting how the site works with your screen reader.

[Site view history](https://hits.sh/cyberazy.github.io/appsec-research-library/) counts requests for the Hits.sh badge on the published catalogue, separately from GitHub repository traffic. The badge uses a fixed URL with no referrer, search terms or visitor IDs. See the [counter privacy policy](https://hits.sh/privacy/). Counts start at installation and are approximate. Reloads and bots can add views, while blocking and caching can hide them. These are not unique visitor counts.

## About the collection

An annotated, taxonomy-driven bibliography of offensive web and application security research. It covers 737 entries from 276 researchers and practitioners, published between 2016 and 2026 and grouped into 35 vulnerability classes under 7 research themes.

A second dimension, the [researcher perspective](researchers/README.md), follows 31 public bug bounty and security researchers and indexes 873 techniques, tools and write-ups they shared (2015 to 2026), each summarised in my own words and mapped onto the same taxonomy.

I maintain this library alongside my own bug bounty work. It is how I track where real-world vulnerability research is heading, which techniques keep recurring across bug classes, and where open research questions remain.

## Citation index

To run locally with Python 3.11 or newer, run `python scripts/catalog.py`, then `python -m http.server 8000 --bind 127.0.0.1 --directory dist`. Open http://127.0.0.1:8000/ in a browser. The build uses only the Python standard library.

The generated `citations.csv` export contains the full deduplicated index with columns `id`, `title`, `author`, `date` and `url` in the same order as `citations.json`. Values starting with `=`, `+`, `-`, `@`, a tab or a carriage return (including after leading whitespace) are prefixed with a leading single quote (`'`) so spreadsheet applications treat them as text.

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Why this library exists

Most practical web security knowledge is published outside academic venues: researcher blogs, conference talks, disclosed bug bounty reports and short technical threads. That knowledge is scattered, short-lived and hard to cite. This repository organizes it the way a literature review would, with a fixed taxonomy, consistent metadata for each entry, a machine-readable dataset and an explicit curation method.

The themes match my research interests:

- **AI / LLM security:** prompt injection, agent and tool abuse, and AI-assisted vulnerability discovery
- **Web application and API security:** injection classes, client-side security, access control and business logic
- **Protocol-level and network-edge security:** HTTP request smuggling (desync), cache poisoning, host and header attacks
- **Black-box testing methodology:** reconnaissance, attack-surface discovery and mobile-API reversing
- **Vulnerability disclosure:** how findings are reported, triaged and published

## Two ways in

| View | Start from | Size | Entry point |
| --- | --- | --- | --- |
| **Library** | A vulnerability class | 737 entries, 35 classes | [Taxonomy](#taxonomy) below |
| **Researcher perspective** | A practitioner | 873 items, 31 researchers | [researchers/README.md](researchers/README.md) |

Each library category page links to the researchers whose shared techniques map to that class, and each researcher page links back to the category pages.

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

**Researcher perspective at a glance**

| Theme | Items | Researchers |
| --- | ---: | ---: |
| Reconnaissance and black-box methodology | 276 | 29 |
| Authentication, authorization and logic | 154 | 22 |
| Server-side injection and input handling | 143 | 21 |
| Client-side and browser security | 131 | 25 |
| AI / LLM security | 104 | 13 |
| Protocol, infrastructure and network-edge security | 50 | 18 |
| Outside the web taxonomy | 15 | 4 |

Of the 873 researcher items, 425 (49%) date from 2025 or 2026, and AI / LLM security already has 104 items from 13 researchers: practitioners now describe building and steering AI agents for vulnerability discovery as part of their everyday method.

The figures above can be regenerated from [`data/entries.csv`](data/entries.csv), [`data/researchers.csv`](data/researchers.csv) and [`data/researcher_techniques.csv`](data/researcher_techniques.csv) with [`scripts/stats.py`](scripts/stats.py).

## Research notes

Longer write-ups where I analyse a single piece of research in depth:

- [Smashing the token limit with overlapping fragments](notes/smashing-the-token-limit.md): CSS-injection token exfiltration reframed as graph reconstruction from overlapping n-grams (Alex Craig, PortSwigger Research, 2026).

## Curation method

1. **Collection.** Public posts and linked articles were gathered in November 2026 through bug-class-specific searches of X (Twitter), with pagination and a second, deeper query pass. Where a post linked to a blog article or report, the article was recorded as a linked write-up.
2. **Filtering.** Only high-signal entries were kept: write-ups, techniques, research, tools and training material. Congratulatory posts, motivational posts and event reminders were removed, and near-duplicate reshares were merged.
3. **Classification.** Each entry is assigned one primary vulnerability class and one entry type. Entries relevant to more than one class are cross-listed.
4. **Annotation.** 93 entries carry an annotation written in my own words. The others are indexed with date, author, type, a short identifying excerpt of the title and a link to the original.
5. **Researcher perspective.** In December 2026 the public X timelines of 31 researcher accounts were reviewed from account creation to the collection date. Posts with a reusable technique, tool or write-up were kept and summarised in my own words. Milestones, earnings, career chatter, jokes and posts without a source link were dropped. See [researchers/README.md](researchers/README.md#method).
6. **Validity.** Offensive techniques age quickly. Every category page reminds readers to verify a technique against current browsers, frameworks and defences.

## Repository layout

```
library/        one page per vulnerability class (annotations + index table)
researchers/    one page per tracked researcher + an index (researcher perspective)
notes/          in-depth research notes
data/           entries.csv: one row per library entry
                researchers.csv: one row per researcher
                researcher_techniques.csv: one row per researcher item
scripts/        statistics, validation, citation exports and link checks
site/           static website source
tests/          automated checks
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

## Dataset schema (`data/researcher_techniques.csv`)

| Column | Description |
| --- | --- |
| `handle` | Researcher's public X handle |
| `category` | Library category, or `other` for items outside the web taxonomy |
| `theme` | Research theme (as above, plus `other`) |
| `date` | Date of the post (YYYY-MM-DD, UTC, from the post ID where available) |
| `type` | technique, writeup, tool, learning |
| `title` | My short title for the item, or a short excerpt of a linked write-up title |
| `summary` | Own-words summary (empty for items indexed only by title and link) |
| `source_url` | Link to the original post |
| `other_urls` | Linked write-ups, tools or related posts, space-separated |
| `in_library` | `yes` if the same source is also in `entries.csv` |

`data/researchers.csv` holds one row per researcher: handle, public profile URL, my one-line summary of their focus areas, posts reviewed, items indexed, first and last item dates and the top three categories.

## Limitations

- The corpus is biased toward content shared on X by the bug bounty community. Academic papers are underrepresented and will be added over time.
- Entry types are assigned by keyword rules followed by spot checks, so some entries may be misclassified.
- The researcher perspective covers 31 accounts that I chose. It is not a ranking or a representative sample, and researcher items are classified by topic and keyword rules followed by spot checks.
- Links can rot. The original URL is kept as the citation of record.

## Copyright and licensing

- All original content belongs to its authors. This repository does **not** republish third-party articles or posts. It contains bibliographic metadata, short identifying excerpts, my own summaries and links to the originals.
- The original annotations, notes, taxonomy, dataset, site code, scripts and tests are licensed under [CC BY 4.0](LICENSE). Third-party dependencies retain their own licenses.
- If you are an author and want an entry corrected or removed, please contact me.

## Author

Hossein Abbasisardari ([@cyberazy](https://github.com/cyberazy)): security researcher and bug bounty hunter (HackerOne: `cyberazy`), M.Sc. in Computer Systems Architecture.
