import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { setImmediate } from 'node:timers/promises';
import { Script } from 'node:vm';
import * as fc from 'fast-check';

const app = new Script(readFileSync(new URL('../../site/app.js', import.meta.url), 'utf8'));

// Simulate the small DOM surface used by the index, with no network or tracking.
function node() {
  return {
    value: '', style: {}, children: [],
    append(...items) { this.children.push(...items); },
    replaceChildren(...items) { this.children = items; },
    add() {}, prepend() {}, setAttribute() {}, focus() {}, scrollIntoView() {}
  };
}

async function load(rows) {
  const elements = new Map();
  function get(id) {
    if (!elements.has(id)) elements.set(id, node());
    return elements.get(id);
  }
  app.runInNewContext({
    document: { getElementById: get, createElement: node, querySelector: get },
    fetch: async () => ({ ok: true, json: async () => structuredClone(rows) }),
    location: { origin: 'http://localhost' }, Option: node, URL, URLSearchParams
  });
  await setImmediate();
  assert.equal(typeof get('form').oninput, 'function');
  return get;
}

const word = fc.oneof(fc.string({ maxLength: 18 }), fc.constantFrom('API', 'کتاب', 'café', 'a & b'));
const row = fc.record({
  title: word, author: word, date: fc.constantFrom('2026-03-01', '2025-01-02')
});
const rows = fc.oneof(fc.array(row, { maxLength: 55 }),
  fc.constantFrom(0, 1, 15, 16, 30, 31).chain(n => fc.array(row, { minLength: n, maxLength: n })));

test('filtering and pagination preserve every matching citation exactly once', async () => {
  await fc.assert(fc.asyncProperty(rows, fc.oneof(word, fc.constant('')),
    fc.constantFrom('', '2025', '2026'), fc.constantFrom('asc', 'desc', 'author'),
    async (data, term, year, order) => {
      const entries = data.map((item, i) => ({
        ...item, id: String(i), url: 'https://example.org/' + i
      }));
      const get = await load(entries);
      get('query').value = '  ' + term + '  ';
      get('year').value = year;
      get('order').value = order;
      get('form').oninput();

      const tokens = term.toLowerCase().match(/\S+/g) ?? [];
      const expected = entries.filter(r => (!year || r.date.slice(0, 4) === year)
        && tokens.every(t => (r.title + ' ' + r.author).toLowerCase().includes(t)));
      if (order === 'asc') expected.reverse();
      if (order === 'author') expected.sort((a, b) => a.author.localeCompare(b.author));
      for (let offset = 0; ; offset += 15) {
        const actual = get('list').children.map(li => li.children[1].href);
        assert.deepEqual(actual, expected.slice(offset, offset + 15).map(r => r.url));
        assert.equal(get('prev').disabled, offset === 0);
        const last = offset + 15 >= expected.length;
        assert.equal(get('next').disabled, last);
        if (last) break;
        get('next').onclick();
      }
      get('form').oninput();
      assert.equal(get('prev').disabled, true);
    }), { numRuns: 300, ...(process.env.FC_SEED ? { seed: Number(process.env.FC_SEED) } : {}) });
});
