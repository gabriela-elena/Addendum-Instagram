"""Build the grid-preview files for the Content Globe Planner artifact.

Resizes every feed-post image to 720px wide into _build/.grid/img/ and writes
_build/.grid/grid.json (posts in posting order, with captions from
captions-copy-paste.md).
"""
import json, re, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
IG = HERE.parent
OUT = HERE / '.grid'
IMG = OUT / 'img'
IMG.mkdir(parents=True, exist_ok=True)

SETS = [  # (brand, folder, week start)
    ('hair', 'addendum-hair/posts/week-2026-12-14', '2026-12-14'),
    ('hair', 'addendum-hair/posts/week-2026-12-21', '2026-12-21'),
    ('salon', 'addendum-salon/posts/week-2026-12-21', '2026-12-21'),
]
DAYS = {'mon': 0, 'tue': 1, 'wed': 2, 'thu': 3, 'fri': 4, 'sat': 5, 'sun': 6}

# captions: "## Mon 12/14: Title" / "Images: `folder/stem…`" / ```caption```
text = (IG / 'addendum-hair/copy/captions-copy-paste.md').read_text()
caps = {}
for m in re.finditer(r'## \w+ (\d+)/(\d+): ([^\n]+)\nImages: `([^`]+)`\n```\n(.*?)```', text, re.S):
    mo, dd, title, img, cap = m.groups()
    folder, stem = img.split('/')
    stem = stem.replace('1…', '').replace('…', '').rstrip('-')
    stem = re.sub(r'-\d+$', '', stem) if stem[-1].isdigit() and '…' in img else stem
    caps[(folder, stem.rstrip('-'))] = {'date': f'{2027 if int(mo) < 6 else 2026}-{int(mo):02d}-{int(dd):02d}',
                                        'title': re.sub(r'\s*\(.*?\)', '', title).strip(), 'caption': cap.strip()}

posts = []
for brand, folder, week in SETS:
    groups = {}
    for f in sorted((IG / folder).glob('*.jpg')):
        stem = re.sub(r'-\d+$', '', f.stem)
        groups.setdefault(stem, []).append(f)
    for stem, files in groups.items():
        files.sort(key=lambda p: int(m.group(1)) if (m := re.search(r'-(\d+)$', p.stem)) else 0)
        c = caps.get((folder, stem))
        if not c:
            raise SystemExit(f'no caption for {folder}/{stem}')
        slides = []
        for f in files:
            name = f'{brand}-{week}-{f.stem}.jpg'
            dst = IMG / name
            if not dst.exists() or dst.stat().st_mtime < f.stat().st_mtime:
                subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82',
                                '--resampleWidth', '720', str(f), '--out', str(dst)],
                               check=True, capture_output=True)
            slides.append('img/' + name)
        posts.append({'id': f'{brand}-{week}-{stem}', 'brand': brand, 'date': c['date'],
                      'title': c['title'], 'caption': c['caption'], 'slides': slides})

posts.sort(key=lambda p: (p['brand'], p['date']))
(OUT / 'grid.json').write_text(json.dumps({'built': '2026-12-14', 'posts': posts}, ensure_ascii=False, indent=1))
for p in posts:
    print(p['brand'], p['date'], p['title'], len(p['slides']))
print(sum(f.stat().st_size for f in IMG.iterdir()) // 1024, 'KB')
