#!/usr/bin/env python3
"""Addendum Salon stories, week of 2026-12-14: December booking + a quick holiday gift guide. 1080x1920.

Salon look (from the salon home page): dark moody browns, EB Garamond headlines, DM Mono labels.
Copy comes from the salon home page (services) and the Square shop navigation (Oribe, Milbon).
Run:  python3 salon_stories.py [filter]
"""
import os, sys
from common import IG, esc, ph, sp, render

OUT = os.path.join(IG, 'addendum-salon/stories/week-2026-12-14')
W, H = 1080, 1920
K, K2, F, TAN, BRN, RUST = '#1C1712', '#14110E', '#EAEBDB', '#B8A18C', '#6B5545', '#5A2C1A'
CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{font-family:'EB Garamond',Georgia,serif;font-weight:400;color:{F};background:{K};-webkit-font-smoothing:antialiased}}
.cv{{position:relative;width:1080px;height:1920px;overflow:hidden}}
.a{{position:absolute}}
.ph{{position:absolute;inset:0;background-size:cover;background-position:center}}
.mo{{font-family:'DM Mono',ui-monospace,monospace;font-size:26px;letter-spacing:.02em;line-height:1.5;color:{TAN}}}
.h{{font-weight:400;letter-spacing:-.015em;line-height:1}}
.h i{{font-style:italic}}
.p{{font-size:44px;line-height:1.3;color:{F}}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:1200px;background:linear-gradient(to top,rgba(28,23,18,.92) 0%,rgba(28,23,18,.6) 45%,rgba(28,23,18,0) 100%)}}
.cta{{font-family:'DM Mono',ui-monospace,monospace;font-size:30px;letter-spacing:.02em;color:{F};white-space:nowrap}}
"""
FRAMES = []
def frame(name, body): FRAMES.append((name, body))
CTA_TOP = 1500  # the link sticker goes just under this line (about y 1560-1680)
def cta(text): return f'<div class="a cta" style="left:80px;top:{CTA_TOP}px">{esc(text)}&nbsp;&nbsp;↓</div>'

def full(img, label, head, body='', pos='center', link=''):
    """Full-bleed photo with text low on the frame."""
    bottom = 500 if link else 320
    return f'''<div class="cv"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div><div class="fade"></div>
  <div class="a" style="left:80px;right:80px;bottom:{bottom}px"><div class="mo">{label}</div>
  <div class="h" style="font-size:112px;margin-top:22px">{head}</div>
  {f'<div class="p" style="margin-top:28px">{body}</div>' if body else ''}</div>{cta(link) if link else ''}</div>'''

def band(img, label, head, body, bg=K, link='', pos='center'):
    """Landscape photo as a band (the salon interiors are landscape), text below. Top 200px kept clear."""
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:0;right:0;top:230px;height:720px;background:url('{img}') {pos}/cover"></div>
  <div class="a" style="left:80px;right:80px;top:1010px"><div class="mo">{label}</div>
  <div class="h" style="font-size:104px;margin-top:22px">{head}</div>
  <div class="p" style="margin-top:28px">{body}</div></div>{cta(link) if link else ''}</div>'''

# ---------------------------------------------------------------- December booking
BOOK = 'Book your appointment'
frame('1-book-1-december', full(sp('lm-salon-arches.jpg'), 'Addendum Salon · San Diego', 'December<br><i>at Addendum</i>', 'Holiday hair, done properly.'))
frame('1-book-2-color', full(sp('lm-blonde-foils.jpg'), 'Color &amp; Blonding', 'Holiday <i>blonde</i>',
      'Beautiful color begins with understanding your hair.', pos='center 30%', link=BOOK))
frame('1-book-3-extensions', full(sp('lm-extension-match.jpg'), 'Extensions', 'Length for <i>the holidays</i>',
      'Tailored to your hair, your lifestyle and your long-term goals.', pos='center 20%', link=BOOK))
frame('1-book-4-blowout', full(sp('lm-blowout.jpg'), 'Blowouts &amp; Styling', 'The <i>Signature</i> Blowout',
      'One of life’s little luxuries. Book one before every party.', pos='center 30%', link=BOOK))
SERV = ['Consultation', 'Extensions', 'Color &amp; Blonding', 'Treatments', 'Cuts', 'Blowouts &amp; Styling', 'Memberships']
frame('1-book-5-menu', f'''<div class="cv" style="background:{K2}"><div class="a" style="left:80px;right:80px;top:300px">
  <div class="mo">Now booking December</div>
  <div class="h" style="font-size:112px;margin-top:22px">We begin<br><i>with you.</i></div>
  <div style="margin-top:70px">{''.join(f'<div class="h" style="font-size:58px;line-height:1.45">{s}</div>' for s in SERV)}</div></div>
  {cta(BOOK)}</div>''')

# ---------------------------------------------------------------- Gift guide
def gift(bg, num, who, brand_lines, note=''):
    """Typographic gift card on a dark, moody ground."""
    picks = ''.join(f'<div style="margin-top:46px"><div class="mo" style="color:{F};opacity:.7">{b}</div>'
                    f'<div class="h" style="font-size:96px;margin-top:10px"><i>{c}</i></div></div>' for b, c in brand_lines)
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:80px;right:80px;top:330px">
  <div class="mo" style="color:{F};opacity:.75">The Gift Guide · {num}</div>
  <div class="h" style="font-size:88px;margin-top:26px">{who}</div>
  <div style="margin-top:40px">{picks}</div>
  {f'<div class="p" style="margin-top:70px;font-size:42px">{note}</div>' if note else ''}</div>
  {cta('Shop the gift guide')}</div>'''

frame('2-gift-1-cover', full(sp('lm-milbon-row.jpg'), 'Addendum Salon · Holiday', 'The<br><i>Gift Guide</i>',
      'Oribe and Milbon, from our shelf to theirs.'))
frame('2-gift-2-everything', gift(RUST, '01', 'For the one who<br>has everything', [('Oribe', 'Gold Lust')]))
frame('2-gift-3-blonde', gift(BRN, '02', 'For the blonde', [('Oribe', 'Bright Blonde'), ('Milbon', 'Blonde Plus')]))
frame('2-gift-4-smooth', band(sp('lm-milbon-smooth.jpg'), 'The Gift Guide · 03', 'For smooth,<br><i>frizz‑free hair</i>', 'Milbon Smooth and Milbon Anti-Frizz.', bg=K, link='Shop the gift guide'))
frame('2-gift-5-gold', gift(K2, '04', 'The luxe pick', [('Milbon', 'Milbon Gold')],
      'Addendum is one of the select salons in San Diego that carries Milbon Gold.'))
frame('2-gift-6-wrapped', band(sp('lm-milbon-pair.jpg'), 'The Gift Guide · 05', 'Ready <i>to wrap</i>',
      'Oribe gift sets and Milbon holiday duos. Need help choosing? Call the salon and we’ll put something together.',
      bg=RUST, link='Shop gift sets'))

# ---------------------------------------------------------------- Clip-ins at the salon (Mon 12/14)
frame('3-clipins-1-intro', full(sp('lm-hair-shades.jpg'), 'Now at the salon', 'Reserve <i>Clip-Ins</i>',
      'By Addendum Hair. 15 shades of 100% virgin human hair.'))
frame('3-clipins-2-custom', full(sp('lm-cut-blend.jpg'), 'Customized in the chair', 'Made <i>to match</i>',
      'Our stylists can match your hair color to your clip-ins, or help you find the shade that suits you best. Then we cut them in for a seamless blend.',
      pos='center 20%', link=BOOK))
frame('3-clipins-3-pickup', full(sp('lm-happy-client.jpg'), 'San Diego', 'Pick up <i>at the salon</i>',
      'Shop the Reserve Clip-Ins online and pick them up at Addendum.', link='Shop clip-ins'))

only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in FRAMES:
    if only in n: render(OUT, n, b, CSS, W, H)
