# Philosophical Thought website: style guide and update steps

This is the record of how the site looks and how to update it. Any future
change, by Ali or by Claude, should follow it so every page stays consistent.

## Where things live

```
philosophicalthought/      the GitHub repository
  STYLE.md                 this file
  content.py               ALL text and links: videos, posters, collections, playlist
  build.py                 turns content.py into the HTML pages (don't hand-edit the HTML)
  assets/style.css         colours, fonts, layout
  assets/site.js           mobile menu, infographic viewer, filters, search
  images/infographics/     01.webp, 02.webp ... named by video number
  images/posters/          preview images, named from the poster title (see below)
  downloads/posters/       poster PDFs and PowerPoints hosted on the site itself
  docs/                    the finished site, published by GitHub Pages
```

To publish a change: edit `content.py` (and drop images in), run
`python3 build.py`, then commit and push. GitHub Pages republishes `docs/`
within a minute or two.

## Look

| Element | Rule |
|---|---|
| Palette | Navy ink `#1b2133` (header, page heads, hero), parchment `#f7f3ea` page background, cream cards `#fffdf8`, warm gold accent `#b0832f`, soft gold `#f1e5c8` for tags and the active menu item. YouTube buttons are red `#c4302b` and are the only red on the site. |
| Fonts | Headings: Cormorant Garamond (serif, 600). Body, buttons, labels: Inter. |
| Eyebrows | Small gold uppercase label above every page title and card title (letter-spaced). |
| Page head | Navy band with eyebrow, serif H1 and a grey one-paragraph lede. |
| Cards | Cream, 1px warm border, 14px rounded corners, soft shadow, gold border on hover. |
| Buttons | Pill-shaped. Primary = gold fill; secondary = cream outline; YouTube = red with a white play icon. |
| Width | Content max 1180px, 24px side padding. Below 760px cards stack; below 980px the menu folds into a button. |
| Brand | Gold circle with an italic φ, then "Philosophical Thought" in the serif. |

## Home page

1. Dark navy hero (eyebrow, two-line serif title, lede, buttons, stats).
2. **Introduction video** (`INTRO_VIDEO` in content.py) on parchment, right
   after the hero: the video on the left (7/12 width, rounded, soft shadow,
   plays on the page with its own controls), and on the right an eyebrow
   "Start here", a serif heading, one short paragraph and two buttons
   (red YouTube button, cream "Browse the library"). Stacks on phones.
   The file lives in `assets/media/`; its poster image is a clean still from
   the video (no watermark showing).
3. Explore tiles, then the three latest videos.

## Video entries (Videos 1–15, 16–30, 31+)

- One full-width card per video, in a single column.
- **Infographic first:** the NotebookLM infographic fills the top of the card
  at full width (they are landscape, 2752 × 1536). Clicking it opens it full
  size in the viewer. A video with no infographic shows no image; its card
  gets a gold top edge instead.
- Below it, in order: gold number (01, 02…), tradition tag, serif title,
  "by Author" in gold, the full description (blank lines in content.py become
  separate paragraphs), then the red **Watch the video summary on YouTube** button.
- **Videos are links, never embedded**, so every view and subscription happens
  on the YouTube channel. Links open in a new tab. Videos with two cuts
  (e.g. short and long) get one red button each.
- Every video link also carries the playlist (`PLAYLIST_ID`), so YouTube
  plays the next summary automatically after one ends.
- A red **YouTube playlist** item ends the menu, and a red "The full playlist
  on YouTube" button sits on every video page head, the home hero and the footer.
- Page head text = `VIDEOS_INTRO`. Filter chips (by tradition) and a search
  box sit above the list. Every video page ends with ← previous / next → links.
- Titles, authors and descriptions follow Ali's own wording and spellings
  (e.g. Al-Sadar, Ghazzali, Krishnamurty, Thus Spake Zarathustra). Don't
  "correct" them.

## Posters & Documents (one page, as on the Google Site)

1. The **Special note** (gold-tinted box, `POSTERS_NOTE`).
2. One wide card per poster: preview image on a sand-coloured panel on the
   left; on the right the "Poster N · size" eyebrow, title, description, then
   a **Download** list. Each row is a bold link ("Large poster · PDF") with a
   grey note on size. Order: Large Slides, Large PDF, Printable Slides,
   Printable PDF, Image prompts.
3. Poster files can live on Google Drive (full links) or in `downloads/posters/`
   (link as `downloads/posters/<file>`); .pptx links download directly.
   Posters not ready yet are faded with a dashed "Coming soon" badge.
4. **YouTube collections**: cards with a gold top edge and pill buttons.
5. **History courses by my son Haider Ali**: one card with a link list.

Preview image file name = the title in lower case with dashes, e.g.
`images/posters/a-parallel-history-of-the-world.webp`. Current previews are
page 1 of each poster's landscape PDF (Burial: the 18 × 24 poster).

## Footer

Brand, tagline, playlist button; then "Website maintained by",
the spelled-out contact line, "Last updated" (`UPDATED`) and the credits line.
Update `UPDATED` in content.py whenever you publish.

## Images

Convert big PNGs before adding: 2200 px wide WebP, quality 82 (about
150–500 KB each instead of 5 MB). Any .png/.jpg/.webp works if you skip this.

## Adding things

- **New video:** add a line at the end of `VIDEOS` in content.py:
  `("Title", "Author", "Tradition", "Full description…", [("Summary", "YOUTUBE_ID")]),`
  The YouTube ID is the part after youtu.be/ (drop anything from ? onward).
  Its number is its position. Videos 31 onward go to the Videos 31+ page
  automatically; add a new entry to `VIDEO_PAGES` in build.py when that page
  gets long (e.g. 46+).
- **Its infographic:** save it as `images/infographics/NN.webp` (or .png/.jpg)
  with the same number, e.g. `27.webp` for Hajj.
- **Traditions in use:** Western, Islamic, Eastern, Mysticism, Political &
  Economic, Religion & History, Indigenous. Reuse these spellings exactly so
  the filter chips stay grouped.
