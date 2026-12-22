#!/usr/bin/env python3
"""Addendum Salon last-minute gift guide stories (1080x1920) for 12/22-12/24, in the editorial story format
(story_format.py, from the user's reference). A second set after salon_gift_guide.py (12/18), with different
photos: gifts picked by who they're for. Products: Double Shot, the Milbon Gold line, Reserve Clip-Ins and Oribe sets on the Square shop.
Run:  python3 salon_gift_guide_lastminute.py
"""
import os
from common import IG, HERE, PH, url, render, SALON_PH, LM_PH
import story_format
from story_format import story, css, CTA_TOP
story_format.SHOW_CTA = False  # the user adds the CTAs in Instagram
from common import esc

OUT = os.path.join(IG, 'addendum-salon/stories/gift-guide-last-minute')
MIL = os.path.join(SALON_PH, 'Milbon-product-photos')
ORI = os.path.join(SALON_PH, 'Oribe-product-photos')
def s(*a, **k): return story('salon', *a, **k)

G = [
 ('1-last-minute', s(url(HERE, 'assets', 'milbon-smooth-shelf-retouched.jpg'), 'Last-minute gifts', 'Picked by<br><i>who they are.</i>',
   'Gifts from our shelves, ready to pick up.', 'Shop gift sets', layout='low', size='1440px auto', pos='45% 100%')),
 ('2-double-shot', s(url(PH, 'products', 'doubleshot-editorial-pink.jpg'), 'For the one with extensions', 'Double <i>Shot.</i>',
   'Leave-in for hair and extensions.', 'Shop Double Shot', layout='low', pos='0% center')),
 ('3-gold-line', s(url(HERE, 'assets', 'milbon-box-hand.jpg'), 'For the one who wants the best', 'Milbon <i>Gold line.</i>',
   'We’ll choose the best product for them.', 'Shop Milbon', layout='top', light=True)),
 ('4-clip-ins', s(url(PH, 'clip-in-sets', 'old-fashioned.jpg'), 'For the one with plans', 'Reserve <i>Clip-Ins.</i>',
   'Our stylists can help choose the shade.', 'Shop clip-ins', layout='mid', size='2300px auto', pos='52% 21%', bg='#F5F4F0')),
 ('5-has-everything', s(url(ORI, '01-gold-lust', '04-gold-lust-nourishing-hair-oil', '03-oribe-gold-lust-nourishing-hair-oil-PICKED.jpg'),
   'For the one who has everything', 'Oribe <i>Gold Lust.</i>', 'The Gold Lust Collection Set.', 'Shop Gold Lust', layout='top', light=True, pos='12% center', text_top=318)),
 ('6-oribe', s(url(HERE, 'assets', 'oribe-lineup.jpg'), 'For the Oribe lover', 'The full <i>Oribe line.</i>',
   'Care and styling, on our shelves.', 'Shop Oribe', layout='top', light=True, size='3200px auto', pos='14% 35%', text_top=230)),
 ('7-gift-card', s(url(SALON_PH, 'blonde-client.jpg'), 'Can’t decide?', 'Give an Addendum<br><i>gift card.</i>',
   'For their next appointment.', 'Shop gift cards', layout='low', pos='center 15%')),
]
for n, b in G: render(OUT, n, b, css('salon'), 1080, 1920)
