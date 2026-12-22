#!/usr/bin/env python3
"""Renders the clip-in Instagram stories for the week of 2026-12-14 (1080x1920 JPGs).

Run:  python3 stories.py          (all frames)
      python3 stories.py thu      (only frames whose name contains "thu")
Fonts: neue-haas-grotesk-display (Adobe kit ekq0fft), EB Garamond and DM Mono (Google),
the same fonts as the product pages. Rendered by headless Chrome, like the Amazon Store build.
Text stays between y=250 and y=1640 so Instagram's top bar and reply bar don't cover it.
"""
import html, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'Addendum-Square-Site')  # shared photos live in the Square site folder
PH = os.path.join(SITE, '4-Photos', '1-Addendum-Hair')
CLIP = os.path.join(SITE, '1-Square', '3-Products', '1-addendum', '1-reserve-clip-ins')
OUT = os.path.join(os.path.dirname(HERE), 'addendum-hair/stories/clip-ins-week-2026-12-14')
TMP = os.path.join(HERE, '.tmp')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
W, H = 1080, 1920
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)

def url(*p): return 'file://' + os.path.join(*p).replace(' ', '%20')
def ph(name): return url(PH, name)
esc = html.escape

HEAD = ('<link rel="stylesheet" href="https://use.typekit.net/ekq0fft.css">'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=DM+Mono:wght@400&display=swap">')
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:'neue-haas-grotesk-display','Helvetica Neue',Arial,sans-serif;font-weight:400;color:#111110;background:#F6F4EF;-webkit-font-smoothing:antialiased}
.cv{position:relative;width:1080px;height:1920px;overflow:hidden}
.a{position:absolute}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.lb{font-size:28px;letter-spacing:.2em;text-transform:uppercase;line-height:1.5;color:#6E6A63}
.h{text-transform:uppercase;letter-spacing:.005em;line-height:1.02;font-weight:400}
.p{font-size:42px;line-height:1.32;color:#2B2925}
.g{font-family:'EB Garamond',Georgia,serif;font-style:italic;font-weight:400;letter-spacing:0}
.mo{font-family:'DM Mono',ui-monospace,monospace;text-transform:uppercase;letter-spacing:.08em}
.ink{background:#111110;color:#F6F4EF}
.ink .lb{color:rgba(246,244,239,.6)}
.ink .p{color:#E9E6DF}
.dk{color:#F6F4EF}.dk .lb{color:rgba(246,244,239,.75)}.dk .p{color:#F0EEE9}
.cta{font-size:28px;letter-spacing:.2em;text-transform:uppercase;font-weight:500;white-space:nowrap}
.fade{position:absolute;left:0;right:0;bottom:0;height:1150px;background:linear-gradient(to top,rgba(17,17,16,.86) 0%,rgba(17,17,16,.6) 45%,rgba(17,17,16,0) 100%)}
"""

FRAMES = []
def frame(name, body): FRAMES.append((name, body))

# ------------------------------------------------------------ templates
def text_block(label, head, body='', hpx=128, extra=''):
    return (f'<div class="lb">{label}</div>'
            f'<div class="h" style="font-size:{hpx}px;margin-top:26px">{head}</div>'
            + (f'<div class="p" style="margin-top:40px">{body}</div>' if body else '') + extra)

def full(img, label, head, body='', pos='center', hpx=128, logo=False):
    """Full-bleed photo, text at the bottom over a dark fade."""
    return f'''<div class="cv dk"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div>
  <div class="fade"></div>
  <div class="a" style="left:80px;right:80px;bottom:300px">{text_block(label, head, body, hpx)}</div></div>'''

def product(img, label, head, body='', fit='contain', pos='center', top=250, imgh=900, hpx=112, bg='#F6F4EF'):
    """Cream frame: product photo on top, text below."""
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:0;right:0;top:{top}px;height:{imgh}px;background:url('{img}') {pos}/{fit} no-repeat"></div>
  <div class="a" style="left:80px;right:80px;top:{top + imgh + 60}px">{text_block(label, head, body, hpx)}</div></div>'''

def ink(label, head, body='', hpx=128, note=''):
    """Text-only ink frame with open space below for an Instagram sticker."""
    return f'''<div class="cv ink"><div class="a" style="left:80px;right:80px;top:330px">{text_block(label, head, body, hpx)}</div>
  {f'<div class="a lb" style="left:80px;right:80px;bottom:300px">{note}</div>' if note else ''}</div>'''

def shade(slug, name, line, label, imgh=900, fit='contain'):
    """On-hair shade photo, shade name, tasting line in Garamond italic."""
    return f'''<div class="cv" style="background:#F6F5F2"><div class="a" style="left:0;right:0;top:230px;height:{imgh}px;background:url('{ph('on-hair/' + slug + '.png')}') center/{fit} no-repeat"></div>
  <div class="a" style="left:80px;right:80px;top:{230 + imgh + 50}px"><div class="lb">{label}</div>
    <div class="h" style="font-size:104px;margin-top:22px;white-space:nowrap">{esc(name)}</div>
    <div class="g" style="font-size:50px;line-height:1.2;margin-top:24px;color:#2B2925">{esc(line)}</div></div></div>'''

CTA_TOP = 1500  # the Instagram link sticker goes in the clear space just under the CTA (about y 1560-1680)
def cta(body, text):
    """Adds a CTA line that points down at the spot for the link sticker."""
    body = body.replace('bottom:300px">', 'bottom:500px">', 1)  # lift full-bleed text above the CTA
    i = body.rindex('</div>')
    return body[:i] + f'<div class="a cta" style="left:80px;top:{CTA_TOP}px">{esc(text)}&nbsp;&nbsp;↓</div>' + body[i:]

# ------------------------------------------------------------ Mon 12/14: Meet the Reserve Clip-Ins
frame('1-mon-1-meet', full(ph('blonde-back.png'), 'New on the menu', 'Meet the Reserve Clip‑Ins', pos='center 20%', hpx=150))
frame('1-mon-2-hair', product(url(CLIP, 'square-clip-closeup-photos', 'bees-knees-clip-closeup.jpg'), 'Reserve Clip-Ins',
      '100% virgin human hair', 'Aligned cuticles. No silicone coating.', fit='cover', pos='center top', top=200, imgh=1000))
frame('1-mon-3-set', cta(product(ph('clip-in-sets/bees-knees.jpg'), 'The set', '8 pieces · 120 g · 18”', '', top=230, imgh=900, hpx=140), 'Shop the Reserve Clip-Ins'))
frame('1-mon-4-poll', ink('Quick question', 'Have you ever<br>worn clip‑ins?', '', hpx=124))

# ------------------------------------------------------------ Tue 12/15: The weft
frame('2-tue-1-weft', product(ph('clipins-flatlay.jpg'), 'The weft', 'Thin. Flexible. Flat.', 'A band that sits flat beneath your natural hair.',
      fit='cover', pos='center 30%', top=200, imgh=1000))
frame('2-tue-2-clips', product(url(CLIP, 'square-clip-closeup-photos', 'the-revolver-clip-closeup.jpg'), 'The clips', 'Hidden underneath',
      'The clips sit on the underside, so the attachment stays hidden.', fit='cover', pos='center top', top=200, imgh=1000))
frame('2-tue-3-blend', cta(full(ph('hair-curl.jpg'), 'The finish', 'Lies flat. Blends in.', 'Natural-looking length, body and movement.', hpx=140), 'Shop the Reserve Clip-Ins'))
frame('2-tue-4-question', ink('Your turn', 'Ask us anything<br>about clip‑ins', '', hpx=124))

# ------------------------------------------------------------ Wed 12/16: How to wear
frame('3-wed-1-how', full(ph('bronde-long.png'), 'How to wear', '3 ways to wear them', pos='center 25%', hpx=150))
def wear(slug, n, head, body):
    return f'''<div class="cv" style="background:#F6F5F2"><div class="a" style="left:0;right:0;top:230px;height:980px;background:url('{ph('on-hair/' + slug + '.png')}') center/contain no-repeat"></div>
  <div class="a" style="left:80px;right:80px;top:1250px;display:flex;align-items:flex-start;gap:48px">
    <div class="h" style="font-size:300px;line-height:.8">{n}</div>
    <div style="padding-top:6px"><div class="lb">{head}</div>
      <div class="p" style="margin-top:30px;font-size:46px">{body}</div></div></div></div>'''
frame('3-wed-2-three', wear('mai-tai', '3', 'Pieces', 'Everyday fullness'))
frame('3-wed-3-more', cta(wear('monte-carlo', '5+', 'Pieces', 'Extra volume'), 'Shop your set'))
frame('3-wed-4-eight', wear('dark-n-stormy', '8', 'Pieces', 'Full glam<br><span style="font-size:30px;color:#6E6A63">How much glam? ↓</span>'))

# ------------------------------------------------------------ Thu 12/17: Find your shade
SHADES = [  # slug, name, tasting line (Square descriptions)
 ('bees-knees', "Bee's Knees", 'Pale honey blonde, shaken with a soft, creamy finish.', 'png'),
 ('vesper-martini', 'Vesper Martini', 'Balanced blonde, shaken not stirred, with a cool finish and a soft root.', 'png'),
 ('pina-colada', 'Piña Colada', 'Toasted gold blonde, blended creamy and sun-soaked.', 'jpg'),
 ('prosecco', 'Prosecco', 'A dry, sparkling blonde, bubbly at the ends with depth at the root.', 'jpg'),
 ('mint-julep', 'Mint Julep', 'Crisp, cool blonde, crushed-ice fresh over a deep ash root.', 'jpg'),
 ('whiskey-sour', 'Whiskey Sour', 'Toffee at the root, shaken into a soft, frothy blonde.', 'jpg'),
 ('50-50', '50/50', 'Equal parts cool brown and ash blonde, shaken and served smooth.', 'jpg'),
 ('monte-carlo', 'Monte Carlo', 'A deep brunette root, slow-stirred into soft beige-blonde ends.', 'jpg'),
 ('rob-roy', 'Rob Roy', 'Cool brown, stirred so smooth it looks natural.', 'jpg'),
 ('the-godfather', 'The Godfather', 'Soft chestnut brown, a smooth, blended sip with an aged finish.', 'jpg'),
 ('mai-tai', 'Mai Tai', 'Rich amber brown, shaken with tropical gold.', 'png'),
 ('dark-n-stormy', "Dark N' Stormy", 'Deep chocolate brown with flashes of golden rum breaking through the storm.', 'jpg'),
 ('the-revolver', 'The Revolver', 'Dark coffee brown, served with a soft, cool finish.', 'jpg'),
 ('old-fashioned', 'Old Fashioned', 'Near-black brown, stirred slow with depth at the bottom of the glass.', 'jpg'),
 ('black-magic', 'Black Magic', 'The darkest pour on the menu, served neat.', 'jpg'),
]
LINE = {s: (n, l) for s, n, l, _ in SHADES}
grid = ''.join(f'''<div><div style="height:140px;background:url('{ph('shades/' + s + '.' + e)}') center/cover"></div>
  <div class="mo" style="font-size:19px;margin-top:12px;white-space:nowrap">{esc(n)}</div></div>''' for s, n, _, e in SHADES)
frame('4-thu-1-menu', f'''<div class="cv"><div class="a" style="left:80px;right:80px;top:250px">
  <div class="lb">The Menu</div><div class="h" style="font-size:112px;margin-top:22px">15 shades</div>
  <div class="g" style="font-size:48px;margin-top:18px;color:#2B2925">Each one named after a cocktail.</div></div>
  <div class="a" style="left:80px;right:80px;top:560px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px 30px">{grid}</div></div>''')
frame('4-thu-2-bees-knees', cta(shade('bees-knees', *LINE['bees-knees'], 'Find your shade'), "Shop Bee's Knees"))
frame('4-thu-3-dark-n-stormy', cta(shade('dark-n-stormy', *LINE['dark-n-stormy'], 'Find your shade'), "Shop Dark N' Stormy"))
frame('4-thu-4-quiz', ink('Find your shade', 'Which shade is<br>closest to yours?', '',
      hpx=116, note='Not sure? DM us a photo of your hair<br>in natural light and we’ll match you.'))

# ------------------------------------------------------------ Fri 12/18 + Sat 12/19: the shades
for i, s in enumerate(['vesper-martini', 'prosecco', 'pina-colada', 'mint-julep'], 1):
    frame(f'5-fri-{i}-{s}', cta(shade(s, *LINE[s], f'Blondes on the menu · {i:02d}'), 'Shop ' + LINE[s][0]))
for i, s in enumerate(['the-revolver', 'mai-tai', 'the-godfather', 'black-magic'], 1):
    frame(f'6-sat-{i}-{s}', cta(shade(s, *LINE[s], f'Brunettes on the menu · {i:02d}'), 'Shop ' + LINE[s][0]))

# ------------------------------------------------------------ Sun 12/20: last day + care + pickup
frame('7-sun-1-sale', cta(f'''<div class="cv ink"><div class="a" style="left:80px;right:80px;top:330px">
  <div class="lb">Last day · Ends tonight</div>
  <div class="h" style="font-size:250px;margin-top:50px">$100<br>off</div>
  <div class="h" style="font-size:88px;margin-top:46px">Reserve<br>Clip-Ins</div>
  <div class="p" style="margin-top:34px">On Amazon, through 12/20.</div></div></div>''', 'Shop the sale'))
frame('7-sun-2-match', cta(product(ph('clip-in-pieces/bees-knees.jpg'), 'Try the shade first', 'The color‑match piece',
      'The 8th piece is packed separately, so you can check the match before opening the main bag.', top=200, imgh=820, hpx=104), 'Shop the Reserve Clip-Ins'))
frame('7-sun-3-care', full(ph('blonde-denim.png'), 'Care', 'Lasts up to a year', 'With proper care.', pos='center 20%', hpx=150))
frame('7-sun-4-pickup', cta(f'''<div class="cv">
  <div class="a" style="left:80px;right:80px;top:520px">{text_block('San Diego', 'Pick up at<br>Addendum<br>Salon', '12853 El Camino Real, Ste 104<br>San Diego', 128)}</div></div>''', 'Order for pickup'))

# ------------------------------------------------------------ render
SCALE = 0.5  # user, 2026-12-14: headlines at half size, cleaner
def smaller(markup):
    """Halves the big headline sizes only; eyebrow labels and body text keep their size."""
    return re.sub(r'(class="h[^"]*" style="font-size:)(\d+)px', lambda m: f'{m.group(1)}{round(int(m.group(2)) * SCALE)}px', markup)

def render(name, body):
    body, css = smaller(body), smaller(CSS)
    src = os.path.join(TMP, name + '.html'); png = os.path.join(TMP, name + '.png')
    with open(src, 'w') as f:
        f.write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{HEAD}<style>{css}</style></head><body>{body}</body></html>')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    f'--window-size={W},{H}', '--force-device-scale-factor=1', '--virtual-time-budget=9000',
                    f'--screenshot={png}', 'file://' + src], check=True, capture_output=True)
    out = os.path.join(OUT, name + '.jpg')
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '92', png, '--out', out], check=True, capture_output=True)
    print(out)

only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in FRAMES:
    if only in n: render(n, b)
