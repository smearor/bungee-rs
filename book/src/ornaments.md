# Ornaments

Every Bungee font ships a set of ornament glyphs - cap shapes that
frame a word into a continuous banner, and standalone block shapes
meant to sit behind lettering. Most live in the Unicode
private-use area (`U+E1xx`), so the crate exposes them as typed
enums rather than magic codepoints. They are plain glyphs: select
the font, `show_text` the char, done.

## `BannerShape` - cap pairs

A banner is a *begin cap + lettering + end cap* drawn as one
background layer, so the caps hug the word. Each shape comes as a
matched begin/end pair:

<figure class="diagram">
  <img src="img/banner-shapes.svg" alt="The eight banner cap pairs - Circle, Arrow, DecoBig, Deco, Crown, Square, Rounded, Swallowtail - each drawn as its begin and end glyph">
  <figcaption>the eight cap pairs, begin glyph left of end glyph</figcaption>
</figure>

| Variant | Begin | End |
|---|---|---|
| `Circle` | `◖` `U+25D6` | `◗` `U+25D7` |
| `Arrow` | `U+E15A` | `➡` `U+27A1` |
| `DecoBig` | `U+E165` | `U+E166` |
| `Deco` | `U+E169` | `U+E16A` |
| `Crown` | `U+E16D` | `U+E16E` |
| `Square` | `U+E171` | `U+E172` |
| `Rounded` | `U+E175` | `U+E176` |
| `Swallowtail` | `U+E185` | `U+E186` |

```rust
use bungee::BannerShape;

ctx.show_text(&BannerShape::Swallowtail.begin().to_string())?;
```

## `BlockShape` - standalone pieces

Block shapes are signage elements in their own right - paint one
behind a word or a number:

<figure class="diagram">
  <img src="img/block-shapes.svg" alt="The ten block shapes - Square, Circle, Shield, rounded box, two slants and four chevrons">
  <figcaption>the ten block shapes</figcaption>
</figure>

| Variant | Codepoint | Variant | Codepoint |
|---|---|---|---|
| `Square` | `⬛` `U+2B1B` | `SlantRight` | `U+E15F` |
| `Circle` | `⬤` `U+2B24` | `ChevronLeft` | `U+E184` |
| `Shield` | `U+E15D` | `ChevronRight` | `U+E181` |
| `BoxRounded` | `U+E15E` | `ChevronUp` | `U+E182` |
| `SlantLeft` | `U+E160` | `ChevronDown` | `U+E183` |

```rust
use bungee::BlockShape;

ctx.show_text(&BlockShape::Shield.glyph().to_string())?;
```

## Coverage notes

- Both families carry the ornament set. `Bungee` (regular-family
  cuts) covers the full private-use block `U+E157`–`U+E224` - the
  shapes above plus many more upstream glyphs not yet exposed.
  `BungeeRotated` covers the subset vertical signage needs.
- Three shapes double as real Unicode characters (`◖◗`, `➡`,
  `⬛`, `⬤`) - they still render through the Bungee glyphs as
  long as the Bungee face is selected, because PUA and Unicode
  codepoints alike are just cmap entries here.
- The codepoints mirror the upstream `bungee.js` tester tables on
  [djr.com/bungee](https://djr.com/bungee).
