#!/usr/bin/env python3
"""Addendum Hair memberships stories (1080x1920). Every frame has a CTA.

Tiers and numbers come from the Addendum Memberships page (screenshots from the user, 2026-12-14):
shoppers: Happy Hour $29, Reserve $109, Top Shelf $229; stylists: Bar Tab $250, Standing Order $500, House Account $1,000.
Hair look: cream/ink, Neue Haas Grotesk Display uppercase, no yellow, no lines, no logo.
Run:  python3 hair_memberships.py [filter]
"""
import os, sys
from common import IG, HERE, esc, url, ph, render, LM_PH

OUT = os.path.join(IG, 'addendum-hair/stories/memberships')
def lm(n): return url(LM_PH, n + '.jpg')
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:'neue-haas-grotesk-display','Helvetica Neue',Arial,sans-serif;font-weight:400;color:#111110;background:#F6F4EF;-webkit-font-smoothing:antialiased}
.cv{position:relative;width:1080px;height:1920px;overflow:hidden}
.a{position:absolute}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.lb{font-size:28px;letter-spacing:.2em;text-transform:uppercase;line-height:1.5;color:#6E6A63}
.h{text-transform:uppercase;letter-spacing:.005em;line-height:1.02;font-weight:400}
.p{font-size:42px;line-height:1.36;color:#2B2925}
.li{font-size:40px;line-height:1.3;margin-top:22px}
.dk{color:#F6F4EF}.dk .lb{color:rgba(246,244,239,.8)}.dk .p{color:#F0EEE9}
.ink{background:#111110;color:#F6F4EF}.ink .lb{color:rgba(246,244,239,.6)}.ink .p{color:#E9E6DF}.ink .mu{color:rgba(246,244,239,.7)}
.mu{color:#6E6A63}
.fade{position:absolute;left:0;right:0;bottom:0;height:62%;background:linear-gradient(to top,rgba(17,17,16,.85) 0%,rgba(17,17,16,.5) 45%,rgba(17,17,16,0) 100%)}
.cta{font-size:28px;letter-spacing:.2em;text-transform:uppercase;font-weight:500;white-space:nowrap}
"""
FRAMES = []
def frame(n, b): FRAMES.append((n, b))
CTA_TOP = 1520  # link sticker goes just under the CTA line
def cta(text): return f'<div class="a cta" style="left:80px;top:{CTA_TOP}px">{esc(text)}&nbsp;&nbsp;↓</div>'

def full(img, label, head, body, link, pos='center'):
    return f'''<div class="cv dk"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div><div class="fade"></div>
  <div class="a" style="left:80px;right:80px;bottom:480px"><div class="lb">{label}</div>
  <div class="h" style="font-size:72px;margin-top:22px">{head}</div><div class="p" style="margin-top:28px">{body}</div></div>{cta(link)}</div>'''

def tier(img, label, name, price, credit, perks, link, dark=False, fit='cover', pos='center', bg='#F6F4EF'):
    """One membership tier: photo band at y=200, name, price, credit line, perks (no rules between them)."""
    credit_html = f'<div class="p mu" style="font-size:36px;margin-top:22px">{credit}</div>' if credit else ''
    return f'''<div class="cv {'ink' if dark else ''}"><div class="a" style="left:0;right:0;top:200px;height:560px;background:{bg} url('{img}') {pos}/{fit} no-repeat"></div>
  <div class="a" style="left:80px;right:80px;top:820px"><div class="lb">{label}</div>
  <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:20px">
    <div class="h" style="font-size:72px">{name}</div><div class="pr" style="font-size:46px">{price}</div></div>
  {credit_html}
  <div style="margin-top:20px">{''.join(f'<div class="li">{p}</div>' for p in perks)}</div></div>{cta(link)}</div>'''

# ---------------------------------------------------------------- shoppers
frame('1-pick-your-pour', full(ph('blonde-back.png'), 'Addendum Memberships', 'Pick your pour',
      'Savings on every order, plus hair credit every month. Billed monthly. Cancel anytime.', 'See the memberships', pos='center 20%'))
frame('2-happy-hour', tier(ph('clip-in-sets/whiskey-sour.jpg'), 'Shopper membership', 'Happy Hour', '$29 / mo', '',
      ['5% off all hair', 'Free standard shipping on every order', 'Birthday gift'], 'Join Happy Hour', fit='contain', bg='#F6F5F2'))
frame('3-reserve', tier(lm('hair-light'), 'Shopper membership', 'Reserve', '$109 / mo',
      'Your full $109 goes to hair credit. With 10% off, that’s $1,453 in hair a year.',
      ['10% off all hair', 'Free standard shipping on every order', 'A welcome gift and a birthday gift'], 'Join Reserve', dark=True))
frame('4-top-shelf', tier(lm('ds-bottle'), 'Shopper membership', 'Top Shelf', '$229 / mo',
      'Your full $229 goes to hair credit. With 15% off, that’s $3,233 in hair a year.',
      ['15% off all hair', 'A free Double Shot every year', 'Free shipping and a birthday gift'], 'Join Top Shelf', pos='35% center'))
frame('5-never-expires', f'''<div class="cv ink"><div class="a" style="left:80px;right:80px;top:330px"><div class="lb">Reserve and Top Shelf</div>
  <div class="h" style="font-size:72px;margin-top:22px">Your credit<br>never expires</div>
  <div class="p" style="margin-top:30px">Hair credit banks every month and stays yours, even if you cancel.</div></div>{cta('Join a membership')}</div>''')

# ---------------------------------------------------------------- stylists
frame('6-open-a-tab', full(lm('salon-wefts'), 'For Back Bar stylists', 'Open a tab',
      'Memberships with pro pricing and hair credit every month, for approved Back Bar stylists.', 'Open a tab'))
TABS = [('Bar Tab', '$250 / mo', '5% off pro pricing', '$3,158'),
        ('Standing Order', '$500 / mo', '10% off pro pricing', '$6,667'),
        ('House Account', '$1,000 / mo', '15% off pro pricing', '$14,118')]
rows = ''.join(f'''<div style="margin-top:64px"><div style="display:flex;justify-content:space-between;align-items:baseline">
  <div class="h" style="font-size:60px">{n}</div><div class="pr" style="font-size:42px">{pr}</div></div>
  <div class="p mu" style="font-size:36px;margin-top:12px">{off} · {v} in hair a year</div></div>''' for n, pr, off, v in TABS)
frame('7-stylist-tiers', f'''<div class="cv ink"><div class="a" style="left:80px;right:80px;top:300px"><div class="lb">Stylist memberships</div>
  <div class="p" style="margin-top:22px">Your full monthly amount goes to hair credit.</div>{rows}</div>{cta('Open a tab')}</div>''')
frame('8-stylist-perks', tier(lm('salon-extensions'), 'Stylist perks', 'On the house', '',
      '',
      ['Free standard shipping on every order', 'Standing Order: a free Installation Toolkit every year',
       'House Account: a Toolkit, a Double Shot and $100 accessories credit every year'], 'Open a tab', pos='center 25%'))

only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in FRAMES:
    if only in n: render(OUT, n, b, CSS, 1080, 1920)
