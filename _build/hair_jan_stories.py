#!/usr/bin/env python3
"""Addendum Hair: three new story days for the coming weeks (user, 2026-12-22), in the editorial story format
(story_format.py, Hair type) and the same 4-frame shape as the new Salon days. Topics from older Hair sets, avoiding this
week's: memberships, find your shade, ways to wear extensions. No CTAs. Covers get bigger text and dim .28.
Wording: hair-memberships-stories, the 12/14 clip-in stories (shade notes) and the 'four ways' post.
Photos: Addendum Hair product shots (no AI on-hair, no loop tools, no Lisa).
Run:  python3 hair_jan_stories.py [filter]
"""
import os, sys
import story_format
from story_format import story, css
from common import IG, ph, render
story_format.SHOW_CTA = False
def s(*a, **k): return story('hair', *a, **k)
INK = '#111110'
COVER = dict(hpx=108, bpx=46, dim=.28)

def list_frame(items, bg=INK):
    """Items on one ink slide, well spaced (Hair version of the Salon list slides)."""
    rows = ''.join(f'''<div style="margin-top:{0 if i == 0 else 150}px"><div class="lb" style="font-size:22px">{lab}</div>
      <div class="h" style="font-size:46px;margin-top:16px">{head}</div>
      <div class="p" style="font-size:30px;margin-top:16px;white-space:nowrap">{body}</div></div>''' for i, (lab, head, body) in enumerate(items))
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">{rows}</div></div>'''

DAYS = {
 'mon-2026-12-28': [
  ('1-memberships', s(ph('wefts-creative.jpg'), 'Addendum Memberships', 'Pick<br><i>your pour</i>',
     'Savings on every order, plus hair credit.', '', layout='low', pos='center', **COVER)),
  ('2-tiers', list_frame([
     ('$29 / month', 'Happy <i>Hour</i>', '5% off all hair, free shipping and a birthday gift.'),
     ('$109 / month', '<i>Reserve</i>', '10% off. That’s $1,453 in hair a year.'),
     ('$229 / month', 'Top <i>Shelf</i>', '15% off. That’s $3,233 in hair a year.')])),
  ('3-never-expires', s(ph('clip-in-sets/prosecco.jpg'), 'Reserve and Top Shelf', 'Credit that <i>stays</i>',
     'Hair credit banks every month and stays yours.', '', layout='split', split_at=640, light=True, bg='#F4F3EF', blend=True, size='3600px auto', pos='50% 70%')),
  ('4-cancel', s(ph('doubleshot-lime.jpg'), 'Addendum Memberships', 'Cancel <i>anytime</i>',
     'Billed monthly. Savings on every order.', '', layout='split', split_at=720, bg='#111110', blend=True, pos='center 20%')),
 ],
 'wed-2026-12-30': [
  ('1-shades', s(ph('clip-in-sets/whiskey-sour.jpg'), 'Reserve Clip-Ins', 'Find<br><i>your shade</i>',
     'Each one named after a cocktail.', '', layout='low', size='3600px auto', pos='50% 62%', **COVER)),
  ('2-bees-knees', s(ph('clip-in-sets/bees-knees.jpg'), 'Blonde', 'Bee’s <i>Knees</i>',
     'Pale honey blonde with a soft, creamy finish.', '', layout='split', split_at=560, light=True, bg='#F4F3EF',
     size='1500px auto', pos='52% 0%')),
  ('3-dark-n-stormy', s(ph('clip-in-sets/dark-n-stormy.jpg'), 'Brunette', 'Dark N’ <i>Stormy</i>',
     'Deep chocolate with flashes of golden rum.', '', layout='split', split_at=560, light=True, bg='#F4F3EF',
     size='1500px auto', pos='52% 0%')),
  ('4-match', s(ph('clip-in-sets/vesper-martini.jpg'), 'Not sure of your shade?', 'We’ll <i>match you</i>',
     'Send us a photo in natural light.', '', layout='low', light=True, size='3600px auto', pos='50% 70%')),
 ],
 'sat-2027-01-02': [
  ('1-methods', s(ph('method-ktips.jpg'), 'Addendum Hair', 'Find<br><i>your method</i>',
     'Clip-ins, tape, K-Tips or wefts.', '', layout='low', pos='center', **COVER)),
  ('2-tape', s(ph('method-tapes.jpg'), 'Redefined Tape', 'Single or <i>double</i>',
     '12-inch sheets, made for hybrid installs.', '', layout='low', pos='center', text_bottom=200)),
  ('3-methods', list_frame([
     ('At home', '<i>Clip-Ins</i>', 'Clip them in and out yourself, whenever you want.'),
     ('In the salon', '<i>Tape</i>', '12-inch sheets, used single or double sided.'),
     ('In the salon', 'K-<i>Tips</i>', 'Fused one by one, so they move like your own hair.'),
     ('In the salon', '<i>Wefts</i>', 'Installed in rows for length and volume.')])),
  ('4-stylist', s(ph('method-wefts.jpg'), 'Tape, K-Tips and wefts', 'Installed <i>by a stylist</i>',
     'Clip-ins are yours to wear at home.', '', layout='low', pos='center 30%')),
 ],
}
only = sys.argv[1] if len(sys.argv) > 1 else ''
for day, frames in DAYS.items():
    out = os.path.join(IG, 'addendum-hair', 'stories', day)
    for n, b in frames:
        if only in day + '/' + n: render(out, n, b, css('hair'), 1080, 1920)
