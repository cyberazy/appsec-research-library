# Check long citation titles and authors

Use a disposable checkout. Run `python scripts/catalog.py` and serve the output with
`python -m http.server 8000 --bind 127.0.0.1 --directory dist`. Open
<http://127.0.0.1:8000/> with default sorting. Disable browser caching during this check.

1. At 320 × 800 and 1280 × 800 CSS pixels, check light and dark mode. Record the
   page and first item widths with the console expression below. Check that ordinary
   prose wraps at spaces. Tab to a title and inspect its focus outline.
2. In a second terminal at the repository root, run `python` and paste this fixture.
   Only the disposable build changes.

   ```python
   import json
   from pathlib import Path
   path = Path("dist/citations.json")
   rows = json.loads(path.read_bytes())
   rows[0].update(title="X" * 240, author="Y" * 180)
   path.write_text(json.dumps(rows), encoding="utf-8")
   ```

3. Reload and repeat the measurements. Select and copy the first item. Check that
   both runs of letters are complete. Check the next ordinary citation for natural
   wrapping. Rebuild to restore the original data. Keep generated files out of Git.

```js
[document.documentElement, document.querySelector('#list li')].map(
  el => [el.scrollWidth, el.clientWidth]
)
```

**Pass** when each pair is equal, the page has no horizontal scroll, text remains
selectable without truncation, and keyboard focus is visible in both themes.

## Observations

Windows, headless Chrome 159.0.8154.113, revision `a1b51bf`, 2027-01-02.
Both themes gave the same measurements in CSS pixels.

| Viewport width | Page width before → after | Item width before → after | Title height before → after |
| --- | --- | --- | --- |
| 320 | 320 → 320 | 294 → 294 | 78 → 261 |
| 1280 | 1280 → 1280 | 1110 → 1110 | 27 → 78 |

Scroll and client widths matched throughout. The title grew vertically.
The selection contained both complete strings. Keyboard focus retained a
3 px solid outline in both themes. Ordinary text used normal word breaking.
The existing wrapping rules handled the fixture.
