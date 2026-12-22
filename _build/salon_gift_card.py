#!/usr/bin/env python3
"""Addendum Salon gift card (user, 2026-12-22): a plain white card with the Addendum Salon logo.
Logo: assets/addendum-salon-logo.png (the user's ADDENDUM | SALON logo, black on transparent, 861 x 90), 960 px wide on the 2100 px card (1300 was too big, 861 too small).
Card ratio is a standard gift card (3.375 x 2.125 in). Output: salon-gift-card/gift-card.jpg (2100 x 1322).
Run:  python3 salon_gift_card.py
"""
import os
from common import IG, HERE, url, render

OUT = os.path.join(IG, 'addendum-salon/gift-card')
LOGO = url(HERE, 'assets', 'addendum-salon-logo.png')
W, H = 2100, 1322
css = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#fff}}
.card{{position:relative;width:{W}px;height:{H}px;background:#FFFFFF;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.logo{{width:960px;height:auto}}
"""
body = f'<div class="card"><img class="logo" src="{LOGO}" alt="Addendum Salon"></div>'
render(OUT, 'gift-card', body, css, W, H)
