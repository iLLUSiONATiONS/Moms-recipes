# Mom's recipes

Mom's recipes from her handwritten cards. One page, `index.html`, served by GitHub Pages.

## Copying new recipes in from the Claude version ("sync")

New cards are photographed in the Claude version of this app, which stores them in its `recipes` collection.

1. Skip any recipe already in `BASE` or `ADDED` in `index.html`. For ones edited there since, update the entry here.
2. Add each new one to `ADDED` under a short id such as `chuck-roast`, with `photos` empty and `src` removed unless it is `claude` (an idea from Claude, not one of Mom's).
3. Save its display photos (the `img` ids), cropped to the card, as `<id>-1.jpg`, `<id>-2.jpg`, and a small copy (360 px) of the first as `t/<id>-1.jpg`. Strip location data, and check nothing private shows around the card. Set `cards` (how many photos) and `star` (1 if starred on the card) in the entry.
4. Add the photos to the lists in `sw.js`, and raise `APP` in `index.html` by 1.
5. Add an entry for the new version to `NEWS` in `index.html`: short, plain lines, naming the new recipes. People see it as "App Updated" the next time they open the app. Do this for every update, not only recipes.

Copied through Dec 25, 2026: everything in `ADDED`. "Ham Loaf B" is the same card as `ham-loaf`, so it was left out. "Philip's Cheesecake Casserole" is `philly-cheesesteak-casserole` here. The Claude version's "Copycat Cracker Barrel Hashbrowns" is `hash-browns`.
