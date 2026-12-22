#!/usr/bin/env python3
"""Writes story-text.md: the exact text on every story frame, read from the rendered HTML in _build/.tmp."""
import os, re
from html.parser import HTMLParser
from common import IG, TMP

SETS = [('Addendum Hair: clip-in stories, week of 12/14', 'addendum-hair/stories/clip-ins-week-2026-12-14'),
        ('Addendum Hair: stories, week of 12/21', 'addendum-hair/stories/week-2026-12-21'),
        ('Addendum Hair: memberships stories', 'addendum-hair/stories/memberships'),
        ('Addendum Salon: stories, week of 12/14', 'addendum-salon/stories/week-2026-12-14'),
        ('Addendum Salon: stories, week of 12/21', 'addendum-salon/stories/week-2026-12-21')]
ROLE = [('cta', 'CTA'), ('pr', 'Price'), ('lb', 'Label'), ('mo', 'Label'), ('h', 'Headline'), ('g', 'Body'), ('p', 'Body'), ('li', 'Body'), ('n', 'Counter')]

class P(HTMLParser):
    """Collects the text of each element that has a role class, one entry per element."""
    def __init__(self):
        super().__init__(); self.stack = []; self.out = []
    def handle_starttag(self, tag, attrs):
        if tag == 'br':
            if self.out: self.out[-1][1] += ' '
            return
        if tag in ('img', 'link', 'meta'): return
        cls = (dict(attrs).get('class') or '').split()
        role = next((r for c, r in ROLE if c in cls), None)
        if role:
            self.out.append([role, ''])
            self.stack.append(len(self.out) - 1)
        else:
            self.stack.append(None)
    def handle_endtag(self, tag):
        if tag not in ('br', 'img', 'link', 'meta') and self.stack: self.stack.pop()
    def handle_data(self, d):
        idx = next((i for i in reversed(self.stack) if i is not None), None)
        if idx is not None: self.out[idx][1] += d

lines = ['# Story Text', '', 'The exact text on every story frame, in order, for rebuilding the stories in Canva.', '',
         '- Line breaks are shown as spaces.',
         '- In the salon stories, *italic* marks the words set in EB Garamond Italic.',
         '- "↓" is the arrow at the end of each CTA. Put the link sticker just under it.', '']
for title, folder in SETS:
    d = os.path.join(IG, folder)
    if not os.path.isdir(d): continue
    lines += ['---', '', f'## {title}', f'Images: `{folder}/`', '']
    for f in sorted(x for x in os.listdir(d) if x.endswith('.jpg')):
        src = os.path.join(TMP, f[:-4] + '.html')
        if not os.path.exists(src): continue
        h = open(src).read()
        body = h[h.index('<body>'):]
        if 'salon' in folder: body = re.sub(r'<i>(.*?)</i>', r'*\1*', body)
        p = P(); p.feed(body)
        lines.append(f'**{f[:-4]}**')
        for role, text in p.out:
            t = re.sub(r'\s+', ' ', text).replace(' ', ' ').strip()
            if role == 'Counter' or not t: continue
            lines.append(f'- {role}: {t}')
        lines.append('')
open(os.path.join(IG, 'plans/story-text.md'), 'w').write('\n'.join(lines))
print('ok')
