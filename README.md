# Zosia's Inspo Lab

A gift: one page, four envelopes (Fonts, Colours, Poster, Composition). Each shows one random Pinterest pin; click to swap, "Shuffle all" to refresh everything, "Save" to keep a pin in the in-browser Saved folder. EN/PL.

- `index.html`: the whole site (served by GitHub Pages).
- `boards.json`: public Pinterest boards each envelope draws pins from. A scheduled Claude task refreshes it weekly: it drops boards that stop working and adds newly found ones.
- `scripts/check_boards.py`: checks boards through Pinterest's public widget feed.

Pins belong to their creators and load live from Pinterest.
