#!/usr/bin/env python3
"""Addendum Hair gift guide, 2026-12-22: 6 stories in the editorial story format (story_format.py, Hair type)
and a 5-slide feed carousel in the hair_week2 post look. Color-forward product photos, no AI clip-in renders.
Facts: Double Shot, brush and clip-in product pages; Happy Hour from hair-memberships-stories.md.
Run:  python3 hair_gift_guide.py [filter]
"""
import os, sys
from common import IG, url, ph, render
import story_format
from story_format import story, css as story_css
story_format.SHOW_CTA = False  # the user adds the CTAs in Instagram

OUT_S = os.path.join(IG, 'addendum-hair/stories/gift-guide-2026-12-22')
OUT_P = os.path.join(IG, 'addendum-hair/posts/gift-guide-2026-12-22')
def s(*a, **k): return story('hair', *a, **k)
CREAM = '#F6F4EF'

STORIES = [
 ('1-gift-guide', s(ph('products/doubleshot-editorial-pink.jpg'), 'The Addendum gift guide', 'Gifts for <i>hair people</i>',
   'For the extension wearer, the blowout lover and you.', 'Shop the gift guide', layout='mid', pos='0% center')),
 ('2-double-shot', s(ph('doubleshot-blue.jpg'), 'For the one with extensions', 'Double <i>Shot</i>',
   'The leave-in made for extensions.', 'Shop Double Shot', layout='split', split_at=860)),
 ('3-round-brush', s(ph('brush-reserve-box.jpg'), 'For the blowout lover', 'The <i>Round Brush</i>',
   'Natural boar bristles and a cork handle.', 'Shop the round brush', layout='low')),
 ('4-bundle', s(ph('brush-proof-pair.jpg'), 'For wet and dry', 'The brush <i>bundle</i>',
   'The Wet Brush and the Dry Brush, together.', 'Shop the bundle', layout='split', split_at=820, light=True, bg=CREAM)),
 ('5-clip-ins', s(ph('clipins-set.jpg'), 'For the one with plans', 'Reserve <i>Clip-Ins</i>',
   'Eight pieces of 100% virgin human hair.', 'Shop clip-ins',
   layout='split', split_at=620, img_bottom=1580, fit='contain', light=True, bg='#F4F5F0')),
 ('6-for-you', s(ph('doubleshot-lime.jpg'), 'And one for you', 'Happy <i>Hour</i>',
   '$29 a month, with 5% off all hair.', 'Join Happy Hour', layout='split', split_at=820, pos='center 20%')),
]

# feed carousel: reuse the hair_week2 post templates and css
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hair_week2.py')).read()
ns = {}
exec(src.split('# ---------------------------------------------------------------- story templates')[0].split('STORIES, POSTS')[0], ns)
post_part = src.split('# ---------------------------------------------------------------- posts (1080x1350)')[1].split('def post(')[0]
exec(post_part, ns)
p_photo, p_step, post_css = ns['p_photo'], ns['p_step'], ns['css']

L = 'The gift guide'
POSTS = [
 ('1-cover', p_photo(ph('products/doubleshot-editorial-lying.jpg'))),
 ('2-double-shot', p_step(ph('products/doubleshot-product-1.jpg'), L, '01 / 04', 'For the one with extensions',
   'Double Shot, the leave-in made for extension hair.', pos='center 45%')),
 ('3-round-brush', p_step(ph('brush-reserve-water.jpg'), L, '02 / 04', 'For the blowout lover',
   'The Reserve Round Brush: natural boar bristles, cork handle.', pos='center 40%')),
 ('4-brushes', p_step(ph('products/brushes-three-light.jpg'), L, '03 / 04', 'For wet and dry',
   'The Wet Brush and the Dry Brush, made for extensions.')),
 ('5-clip-ins', p_step(ph('clipins-flatlay.jpg'), L, '04 / 04', 'For the one with plans',
   'Reserve Clip-Ins: eight pieces of 100% virgin human hair.', pos='center 30%')),
]

only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in STORIES:
    if only in n: render(OUT_S, n, b, story_css('hair'), 1080, 1920)
for n, b in POSTS:
    if only in n: render(OUT_P, n, b, post_css(1080, 1350), 1080, 1350)
