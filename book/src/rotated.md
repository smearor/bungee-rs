# Vertical Signage

On a smart desk there is no top and bottom - every edge is a
potential storefront. `BungeeRotated` is the family built for
that: each glyph is stored rotated 90 degrees, so a horizontal
text run typeset normally and then rotated as a block reads as a
vertical sign.

<figure class="diagram">
  <img src="img/rotated.svg" alt="The word ARCADE set in BungeeRotated reading top to bottom as a vertical sign">
  <figcaption>type horizontally, rotate the run - the letters
  land upright, marching down the edge</figcaption>
</figure>

## The recipe

1. Select `Bungee Rotated` (or render the rotated TTF directly).
2. Lay the string out **horizontally** - normal advances, normal
   baseline. The letterforms on screen look sideways; that is
   expected.
3. Rotate the completed run 90 degrees around its origin. Each
   letter now stands upright and the word marches downward.

Two mirror variants exist upstream (`BungeeRotated` rotates one
way); the packaged set rotates so that a clockwise block rotation
produces top-to-bottom reading. Rotating the other direction
makes the word read bottom-to-top - useful for the opposite
table edge.

## Why not just rotate text?

Rotating a run of ordinary Bungee gives you a *rotated word* -
every letter lies on its side, which reads as a fallen-over sign.
Rotated letterforms keep each letter upright while the *baseline*
runs vertically: the storefront-sign idiom, where each glyph is
readable on its own without tilting your head.

On the desk this turns player rails, seat names and edge marquees
into real signage: a word can climb the left edge, another descend
the right, each still legible to the players sitting beside it.

## Ornaments travel along

The rotated cuts carry their own subset of the ornament codepoints
(the subset vertical signs need - caps, chevrons, arrows). The
`BannerShape`/`BlockShape` codepoints render in both families;
in a vertical run the cap glyphs are rotated along with everything
else, so a `Banner` set in a rotated cut frames the sign along its
vertical axis.
