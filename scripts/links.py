"""Check internal Markdown links and optionally check trusted documentation hosts."""
import argparse
import http.client
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

if __package__:
    from .catalog import ROOT, valid_url
else:
    from catalog import ROOT, valid_url

LINK = re.compile(r'\[[^\]\n]*\]\(([^)\s]+)\)')
HOSTS = {'github.com', 'docs.github.com', 'support.github.com', 'creativecommons.org'}


def internal_ok(root, page, link):
    target = urlsplit(link)
    path = (page.parent / unquote(target.path)).resolve() if target.path else page
    if not path.is_relative_to(root) or not path.exists():
        return False
    if target.fragment and path.suffix == '.md':
        headings = re.findall(r'^#{1,6}\s+(.+)$', path.read_text(encoding='utf8'), re.M)
        anchors = {re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in headings}
        return unquote(target.fragment) in anchors
    return True


def inspect(root):
    errors, public = [], set()
    pages = list(root.glob('*.md'))
    for sub in ('library', 'notes', 'researchers', '.github'):
        pages.extend((root / sub).rglob('*.md'))
    for page in pages:
        for i, line in enumerate(page.read_text(encoding='utf8').splitlines(), 1):
            for link in LINK.findall(line):
                if link.startswith(('https://', 'http://')):
                    if not valid_url(link):
                        errors.append(f'{page.name}:{i} invalid URL')
                    elif urlsplit(link).hostname in HOSTS and link.startswith('https://'):
                        public.add(link.split('#')[0])
                elif not internal_ok(root, page, link):
                    errors.append(f'{page.name}:{i} missing local reference {link}')
    print(f'{len(pages)} Markdown files checked, {len(public)} trusted links')
    return errors, sorted(public)


def status(url):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or parsed.hostname not in HOSTS or not valid_url(url):
        raise ValueError('unapproved host')
    conn = http.client.HTTPSConnection(parsed.hostname, timeout=8)
    try:
        path = parsed.path or '/'
        if parsed.query:
            path += '?' + parsed.query
        conn.request('HEAD', path, headers={'User-Agent': 'AppSecLibrary-LinkCheck/1.0'})
        return conn.getresponse().status
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    errors, urls = inspect(ROOT)
    if args.online:
        for url in urls:
            try:
                code = status(url)
            except (OSError, http.client.HTTPException, UnicodeError):
                code = 'unreachable'
            if code in (404, 410):
                errors.append(f'{code} {url}')
            elif code not in (200, 204):
                print(f'Review: {code} {url}')
    if errors:
        raise SystemExit('\n'.join(errors))


if __name__ == '__main__':
    main()
