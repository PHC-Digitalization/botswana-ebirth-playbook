#!/usr/bin/env python3
"""Build a single-page preview site from the GitBook content in docs/.

The preview mirrors the GitBook navigation (docs/SUMMARY.md), renders the
GitBook callouts ({% hint %}), figures and task lists, and adds search.

Usage:
    python3 tools/build_preview.py            # writes site/index.html and site/assets/
    python3 tools/build_preview.py OUT_DIR    # writes to another folder
    python3 tools/build_preview.py --fragment # page body only (no <!doctype>), for hosts that add their own

Only the Python standard library is needed. The generated page loads one
script (marked, the Markdown renderer) from cdnjs, so it needs internet access.
"""
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
ASSETS = os.path.join(DOCS, '.gitbook', 'assets')
TEMPLATE = os.path.join(ROOT, 'tools', 'preview_template.html')
ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
FRAGMENT = '--fragment' in sys.argv
OUT = os.path.abspath(ARGS[0]) if ARGS else os.path.join(ROOT, 'site')
HEAD = ('<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n')

ITEM = re.compile(r'^(\s*)\* \[(.+?)\]\((.+?)\)\s*$')
GROUP = re.compile(r'^## (.+)$')


def page_id(path):
    p = path[:-3] if path.endswith('.md') else path
    if p == 'README':
        return 'home'
    if p.endswith('/README'):
        p = p[: -len('/README')]
    return re.sub(r'[^a-z0-9]+', '-', p.lower()).strip('-')


def main():
    pages, group = [], None
    with open(os.path.join(DOCS, 'SUMMARY.md'), encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n')
            g = GROUP.match(line)
            if g:
                group = g.group(1).strip()
                continue
            m = ITEM.match(line)
            if not m:
                continue
            indent, title, path = m.groups()
            with open(os.path.join(DOCS, path), encoding='utf-8') as pf:
                md = pf.read()
            # images live next to the page in the preview
            md = re.sub(r'(?:\.\./)*\.gitbook/assets/', 'assets/', md)
            pages.append({
                'id': page_id(path),
                'path': path,
                'title': title,
                'group': group,
                'level': 1 if len(indent) >= 2 else 0,
                'md': md,
            })

    os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
    for name in os.listdir(ASSETS):
        if name.lower().endswith(('.png', '.jpg', '.jpeg', '.svg', '.gif')):
            shutil.copy(os.path.join(ASSETS, name), os.path.join(OUT, 'assets', name))

    data = json.dumps(pages, ensure_ascii=False).replace('</', '<\\/')
    with open(TEMPLATE, encoding='utf-8') as f:
        html = f.read()
    html = html.replace('/*__PAGES__*/[]', data)
    if not FRAGMENT:
        html = HEAD + html
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('Built %d pages into %s' % (len(pages), OUT))


if __name__ == '__main__':
    main()
