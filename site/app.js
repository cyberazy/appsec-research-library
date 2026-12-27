'use strict';
const byId = id => document.getElementById(id);
const query = byId('query'), year = byId('year'), order = byId('order');
const size = 15;
let citations = [], page = 1;

function element(tag, text, cls = '') {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = cls;
  return node;
}

function render() {
  const terms = query.value.toLowerCase().trim().split(/\s+/);
  const hits = citations.filter(row =>
    row.date.startsWith(year.value) && terms.every(t => row.search.includes(t)));
  if (order.value === 'asc') hits.reverse();
  if (order.value === 'author') hits.sort((a,b) => a.author.localeCompare(b.author));
  const pages = Math.ceil(hits.length / size);
  const start = (page - 1) * size;
  byId('list').replaceChildren(...hits.slice(start, start + size).map(row => {
    const item = element('li', '');
    const link = element('a', row.title + ' ↗');
    link.href = row.url;
    link.rel = 'noreferrer';
    const source = new URL(row.url).hostname;
    item.append(element('time', row.date), link, element('div', row.author + '  ·  ' + source, 'meta'));
    const correction = element('a', 'Suggest a correction');
    const params = new URLSearchParams({
      template: 'citation.yml', record: row.id, title: '[Citation] ' + row.id
    });
    correction.href = 'https://github.com/cyberazy/appsec-research-library/issues/new?' + params;
    correction.setAttribute('aria-label', 'Suggest a correction for ' + row.title);
    const details = element('div', '', 'correction');
    details.append(element('code', row.id), correction);
    item.append(details);
    return item;
  }));
  byId('status').textContent = hits.length
    ? `Showing ${start + 1}–${Math.min(start + size, hits.length)} of ${hits.length} sources`
    : 'No matches. Try a shorter title or reset the filters.';
  byId('page').textContent = pages ? `${page} / ${pages}` : '';
  byId('prev').disabled = page <= 1;
  byId('next').disabled = page >= pages;
}

async function start() {
  const response = await fetch('citations.json');
  if (!response.ok) throw Error('Index unavailable');
  const rows = await response.json();
  const counts = new Map(), authors = new Set();
  for (const row of rows) {
    if (!['https:', 'http:'].includes(new URL(row.url).protocol)) throw Error('Invalid URL');
    row.search = (row.title + ' ' + row.author).toLowerCase();
    authors.add(row.author);
    const y = row.date.slice(0, 4);
    counts.set(y, (counts.get(y) || 0) + 1);
  }
  citations = rows;
  byId('intro').textContent = `${rows.length} distinct sources from ${authors.size} authors. Search by title or author and narrow by publication year.`;
  const peak = Math.max(...counts.values());
  for (const [y, count] of counts) {
    year.add(new Option(y, y));
    const col = element('div', count, 'col');
    col.title = `${y}: ${count} sources`;
    const bar = element('i', '');
    bar.style.height = Math.max(2, 94 * count / peak) + 'px';
    col.append(bar, '’' + y.slice(2));
    byId('years').prepend(col);
  }
  const annualCounts = [...counts].sort(([first], [second]) => first.localeCompare(second));
  byId('year-counts').replaceChildren(...annualCounts.map(([publicationYear, count]) => {
    const row = element('tr', '');
    const heading = element('th', publicationYear);
    heading.scope = 'row';
    row.append(heading, element('td', count));
    return row;
  }));
  const form = document.querySelector('form');
  form.onsubmit = e => e.preventDefault();
  form.oninput = () => { page = 1; render(); };
  form.onreset = () => { page = 1; requestAnimationFrame(render); };
  for (const [id, delta] of [['next', 1], ['prev', -1]]) {
    byId(id).onclick = () => {
      page += delta;
      render();
      const status = byId('status');
      status.focus({ preventScroll: true });
      status.scrollIntoView();
    };
  }
  render();
}
// One request per published page load, independent of search and pagination.
function showViews() {
  const link = byId('views');
  if (!link || location.origin !== 'https://cyberazy.github.io' ||
      !/^\/appsec-research-library\/(index\.html)?$/.test(location.pathname)) return;
  const badge = new Image();
  badge.alt = 'Page views today and in total';
  badge.referrerPolicy = 'no-referrer';
  badge.onload = () => link.prepend(badge);
  badge.src = 'https://hits.sh/cyberazy.github.io/appsec-research-library.svg?view=today-total&label=Views%20today%20%2F%20total&color=096454';
}

start().catch(() => {
  byId('status').textContent = 'Could not load the index. Reload this page or download the bibliography.';
});
showViews();
