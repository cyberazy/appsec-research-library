# Browser and V8 internals

- **Research theme:** Client-side and browser security
- **Scope:** Browser engine exploitation and browser-level security research.
- **Entries:** 4 (2026 to 2026); tool: 3, research: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- When a Chrome/V8 report depends on exact builds, do not trust navigator.userAgent alone.
- Probe navigator.userAgentData.getHighEntropyValues for fullVersionList and platformVersion.
- Match the leaked tag to chrome-for-testing or snapshot zips before rebasing offsets.
- When a public V8 exploit "just doesn't work," assume maps, fake-array bases, and OOB indexes moved, not that the bug is absent.
- Recompute map pointers and fake-object addresses on your exact build before touching sandbox-bypass stages.
- Record which numbers you invented vs which came from the upstream exploit.
- When porting a public Chrome exploit, recompute cage-base, dispatch-table magic, and scan start; do not paste offsets from another build.
- Use d8 plus debug-print / gdb to dump trusted instance data and confirm magics before running a full browser exploit.

## Annotated entries

### CVE-2024-5830 reproduction (part 2)

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-01-13 | **Type:** tool
- **Source:** https://blog.chain0x0.com/blog/CVE-2024-5830%E5%A4%8D%E7%8E%B0%EF%BC%88%E4%B8%8B%EF%BC%89

Second half of the CVE-2024-5830 notes: how to relocate offsets used in the public GitHub Security Lab exploit when bypassing the V8 sandbox, after part 1 already built in-sandbox arbitrary read/write. He documents three values: - **trustedOffset.

### How to leak the full Chrome version in practice

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-01-10 | **Type:** tool
- **Source:** https://blog.chain0x0.com/blog/chrome%E5%AE%9E%E6%88%98%E4%B8%AD%E5%A6%82%E4%BD%95%E6%B3%84%E9%9C%B2%E5%AE%8C%E6%95%B4%E7%89%88%E6%9C%AC%E5%8F%B7

Reduced User-Agent strings no longer carry a full Chrome version, which makes it hard to pick the right historical build when a public exploit's offsets depend on that version (the author mentions cases where DOMRect is required and d8 alone is not enough). The first half is operational advice for compiling a tagged Chromium on a high-spec, pay-per-use…

### CVE-2024-5830 reproduction (part 1)

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-01-10 | **Type:** tool
- **Source:** https://blog.chain0x0.com/blog/CVE-2024-5830%E5%A4%8D%E7%8E%B0%EF%BC%88%E4%B8%8A%EF%BC%89

Part 1 focuses on porting a public CVE-2024-5830 exploit to a chosen V8 build so you get arbitrary read/write inside the V8 sandbox, without explaining the bug's object-transition root cause (he points at the GitHub Security Lab blog "From object transition to RCE in the Chrome renderer"). Offsets he recomputes (some renamed vs the original exploit): -…

### Short notes on V8 security

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-01-04 | **Type:** research
- **Source:** https://blog.chain0x0.com/blog/%E6%B5%8F%E8%A7%88%E5%99%A8%E5%AE%89%E5%85%A8%E7%AE%80%E5%8D%95%E8%AE%B0%E5%BD%95

Study notes on reproducing public V8 exploits without fully reading the engine: get addrof, fakeobj, and OOB, then rebase offsets that differ across versions. He links chrome-for-testing zips and Chromium snapshots for old builds.

