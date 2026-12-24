# Mom's recipes

Mom's recipes from her handwritten cards. One page, `index.html`, served by GitHub Pages.

## Copying new recipes in from the Claude version ("sync")

New cards are photographed in the Claude version of this app, which stores them in its `recipes` collection.

1. Skip any recipe already in `BASE` or `ADDED` in `index.html`. For ones edited there since, update the entry here.
2. Add each new one to `ADDED` under a short id such as `chuck-roast`, with `photos` empty and `src` removed unless it is `claude` (an idea from Claude, not one of Mom's).
3. Save its display photos (the `img` ids), cropped to the card, as `<id>-1.jpg`, `<id>-2.jpg`. Strip location data. Set `cards` where `ADDED` is loaded.
4. Add the photos to the list in `sw.js`, and raise `APP` in `index.html` by 1.

Already copied: banana bread, chuck roast, hash browns (Copycat Cracker Barrel, taken straight from the card photos).
