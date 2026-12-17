# Banners

`Banner` is the convenience newtype that builds the
*cap + lettering + cap* string in one call - the classic sign
maker's pennant, where the caps grow out of the word itself.

<figure class="diagram">
  <img src="img/banner-anatomy.svg" alt="A swallowtail banner: a pink begin cap, the word LIQUOR in yellow, and a pink end cap">
  <figcaption>a `Banner` is one string - the caps and the
  lettering just happen to paint in different colors</figcaption>
</figure>

## The API

```rust
use bungee::{Banner, BannerShape};

let banner = Banner::new("LIQUOR", BannerShape::Swallowtail, BannerShape::Swallowtail);
ctx.show_text(banner.as_str())?;
// or format!("{banner}")
```

`Banner::new(text, begin, end)` wraps `text` between the cap
glyphs. `as_str()` hands the composed string to `show_text`, and
`Display` makes it printable/formatable everywhere a string fits.

## Mixing caps

Matching pairs give the symmetric sign; mixing shapes is
deliberately allowed - a `Rounded` begin with an `Arrow` end reads
as a one-way pointer:

```rust
// "ENTRANCE" with a rounded left cap and an arrow tip
Banner::new("ENTRANCE", BannerShape::Rounded, BannerShape::Arrow);
```

## Layering a banner

The figure above was painted in **one pass with two colors** by
splitting the run: caps get an accent ink, lettering gets the body
ink. On the desk the equivalent recipe is:

1. Draw the caps (begin + end) in the accent color.
2. Draw the lettering in the body color between them - or paint
   the whole banner string as the background layer and the
   lettering on top in a second color, which is the upstream
   intended use (caps hugging dimensional lettering).

The cap glyphs carry no internal spacing against the letters -
the banner looks continuous because cap advance widths are cut to
kiss the neighboring letter.

## Vertical banners

Set a `Banner` string in a `BungeeRotated` cut and rotate the run
as described in [Vertical Signage](./rotated.md) - the caps frame
the sign along its vertical axis, caps at the top and bottom of
the edge-running word.
