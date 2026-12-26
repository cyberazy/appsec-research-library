# Data quality and coverage

The publication unit is a distinct source URL from the main library. A source may appear under several classifications. Exact URL matches collapse to the first row in file order. The citation key is the prefix appsec followed by the first 16 hexadecimal characters of the URL’s SHA-256 digest. Source titles may be excerpts. Dates describe the cited post or article.

The yearly chart counts distinct URLs. Counts of entries, researchers and indexed items describe separate tables and must not be added together. The second collection is represented only by aggregate counts in the website and exports.

## Initial exceptions

In data/researcher_techniques.csv, the optional other_urls column has local example addresses on lines 190 and 191, truncated illustrative addresses on lines 219 and 733 and an escaped example on line 850. The validator reports these entries, and the original source data is preserved. No network request is made to them. Line numbers refer to the 1.0.0 snapshot.

Unresolved filenames in the original researcher notes are retained as plain text. The reading page for rez0__ points to the current location of a moved document. The original URL remains in the source CSV.

## Link checks

The offline check verifies Markdown paths and URL syntax. A weekly job checks external documentation links on a restricted set of trusted hosts. It does not follow redirects or request arbitrary URLs from submissions. Missing pages fail the audit. Temporary network failures, redirects, access restrictions and rate limits require human review. Research citations are retained even when a publisher withdraws a page. An HTTP response alone cannot establish that the cited content is unchanged.
