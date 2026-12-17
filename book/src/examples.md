# Examples

Sign vocabulary, redrawn from the shipped fonts - the same idioms
the [djr.com tester](https://djr.com/bungee) plays with (storefront
columns, preset color themes, cap shapes), rendered through
`generate_figures.py` straight from the glyph outlines.

## The storefront strip

The signature Bungee look - a wall of vertical signs, each a
different color, marching down its column. On the desk each edge
of a card or rail can carry one of these.

<figure class="diagram">
  <img src="img/ex-vertical.svg" alt="Four vertical signs on a shared dark wall: LAUNDRY in yellow, MOTEL in blue, LIQUOR in pink, PIZZA in green, all reading top to bottom">
  <figcaption>four `BungeeRotated` runs, each
  `translate(x, y) rotate(90)` on its column</figcaption>
</figure>

```rust
// one sign, same recipe as the figure:
ctx.save()?;
ctx.translate(column_x, top_y);
ctx.rotate(FRAC_PI_2);
ctx.select_font_face("Bungee Rotated", FontSlant::Normal, FontWeight::Normal);
ctx.show_text("LAUNDRY")?;
ctx.restore()?;
```

## Color themes

Four recipes from the [Layering](./layering.md) table applied to
real words - the offset `Shade` pass is what sells the dimension,
the `Inline` vein adds the neon.

<figure class="diagram">
  <img src="img/ex-chromatic.svg" alt="Four chromatic sign examples: COCKTAILS with pink shade behind yellow lettering, HARDWARE in gray over a blue outline, PIZZA with green shade plus blue inline vein, MOTEL in pink with a yellow outline halo">
  <figcaption>COCKTAILS, HARDWARE, PIZZA, MOTEL - two to three
  `show_text` passes each, same metrics throughout</figcaption>
</figure>

## Banners

One string per sign: `Banner::new` wraps the word between cap
glyphs, and the caps take an accent ink in the same pass. The
last row mixes a `Square` begin with an `Arrow` end - the
one-way-pointer variant the API deliberately permits.

<figure class="diagram">
  <img src="img/ex-banners.svg" alt="Four banner signs: PARKING framed by pink swallowtail caps, VACANCY by green rounded caps, BARBER by blue deco caps, and LIQUOR running from a yellow square cap into a yellow arrow">
  <figcaption>PARKING, VACANCY, BARBER, LIQUOR - caps accent the
  string, lettering stays in the body ink</figcaption>
</figure>

```rust
use bungee::{Banner, BannerShape};

let banner = Banner::new("VACANCY", BannerShape::Rounded, BannerShape::Rounded);
ctx.show_text(banner.as_str())?;
```

## Steal these

The vocabulary words themselves matter less than the *density*:
Bungee rewards short words, tight tracking and full-bleed color.
Single-letter edges ("M", "24") fall back to `BlockShape` pieces -
a `Shield` behind a seat number is the same sign language.
