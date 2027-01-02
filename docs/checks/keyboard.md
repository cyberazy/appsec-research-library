# Check citation pagination with the keyboard

Use this check for [issue 30](https://github.com/cyberazy/appsec-research-library/issues/30).
It tests whether someone can reach the last page and return without a mouse.

## Reproduce

Run `python scripts/catalog.py` from the repository root, then
`python -m http.server 8000 --bind 127.0.0.1 --directory dist`.
Open <http://127.0.0.1:8000/> in a fresh tab. Wait for the list to load.
Leave the sort order unchanged.

1. Press Tab, then Enter on **Skip to search**. Type `security` and press Tab.
   Choose 2025 in **Publication year**. Expect 17 results on the revision below.
   If the data changes, choose a filter yielding 16 to 30 matches for two pages.
2. Tab through Sort by, Reset and the two links per result. Expect Next after
   the last link. Previous should be disabled and skipped.
3. Press Enter. Expect focus on the status showing the final range. Tab through
   the remaining links to Previous. Press Tab once more. Expect the footer
   author link because Next is disabled.
4. Press Shift+Tab to return to Previous, then Enter. Expect the first range
   and focus on the status again. Verify Previous is disabled and Next enabled.

## Observed on 2027-01-02

Revision `eff8f6a0e9c4b906199850d731a67afe9e0c602b`, Windows, headless Chrome
159.0.8154.113. Both 320 x 800 CSS pixels (dark) and 1280 x 800 (light) passed.

| Starting focus | Action | Observed focus and result |
| --- | --- | --- |
| Year | Tab 33 times | Next, rows 1–15 of 17 |
| Next | Enter | Status, rows 16–17 of 17 |
| Status | Tab 5 times | Previous |
| Previous | Tab, then Shift+Tab | Footer author link, then Previous |
| Previous | Enter | Status, rows 1–15 of 17 |

The automated run used Playwright keyboard input and served built files through
a local request handler. It checked the focused element, ranges and disabled
states. Visible focus and screen reader announcements still need human review.
