#!/usr/bin/env python3
"""Addendum Salon, week of 2026-12-21: stories (booking + products, every frame has a CTA) and feed posts.

Salon look: dark moody browns, EB Garamond headlines with italic accents, DM Mono labels.
Copy from the salon home page (services) and the Square shop pages (Oribe, Milbon).
Photos: the Lauren Monet shoot (4-Photos/2-Lauren-Monet-Shoot and 4-Photos/3-Salon).
Run:  python3 salon_week2.py [filter]
"""
import os, sys
from common import IG, HERE, esc, url, sp, render, LM_PH

OUT_S = os.path.join(IG, 'addendum-salon/stories/week-2026-12-21')
OUT_P = os.path.join(IG, 'addendum-salon/posts/week-2026-12-21')
def lm(n): return url(LM_PH, n + '.jpg')
K, K2, F, TAN, BRN, RUST = '#1C1712', '#14110E', '#EAEBDB', '#B8A18C', '#6B5545', '#5A2C1A'

def css(w, h): return f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{w}px;height:{h}px;overflow:hidden}}
body{{font-family:'EB Garamond',Georgia,serif;font-weight:400;color:{F};background:{K};-webkit-font-smoothing:antialiased}}
.cv{{position:relative;width:{w}px;height:{h}px;overflow:hidden}}
.a{{position:absolute}}
.ph{{position:absolute;inset:0;background-size:cover;background-position:center}}
.mo{{font-family:'DM Mono',ui-monospace,monospace;letter-spacing:.02em;line-height:1.5;color:{TAN}}}
.h{{font-weight:400;letter-spacing:-.015em;line-height:1}}
.h i{{font-style:italic}}
.p{{line-height:1.3;color:{F}}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:62%;background:linear-gradient(to top,rgba(28,23,18,.92) 0%,rgba(28,23,18,.6) 45%,rgba(28,23,18,0) 100%)}}
.cta{{font-family:'DM Mono',ui-monospace,monospace;font-size:30px;letter-spacing:.02em;color:{F};white-space:nowrap}}
"""
STORIES, POSTS = [], []
def story(n, b): STORIES.append((n, b))
def post(n, b): POSTS.append((n, b))

BOOK, GIFTS = 'Book your appointment', 'Shop gift sets'
CTA_TOP = 1500  # link sticker goes just under the CTA line
def cta(text): return f'<div class="a cta" style="left:80px;top:{CTA_TOP}px">{esc(text)}&nbsp;&nbsp;↓</div>'
def tb(label, head, body, hpx=104):
    return (f'<div class="mo" style="font-size:26px">{label}</div><div class="h" style="font-size:{hpx}px;margin-top:22px">{head}</div>'
            + (f'<div class="p" style="font-size:44px;margin-top:28px">{body}</div>' if body else ''))

def s_full(img, label, head, body, link, pos='center'):
    return f'''<div class="cv"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div><div class="fade"></div>
  <div class="a" style="left:80px;right:80px;bottom:500px">{tb(label, head, body)}</div>{cta(link)}</div>'''

def s_band(img, label, head, body, link, bg=K, pos='center'):
    """Landscape photo as a band from y=230, text below."""
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:0;right:0;top:230px;height:720px;background:url('{img}') {pos}/cover"></div>
  <div class="a" style="left:80px;right:80px;top:1010px">{tb(label, head, body, 96)}</div>{cta(link)}</div>'''

def s_type(label, head, body, link, bg):
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:80px;right:80px;top:330px">{tb(label, head, body, 112)}</div>{cta(link)}</div>'''

# ---------------------------------------------------------------- stories
# Mon 12/21: last-minute gifts
story('1-mon-1-gifts', s_full(lm('milbon-trio'), 'Last-minute gifts', 'Wrapped <i>and ready</i>', 'Oribe gift sets and Milbon holiday duos.', GIFTS))
story('1-mon-2-smooth', s_band(sp('lm-milbon-smooth.jpg'), 'Milbon Smooth', 'For <i>frizz-free</i> hair', 'A gift they’ll use every day.', GIFTS))
story('1-mon-3-pickup', s_full(sp('lm-salon-arches.jpg'), 'San Diego', 'Pick up <i>at the salon</i>', 'Order online, collect at Addendum.', GIFTS))

# Tue 12/22: New Year's Eve blowouts
NYE = 'Book your blowout'
story('2-tue-1-nye', s_full(lm('salon-dryer'), 'New Year’s Eve', 'Ready <i>for midnight</i>', 'Book your blowout before the 31st.', NYE))
story('2-tue-2-signature', s_full(lm('salon-roundbrush'), 'Blowouts &amp; Styling', 'The <i>Signature</i> Blowout', 'One of life’s little luxuries.', NYE))
story('2-tue-3-feeling', s_full(sp('lm-happy-client.jpg'), 'Addendum Salon', 'This <i>feeling</i>', 'Bring it into the new year.', NYE))

# Wed 12/23: the products we use
story('3-wed-1-milbon', s_full(sp('lm-milbon-row.jpg'), 'Milbon at Addendum', 'One of <i>the select few</i>',
      'Addendum is one of the select salons in San Diego that carries Milbon.', 'Shop Milbon'))
story('3-wed-2-pair', s_band(sp('lm-milbon-pair.jpg'), 'Smooth &amp; Repair', 'Ask <i>your stylist</i>',
      'We’ll tell you which one your hair needs at your next visit.', BOOK))
story('3-wed-3-oribe', s_type('Oribe at Addendum', 'The full line, <i>firsthand</i>',
      'We use Oribe at our backbar, so every product we sell is one we know.', 'Shop Oribe', RUST))

# Sat 12/26: new year, new color
CON = 'Book a consultation'
story('4-sat-1-consult', s_full(lm('salon-consult'), 'New year, new color', 'It begins <i>with you</i>',
      'Every transformation starts with an in-depth consultation.', CON, pos='center 30%'))
story('4-sat-2-color', s_full(lm('salon-foils'), 'Color &amp; Blonding', 'Understood <i>first</i>',
      'Beautiful color begins with understanding your hair.', CON))
story('4-sat-3-stylist', s_full(lm('salon-stylist'), 'Addendum Salon', 'Your <i>January</i> refresh', 'Get on the books early.', CON, pos='center 30%'))

# Sun 12/27: extensions + memberships
story('5-sun-1-extensions', s_full(lm('salon-wefts'), 'Extensions', 'Tailored <i>to you</i>',
      'Your hair, your lifestyle and your long-term goals.', BOOK))
story('5-sun-2-blend', s_full(lm('salon-extensions'), 'Extensions', 'Made <i>to blend</i>',
      'Matched, placed and cut into your hair in the chair.', BOOK, pos='center 30%'))
story('5-sun-3-memberships', s_type('Memberships', 'Luxury, <i>every month</i>',
      'Luxury shouldn’t be reserved for special occasions. Ask us about memberships.', BOOK, BRN))

# ---------------------------------------------------------------- posts (1080x1350)
def p_photo(img, pos='center'):
    return f'''<div class="cv"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div></div>'''

def p_step(img, num, head, body, pos='center'):
    return f'''<div class="cv" style="background:{K}"><div class="a" style="left:0;right:0;top:0;height:720px;background:url('{img}') {pos}/cover"></div>
  <div class="a" style="left:72px;right:72px;top:790px"><div class="mo" style="font-size:22px">The consultation</div>
  <div class="h" style="font-size:72px;margin-top:16px">{head}</div>
  <div class="p" style="font-size:36px;margin-top:22px">{body}</div></div></div>'''

post('1-mon-salon', p_photo(sp('lm-salon-arches.jpg')))
# Tue 12/15 (moved from 12/22): Blowout Membership (cover in the style of the Signature Blowout story, then the two tiers)
post('1b-tue-blowout-membership-1', f'''<div class="cv"><div class="ph" style="background-image:url('{lm('salon-roundbrush')}');background-position:center 40%"></div><div class="fade"></div>
  <div class="a" style="left:72px;right:72px;bottom:96px"><div class="mo" style="font-size:24px">Memberships</div>
  <div class="h" style="font-size:96px;margin-top:20px">The <i>Blowout</i> Membership</div>
  <div class="p" style="font-size:42px;margin-top:24px">Four blowouts a month.</div></div></div>''')
post('1b-tue-blowout-membership-2', f'''<div class="cv" style="background:{K}"><div class="a" style="left:72px;right:72px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center"><div>
  <div class="mo" style="font-size:24px">The Blowout Membership</div>
  <div class="h" style="font-size:84px;margin-top:20px">Luxury, <i>every week</i></div>
  <div style="margin-top:72px"><div class="h" style="font-size:60px">Blowout</div><div class="p" style="font-size:38px;margin-top:10px;color:{TAN}">Four blowouts a month.</div></div>
  <div style="margin-top:52px"><div class="h" style="font-size:60px">Blowout <i>Plus</i></div><div class="p" style="font-size:38px;margin-top:10px;color:{TAN}">For extensions or long hair.</div></div>
  <div class="p" style="font-size:38px;margin-top:72px">Luxury shouldn’t be reserved for special occasions.</div></div></div></div>''')
post('2-wed-gift-edit-1', p_photo(lm('milbon-trio')))
post('2-wed-gift-edit-2', p_photo(sp('lm-milbon-smooth.jpg'), pos='45% center'))
post('2-wed-gift-edit-3', p_photo(sp('lm-milbon-pair.jpg')))
post('3-sat-consultation-1', p_photo(lm('salon-consult'), pos='center 30%'))
post('3-sat-consultation-2', p_step(lm('salon-extensions'), '01 / 03', 'Your <i>goals</i>', 'What you want your hair to do, and how you want it to feel.', pos='center 25%'))
post('3-sat-consultation-3', p_step(lm('salon-stylist'), '02 / 03', 'Your <i>lifestyle</i>', 'How much time you spend on it, and how often you can come in.', pos='center 25%'))
post('3-sat-consultation-4', p_step(lm('salon-foils'), '03 / 03', 'What <i>serves you</i>', 'Only then do we recommend a service.', pos='center 30%'))
post('4-sun-blowout', p_photo(lm('salon-dryer'), pos='center 40%'))

only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in STORIES:
    if only in n: render(OUT_S, n, b, css(1080, 1920), 1080, 1920)
for n, b in POSTS:
    if only in n: render(OUT_P, n, b, css(1080, 1350), 1080, 1350)
