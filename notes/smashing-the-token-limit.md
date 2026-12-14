# Smashing the token limit with overlapping fragments

**Source:** https://portswigger.net/research/smashing-the-token-limit

- **Author:** Alex Craig (PortSwigger Researcher), introduced in the post by Gareth Heyes
- **Published:** 5 October 2026, 15:04 UTC (6 October 2026, 02:04 AEDT, Australia/Sydney)
- **Updated:** 28 October 2026, 08:23 UTC (28 October 2026, 19:23 AEDT, Australia/Sydney)
- **Related prior work:** Gareth Heyes, "CSS: the bomb inside your inbox" (single-stylesheet CSS exfiltration of a login token, without recursively loading a new stylesheet per character)

This is a research summary, not a reprint of the original article.

## What the paper is about

CSS injection can leak a secret (CSRF token, API key, authenticity token, and similar values in URLs or attributes) by asking the browser which short character chunks appear in that value. Gareth Heyes previously showed this can be done with a single huge stylesheet. That payload was enormous — about 257.69 MB of CSS to recover a 12-character hex token.

Alex Craig shows that the reports from those short overlapping chunks can be treated as a graph and stitched back into the full token. With a smarter choice of which chunk lengths to query, the same 12-character result needs far less CSS. Spending Gareth's original CSS budget instead of shrinking the sheet, the method can reconstruct tokens hundreds of characters long. Recursive `@import` chains are not required.

## Key findings and techniques

- **Overlapping fragments are enough to rebuild a token.** The CSS can say which short chunks appear somewhere in the link, but not where they appear. That is still enough to start reconstruction. For the example token `c2e16a1781ed`, successive 3-character chunks such as `c2e`, `2e1`, `e16`, and `16a` each share two characters with the next. Reading them left to right yields `c2e16a`, and the same walk continues to the end.
- **Reconstruction is a graph walk.** Each chunk can be drawn as an edge from its prefix to its suffix (for example, `c2e` is an arrow from `c2` to `2e`). Following the arrows builds the token one character at a time. Start-of-token and end-of-token checks from Gareth's method mark where the route should begin and finish.
- **Ambiguous joins are the main failure mode.** Two chunks can fit together on the graph even if they came from different parts of the URL. If a chunk appears twice, the CSS still reports it only once, with no position. Several routes may exist between the reported start and end, so the reconstruction script must count every token that fits, not stop at the first plausible one.
- **Longer chunks disambiguate joins, but cost grows fast.** A 4-character report such as `c2e1` confirms that `c2e` and `2e1` really appeared together. For hex, checking every 3-character chunk takes 4,096 CSS rules; every 4-character chunk takes 65,536. The research problem is how to buy that extra certainty without making the stylesheet sixteen times larger.
- **The test harness avoids overfitting one URL.** Tests used Gareth's Medium-example URL shape: each run generated a fresh 12-character hex token and fresh values for the 32 hex characters already present in a `source` parameter, keeping the rest of the URL and the grouping of those characters the same. The harness recorded which chunks appeared anywhere (once each, no positions), then asked the script to count fitting tokens given those chunks, the reported start and end, and the token length. Final setups were checked on 100,000 newly generated URLs (30,000 for the long-token runs).
- **Two-character chunks alone are too ambiguous.** A 2-character-only sheet was tiny (around 46 KB), but not one of 20,000 test URLs produced five or fewer candidate tokens.
- **Mixed 2- and 3-character checks shrink the 12-character payload.** Proposed joins were split by the middle character: `0` through `d` used a stronger 3-character check; `e` and `f` fell back to a cheaper 2-character check. Fourteen of the sixteen groups needed 3-character CSS rules. That sheet was 223,365 bytes with 4,128 selectors, and it met the "at most five candidates at least 90% of the time" target (96,398 / 100,000 runs). Thirteen groups only reached about 80%.
- **Selective 4-character checks reach a single unique candidate.** Adding 4-character checks in groups by first character, through the `e` group, produced 99,114 / 100,000 runs with exactly one candidate. That sheet was 1,334,437 bytes with 25,088 selectors, and met the "single correct candidate at least 99% of the time" target.
- **Those 12-character sheets are orders of magnitude smaller than the original.** Compared with Gareth's published generator at 257.69 MB for the 12-character example, the new sheets are roughly 1,150 times and 193 times smaller. The author notes these are the smallest setups found that met the two targets, not a proof that no better choice of checks exists.
- **The same CSS budget can smash the length limit.** Using an estimated budget of 257,691,933 bytes from Gareth's generator, the long-token sheet checks every 5-character hex chunk (1,048,576 rules) plus a subset of 6-character checks (those beginning with `a`, `b`, `c`, or `d`) to reject false joins between 5-character reports. The sheet has 4,268,032 selectors and is 257,029,661 bytes, just under budget. Checking every 6-character chunk would have needed more than 16 million additional rules and did not fit.
- **Measured maximum token lengths under that budget:**
  - 99% one-guess target: **210 hex characters** (29,753 / 30,000 URLs left exactly one candidate)
  - 90% five-guess target: **640 hex characters** (27,158 / 30,000 URLs left five or fewer candidates)
  - Both results still clear their targets after allowing for sampling error.
- **The method is not limited to hex, but alphabet size changes the payload.** Gareth packaged the technique as a Burp AT skill (enabled by default, tested across ten labs). In a lab with a hidden 44-character token using uppercase, lowercase, and digits (62-character alphabet), checking every 3-character chunk would take 238,328 rules. Burp AT switched to 2-character chunks (3,844 to check) and rewrote both the CSS and the stitching script.
- **Recursive imports are not required.** The wider point is that one stylesheet can collect overlapping chunks, and ordering happens afterwards. If a CSS injection was previously written off because recursive imports were blocked, it may be worth another look.

## Practical takeaways for a bug hunter

- Revisit CSS injection (and related exfiltration sinks such as style tags, injected selectors, or attacker-controlled stylesheets) even when the secret is long: CSRF tokens, authenticity tokens, API keys, and similar values in `href`, hidden inputs, `meta`, `data-*` attributes, `title`, or form actions.
- You do not need a per-character recursive `@import` chain. Collect overlapping n-grams with one sheet, then stitch offline. This matters when imports, redirects, or multiple round-trips are blocked.
- Choose chunk length from the alphabet. Hex can afford longer chunks; mixed alphanumeric usually needs shorter chunks or the selector count explodes.
- Expect leftover candidate sets, not always a unique token. A five-candidate result can still be useful if you can try a small number of guesses or combine the leak with another oracle.
- False joins grow with token length: chunks from different positions can form a convincing wrong route. Selective longer-chunk checks are the main way to prune those routes without paying for the full next-length combinatorics.
- Burp AT can generate the CSS and return a report that includes the stitching script, so the payload does not have to be built from scratch. Example prompt from the article:

  ```
  I want you to exploit this CSS injection:
  https://portswigger-labs.net/token-scripts/07-authenticity-token.php
  The injection occurs in a POST param called q
  ```

- Public labs to practise on (from the article):

  - https://portswigger-labs.net/token-scripts/01-href-token.php
  - https://portswigger-labs.net/token-scripts/02-hidden-csrf.php
  - https://portswigger-labs.net/token-scripts/03-csrf-token-sha256.php
  - https://portswigger-labs.net/token-scripts/04-meta-csrf.php
  - https://portswigger-labs.net/token-scripts/05-data-token-div.php
  - https://portswigger-labs.net/token-scripts/06-apikey-input-value.php
  - https://portswigger-labs.net/token-scripts/07-authenticity-token.php
  - https://portswigger-labs.net/token-scripts/08-title-attr-token.php
  - https://portswigger-labs.net/token-scripts/09-form-action-token.php
  - https://portswigger-labs.net/token-scripts/10-data-csrf-button.php

## Results table (from the article)

| Challenge | CSS | Selectors | Largest passing result |
| --- | --- | --- | --- |
| 12 characters, 99% with one guess | 1.33 MB | 25,088 | 12 characters |
| 12 characters, 90% with up to five guesses | 223 KB | 4,128 | 12 characters |
| Gareth's CSS budget, 99% with one guess | 257.03 MB | 4,268,032 | 210 characters |
| Gareth's CSS budget, 90% with up to five guesses | 257.03 MB | 4,268,032 | 640 characters |

## Source

https://portswigger.net/research/smashing-the-token-limit
