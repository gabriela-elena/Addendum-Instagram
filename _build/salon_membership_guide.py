#!/usr/bin/env python3
"""Addendum Salon membership guide: a feed carousel (1080x1350), Salon look. Details from addendumsalon.com/memberships
(read 2026-12-15). The cover is the grid's one text post, set on a photo. Run: python3 salon_membership_guide.py
"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salon_week2.py')).read()
exec(src.split('# ---------------------------------------------------------------- stories')[0])
OUT = os.path.join(IG, 'addendum-salon/stories/membership-guide')
G = os.path.join(IG, 'addendum-salon/grid')
def g(n): return url(G, n + '.jpg')
def mono(t, px=24, c=None): return f'<div class="mo" style="font-size:{px}px{";color:"+c if c else ""}">{t}</div>'
def slide(img, pos, label, name, price, lines, note=''):
    rows = ''.join(f'<div class="p" style="font-size:38px;margin-top:14px">{l}</div>' for l in lines)
    return f'''<div class="cv" style="background:{K}"><div class="a" style="left:0;right:0;top:0;height:600px;background:url('{img}') {pos}/cover"></div>
  <div class="a" style="left:72px;right:72px;top:600px;bottom:0;display:flex;flex-direction:column;justify-content:center"><div>{mono(label, 26)}
  <div class="h" style="font-size:88px;margin-top:16px">{name}</div>
  <div class="mo" style="font-size:32px;margin-top:14px;color:{F}">{price}</div>
  <div style="margin-top:22px">{rows}</div>
  {f'<div class="p" style="font-size:30px;margin-top:26px;color:{TAN}">{note}</div>' if note else ''}</div></div></div>'''
S = []
S.append(('1-cover', f'''<div class="cv"><div class="ph" style="background-image:url('{g('12-blowout-finish')}')"></div><div class="fade"></div>
  <div class="a" style="left:72px;right:72px;bottom:90px">{mono('Addendum Salon memberships')}
  <div class="h" style="font-size:96px;margin-top:18px">Luxury, <i>every month</i></div>
  <div class="p" style="font-size:38px;margin-top:20px">Extension maintenance and blowouts, on one monthly plan.</div>
  <div class="cta" style="margin-top:34px">Swipe to find yours &rarr;</div></div></div>'''))
S.append(('2-extension-signature', slide(g('07-extension-match'), 'center 30%', 'Extension maintenance', 'Signature', '$239 / month',
  ['Up to 8 move-ups a year at your VIP member rate', '20% off all hair, every time you shop', 'Member access to our exclusive hair line', 'A Hair Botox treatment each year, on us'],
  'For single-row clients who want predictable maintenance.')))
S.append(('3-extension-premier', slide(g('09-stylist-styling'), 'center 30%', 'Extension maintenance', '<i>Premier</i>', '$299 / month',
  ['Up to 8 two-row move-ups a year at your top-tier member rate', '20% off all hair, every time you shop', 'Member access to our exclusive hair line', 'A Hair Botox treatment each year, on us'],
  'Our complete plan for two-row and heavy-maintenance clients.')))
S.append(('4-blowout-signature', slide(g('03-blowout-round-brush'), 'center', 'Blowout membership', 'Signature Blowout', '$275 / month',
  ['4 blowouts a month'], 'For guests who love freshly washed, professionally styled hair every week.')))
S.append(('5-blowout-plus', slide(g('hair-sleek-lengths'), 'center', 'Blowout membership', 'Signature <i>Plus</i>', '$325 / month',
  ['4 blowouts a month, with extensions or long hair'])))
S.append(('6-join', f'''<div class="cv" style="background:{K}"><div class="a" style="left:72px;right:72px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
  {mono('How to join')}
  <div class="h" style="font-size:92px;margin-top:18px">Text us <i>to join</i></div>
  <div class="mo" style="font-size:44px;margin-top:30px;color:{F}">(858) 356-8892</div>
  <div class="p" style="font-size:32px;margin-top:40px;color:{TAN}">Extension maintenance memberships are a 12-month commitment, billed monthly. All clients are welcome to member hair pricing.</div></div></div>'''))
for n, b in S: render(OUT, n, b, css(1080, 1350), 1080, 1350)
