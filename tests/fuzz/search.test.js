import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { after, test } from 'node:test';
import { setImmediate } from 'node:timers/promises';
import { Script } from 'node:vm';
import * as fc from 'fast-check';

const filename = 'site/app.js';
let source = readFileSync(new URL('../../site/app.js', import.meta.url), 'utf8');
const coverage = {};
if (process.env.CATALOG_COVERAGE === '1') {
  // Share statement counters across the otherwise isolated VM contexts.
  const { createInstrumenter } = createRequire(import.meta.url)('istanbul-lib-instrument');
  source = createInstrumenter().instrumentSync(source, filename);
  after(() => {
    const counts = Object.values(coverage[filename].s);
    const covered = counts.filter((n) => n > 0).length;
    console.log(filename, covered, 'of', counts.length, 'statements covered');
    assert.ok(counts.length && covered / counts.length >= 0.8);
  });
}
const app = new Script(source, { filename });

// Simulate the small DOM surface used by the index, with no network or tracking.
function node() {
  return {
    value: '',
    style: {},
    children: [],
    append(...items) {
      this.children.push(...items);
    },
    replaceChildren(...items) {
      this.children = items;
    },
    add() {},
    prepend(item) {
      this.children.unshift(item);
    },
    setAttribute() {},
    focus(options) {
      this.focusOptions = options;
    },
    scrollIntoView() {
      this.scrolled = true;
    },
  };
}

async function load(rows, { ok = true, published = false } = {}) {
  const elements = new Map();
  function get(id) {
    if (!elements.has(id)) elements.set(id, node());
    return elements.get(id);
  }
  app.runInNewContext({
    // biome-ignore lint/style/useNamingConvention: Istanbul requires this global name.
    __coverage__: coverage,
    document: { getElementById: get, createElement: node, querySelector: get },
    fetch: async () => ({ ok, json: async () => structuredClone(rows) }),
    location: {
      origin: published ? 'https://cyberazy.github.io' : 'http://localhost',
      pathname: '/appsec-research-library/',
    },
    Image: class {
      set src(url) {
        this.url = url;
        this.onload();
      }
    },
    requestAnimationFrame: (fn) => fn(),
    Option: node,
    // biome-ignore lint/style/useNamingConvention: the browser global is named URL.
    URL,
    URLSearchParams,
  });
  await setImmediate();
  return get;
}

const word = fc.oneof(fc.string({ maxLength: 18 }), fc.constantFrom('API', 'کتاب', 'café', 'a & b'));
const row = fc.record({
  title: word.map((s) => s.trim() || 'Title'),
  author: word.map((s) => s.trim() || 'Author'),
  date: fc.constantFrom('2026-03-01', '2025-01-02'),
});
const rows = fc.oneof(
  fc.array(row, { maxLength: 55 }),
  fc.constantFrom(0, 1, 15, 16, 30, 31).chain((n) => fc.array(row, { minLength: n, maxLength: n })),
);

test('filtering and pagination preserve every matching citation exactly once', async () => {
  await fc.assert(
    fc.asyncProperty(
      rows,
      fc.oneof(word, fc.constant('')),
      fc.constantFrom('', '2025', '2026'),
      fc.constantFrom('asc', 'desc', 'author'),
      async (data, term, year, order) => {
        const entries = data.map((item, i) => ({
          ...item,
          id: String(i),
          url: 'https://example.org/' + i,
        }));
        const get = await load(entries);
        assert.equal(typeof get('form').oninput, 'function');
        get('query').value = '  ' + term + '  ';
        get('year').value = year;
        get('order').value = order;
        get('form').oninput();

        const needle = term.toLowerCase().trim();
        const tokens = needle.match(/\S+/g) ?? [];
        const expected = entries.filter(
          (r) =>
            (!year || r.date.slice(0, 4) === year) &&
            (r.id.toLowerCase() === needle ||
              tokens.every((t) => (r.title + ' ' + r.author).toLowerCase().includes(t))),
        );
        if (order === 'asc') expected.reverse();
        if (order === 'author') expected.sort((a, b) => a.author.localeCompare(b.author));
        for (let offset = 0; ; offset += 15) {
          const actual = get('list').children.map((li) => li.children[1].href);
          assert.deepEqual(
            actual,
            expected.slice(offset, offset + 15).map((r) => r.url),
          );
          assert.equal(get('prev').disabled, offset === 0);
          const last = offset + 15 >= expected.length;
          assert.equal(get('next').disabled, last);
          if (last) break;
          get('next').onclick();
        }
        get('form').oninput();
        assert.equal(get('prev').disabled, true);
      },
    ),
    { numRuns: 300, ...(process.env.FC_SEED ? { seed: Number(process.env.FC_SEED) } : {}) },
  );
});

const sample = {
  id: 'key',
  title: '<em>Title</em>',
  author: 'A',
  date: '2024-02-29',
  url: 'https://example.org/a',
};

test('reject the entire index before rendering any invalid citation', async () => {
  const invalid = [
    null,
    {},
    { ...sample },
    { ...sample, id: 'b', date: '2025-02-29' },
    { ...sample, id: 'b', author: '  ' },
    { ...sample, id: 'b', title: 1 },
  ];
  for (const url of [
    'file:///tmp/x',
    'https://user@example.org',
    'https://example.org:8080',
    'https://example.org/a b',
    'https:example.org',
    '//example.org',
    'https://example.org/\\x',
  ]) {
    invalid.push({ ...sample, id: 'b', url });
  }
  for (const data of [{}, ...invalid.map((row) => [sample, row])]) {
    const get = await load(data);
    assert.match(get('status').textContent, /Could not load/);
    assert.equal(get('list').children.length, 0);
    assert.equal(get('form').oninput, undefined);
  }
  assert.match((await load([], { ok: false }))('status').textContent, /Could not load/);
});

test('titles stay text and only the published page requests the fixed counter', async () => {
  const local = await load([sample]);
  assert.equal(local('views').children.length, 0);
  const get = await load([sample], { published: true });
  const link = get('list').children[0].children[1];
  assert.equal(link.textContent, sample.title + ' ↗');
  assert.equal(link.rel, 'noreferrer');
  let prevented = false;
  get('form').onsubmit({
    preventDefault() {
      prevented = true;
    },
  });
  assert.ok(prevented);
  get('query').value = 'private search';
  get('form').oninput();
  get('form').onreset();
  assert.equal(get('views').children.length, 1);
  const badge = get('views').children[0];
  assert.equal(badge.referrerPolicy, 'no-referrer');
  assert.equal(new URL(badge.url).hostname, 'hits.sh');
  assert.ok(!badge.url.includes('private'));
});

if (process.env.CHECK_BUILT_INDEX === '1') {
  test('every exported BibTeX key finds its original citation in the built index', async () => {
    const rows = JSON.parse(readFileSync(new URL('../../dist/citations.json', import.meta.url), 'utf8'));
    const bib = readFileSync(new URL('../../dist/citations.bib', import.meta.url), 'utf8');
    const keys = Array.from(bib.matchAll(/^@misc\{([^,]+),/gm), (match) => match[1]);
    const urls = new Map(rows.map((row) => [row.id, row.url]));
    assert.ok(rows.length > 0);
    assert.equal(keys.length, rows.length);
    assert.equal(new Set(keys).size, rows.length);

    const get = await load(rows);
    for (const key of keys) {
      assert.ok(urls.has(key), key);
      get('query').value = '  ' + key.toUpperCase() + '  ';
      get('form').oninput();
      const results = get('list').children;
      assert.equal(results.length, 1, key);
      assert.equal(results[0].children[1].href, urls.get(key), key);
    }
  });

  test('the published renderer accepts every generated citation', async () => {
    const rows = JSON.parse(readFileSync(new URL('../../dist/citations.json', import.meta.url), 'utf8'));
    assert.ok(rows.length > 0);
    const get = await load(rows);
    assert.equal(typeof get('form').oninput, 'function');
    assert.equal(get('list').children.length, Math.min(15, rows.length));
    assert.ok(get('intro').textContent.startsWith(rows.length + ' distinct sources'));
  });
}

test('both pagination controls return focus to the updated status', async () => {
  const html = readFileSync(new URL('../../site/index.html', import.meta.url), 'utf8');
  const statusTag = html.match(/<p\b[^>]*\bid="status"[^>]*>/)?.[0] ?? '';
  assert.match(statusTag, /\btabindex="-1"/);
  assert.match(statusTag, /\brole="status"/);
  const rows = Array.from({ length: 16 }, (_, i) => ({ ...sample, id: String(i) }));
  const get = await load(rows);
  const status = get('status');
  assert.equal(status.focusOptions, undefined);
  for (const [control, expected] of [
    ['next', '16–16'],
    ['prev', '1–15'],
  ]) {
    status.focusOptions = undefined;
    status.scrolled = false;
    get(control).onclick();
    assert.equal(status.textContent, `Showing ${expected} of 16 sources`);
    assert.equal(status.focusOptions?.preventScroll, true);
    assert.equal(status.scrolled, true);
  }
});

test('the accessible table includes yearly totals in chronological order', async () => {
  const get = await load([sample, { ...sample, id: 'b', date: '2021-01-02' }, { ...sample, id: 'c' }]);
  const counts = get('year-counts').children;
  assert.equal(counts.length, 2);
  assert.deepEqual(
    counts.map((row) => row.children[0].scope),
    ['row', 'row'],
  );
  assert.deepEqual(
    counts.map((row) => row.children[0].textContent),
    ['2021', '2024'],
  );
  assert.deepEqual(
    counts.map((row) => Number(row.children[1].textContent)),
    [1, 2],
  );
  get('query').value = 'absent';
  get('form').oninput();
  assert.equal(get('list').children.length, 0);
  assert.equal(get('year-counts').children.length, 2);
});

test('searching by exact citation key matches case-insensitively with surrounding spaces', async () => {
  const first = { ...sample, id: 'appsecc9c1d52915cad5f3', title: 'First paper', date: '2025-05-01' };
  const second = { ...sample, id: 'appsec1111111111111111', title: 'Second paper', date: '2024-05-01' };
  const get = await load([first, second]);

  get('query').value = '  APPSECC9C1D52915CAD5F3  ';
  get('form').oninput();
  assert.deepEqual(
    get('list').children.map((li) => li.children[1].href),
    [first.url],
  );

  get('year').value = '2024';
  get('form').oninput();
  assert.equal(get('list').children.length, 0);
  assert.match(get('status').textContent, /No matches/);

  get('query').value = '';
  get('year').value = '';
  get('form').onreset();
  assert.equal(get('list').children.length, 2);

  get('query').value = 'appsec';
  get('form').oninput();
  assert.equal(get('list').children.length, 0);

  get('query').value = 'second';
  get('form').oninput();
  assert.equal(get('list').children.length, 1);
  assert.equal(get('list').children[0].children[1].textContent, 'Second paper ↗');
});
