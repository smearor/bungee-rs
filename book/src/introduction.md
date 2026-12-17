# Introduction

`bungee-rs` packages the [Bungee](https://djr.com/bungee) typeface by
David Jonathan Ross as Rust embedded-font constants. Bungee is a
chromatic display family celebrating urban signage - the
stacked-letter storefront signs where letters march vertically down
the corner of a building, and where dimension is painted on in
layers of color.

Two properties make Bungee unusually well suited for a smart desk:

- **No up and down.** On a table where players sit on all four
  sides, signage that runs *up* an edge instead of across it is the
  native idiom. The `BungeeRotated` cuts ship letterforms already
  rotated 90 degrees - type the word horizontally, rotate the text
  run, and it reads down an edge like a bar sign.
- **Chromatic layering.** `Inline`, `Shade` and `Outline` are
  metric-compatible cuts designed to be drawn over `Regular` in
  different colors - multi-color signage from plain glyph runs with
  no extra assets.
- **Built-in ornaments.** Every cut ships a set of cap and block
  shape glyphs (mostly in the private-use area) that frame text
  into continuous banners or sit behind it as shields and chevrons.
  The crate exposes them as the `BannerShape`, `BlockShape` and
  `Banner` API instead of raw codepoints.

<figure class="diagram">
  <img src="img/cuts.svg" alt="The five horizontal Bungee cuts rendering the word BUNGEE: solid Regular, Inline with an inner stroke, Shade with a 3-D shadow face, Outline, and thin Hairline">
  <figcaption>the five horizontal cuts - all figures in this book are
  rendered from the shipped glyph outlines</figcaption>
</figure>

## Usage

```toml
[dependencies]
bungee = { git = "https://github.com/smearor/bungee-rs", features = ["all"] }
```

```rust
// install the cuts into fontconfig's per-app font dir
bungee::BUNGEE.install_app("my-app");

// or a single cut into a directory of your choice
bungee::BUNGEE_REGULAR.install(dir);
```

Each cut is an `EmbeddedFont` constant behind its own feature flag,
so the binary only carries the fonts it actually uses. `BUNGEE` is
the `EmbeddedFonts` set of all nine cuts (feature `all`);
`BUNGEE_ROTATED` bundles just the rotated cuts (feature `rotated`).

## Layout of this book

| Chapter | Contents |
|---|---|
| [The Cuts](./cuts.md) | The nine faces and their feature flags. |
| [Layering](./layering.md) | Drawing Shade, Inline and Outline over Regular for multi-color signage. |
| [Vertical Signage](./rotated.md) | The `BungeeRotated` family for edge-running text. |
| [Ornaments](./ornaments.md) | `BannerShape` caps and `BlockShape` pieces - the glyph inventory. |
| [Banners](./banners.md) | The `Banner` helper framing text between matching caps. |
