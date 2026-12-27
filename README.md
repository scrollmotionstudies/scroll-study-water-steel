# Scroll study: the product holds still, the page moves around it

![Still from the study](stills/water-steel-study-2026-11-22-middle.png)

A single-page scroll motion study, first made November 22, 2026. Watch the 9-second clip in `water-steel-study-2026-11-22.mp4`, or open `index.html` in a browser and scroll.

## Why a rulebook, not a style menu

A style menu hands you dozens of moods and effects. A rulebook sets limits: what stays still, what moves, when one accent lands, a calm no-motion fallback for anyone who wants it or scrolls fast, and keeping the product as the hero.

- **What stays still.** The product holds its place.
- **What moves.** Backgrounds and transitions, not the interface.
- **When one accent lands.** After everything else has settled, on the one thing that matters.
- **A calm no-motion fallback.** For anyone who wants it, and for anyone who scrolls fast.
- **The product stays the hero.** Motion explains it. It does not compete with it.

A menu offers choices. A rulebook decides what is allowed.

Side by side on the rules page, right under this section: an unnamed scroll template with generic timings against the five named Water & Steel rules (12s, 1080p, 60 fps). [side-by-side-named-rules.mp4](rules/clips/side-by-side-named-rules.mp4)

## The rules it follows

- **Steel holds.** The product card is pinned and never moves. Its inner state steps rigidly, with no bounce or overshoot.
  - **What it explains:** The product is the thing to watch. Holding it still keeps it the hero while the story moves around it.
  - **Ask your AI:** `Pin the product in place and keep it still while the story scrolls around it. Step its inner state rigidly, with no bounce or overshoot.`
- **Water moves.** The background lines and tint drift and change shape from chapter to chapter.
  - **What it explains:** Movement belongs to the setting. The background can flow, and the interface stays still and readable.
  - **Ask your AI:** `Give backgrounds and transitions the fluid motion. Do not animate the interface with that fluid motion.`
- **One accent, last.** A single ice-blue accent arrives at the end and nowhere else.
  - **What it explains:** One thing matters most. The accent arrives last, on that one thing, after the rest has settled.
  - **Ask your AI:** `Use one accent color on one element, and bring it in only after everything else has settled.`
- **Measured in scroll, not time.** Every change is tied to scroll position, not a timer.
  - **What it explains:** The reader stays in control. The change follows scroll position, so it pauses and reverses with the scroll.
  - **Ask your AI:** `Drive every change from scroll position, not a timer, so stopping or reversing the scroll stops or reverses the change.`
- **If a thumb can outrun it, it never hides content.** On a fast flick, every reveal snaps to its finished, readable state. Motion sits on top of the content; it never decides when you get to read it.
  - **What it explains:** Reading comes first. On a fast flick the page lands finished, so motion never decides when the content can be read.
  - **Ask your AI:** `On a fast flick, snap every reveal to its finished, readable state. Never let motion hide content.`

Every scroll section must have a defined start, end, and hand-off.

## The rules page

`rules/` is a one-page guide to the five rules, each with its own short clip rendered from the study: https://scrollmotionstudies.github.io/scroll-study-water-steel/rules/

The system clip at the top of that page has a Dark / Light toggle. Dark is the default. Light plays the same 14.5-second sequence on a light canvas: [five-rules-system-light.mp4](rules/clips/five-rules-system-light.mp4).

The rules page links to the waitlist for early access to the Water & Steel rulebook: https://waterandsteel.oxb23.com

## Files

- `index.html` is the study itself, with no dependencies.
- `record.py` renders the page frame by frame in headless Chromium (Playwright) at 1920x1080 and 60 fps, then encodes H.264 with ffmpeg.
- `stills/` holds three frames from the start, middle and end.
- `rules/record_rules.py` renders the five per-rule clips (720p H.264) and their poster stills into `rules/clips/`.

© 2026. All rights reserved. You're welcome to study it and learn from it; please ask before reusing it.
