# Addendum Instagram

Instagram posts, stories, grids and captions for Addendum Hair and Addendum Salon, plus the `_build` scripts that make them.

```
addendum-hair/
  stories/   one folder per story set (brushes, clip-ins, memberships, week-2026-12-21, …)
  posts/     feed posts and carousels by week
  copy/      captions, story text and weekly plans for Addendum Hair
addendum-salon/
  stories/   one folder per story set (week-2026-12-14, wed-2026-12-23, sat-2026-12-26, …)
  posts/     feed posts by week
  grid/      the Salon grid images
  gift-card/ the white Addendum Salon gift card
  copy/      captions, story text and weekly plans for Addendum Salon
plans/       content plans and docs that cover both brands
_build/      the scripts and grid arrangers (each script says which folder it writes to)
```

The new story look (photo-led, small eyebrow, italic headline, one-line text) is `_build/story_format.py`.

The build scripts read photos from the sibling folder `../Addendum-Square-Site/4-Photos` and from the Lauren Monet shoot folder, so keep these folders where they are.

`TODO.md` is the Instagram to-do list.
