# bungee-rs

[![GitHub](https://img.shields.io/badge/github-smearor%2Fbungee--rs-blue)](https://github.com/smearor/bungee-rs)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Fonts: OFL-1.1](https://img.shields.io/badge/fonts-OFL--1.1-orange)](crates/bungee/assets/FONT-LICENSE.txt)

The [Bungee](https://djr.com/bungee) typeface by David Jonathan Ross as Rust embedded-font constants - a chromatic urban-signage display family celebrating vertical-letter storefront signs.

## Usage

```toml
[dependencies]
bungee = { git = "https://github.com/smearor/bungee-rs", features = ["all"] }
```

```rust
// install all five cuts into fontconfig's per-app font dir
bungee::BUNGEE.install_app("my-app");

// or single cuts into a directory of your choice
bungee::BUNGEE_REGULAR.install(dir);
```

Each cut is an [`EmbeddedFont`](https://github.com/smearor/smearor-commons) constant behind its own feature flag, so the binary only carries the cuts it uses. `BUNGEE` is the [`EmbeddedFonts`] set of all cuts (feature `all`); `BUNGEE_ROTATED` bundles the four rotated cuts (feature `rotated`) - the pre-rotated letterforms for signage running up the edges. The `inline`, `shade` and `outline` cuts are designed to layer over `regular` for multi-color signage.

| Feature | Constant | File |
|---|---|---|
| `regular` | `BUNGEE_REGULAR` | `Bungee-Regular.ttf` |
| `inline` | `BUNGEE_INLINE` | `BungeeInline-Regular.ttf` |
| `shade` | `BUNGEE_SHADE` | `BungeeShade-Regular.ttf` |
| `outline` | `BUNGEE_OUTLINE` | `BungeeOutline-Regular.ttf` |
| `hairline` | `BUNGEE_HAIRLINE` | `BungeeHairline-Regular.ttf` |
| `rotated-regular` | `BUNGEE_ROTATED_REGULAR` | `BungeeRotated-Regular.ttf` |
| `rotated-inline` | `BUNGEE_ROTATED_INLINE` | `BungeeRotatedInline-Regular.ttf` |
| `rotated-shade` | `BUNGEE_ROTATED_SHADE` | `BungeeRotatedShade-Regular.ttf` |
| `rotated-outline` | `BUNGEE_ROTATED_OUTLINE` | `BungeeRotatedOutline-Regular.ttf` |

## Font License

The font files in `crates/bungee/assets/` are licensed under the [SIL Open Font License 1.1](crates/bungee/assets/FONT-LICENSE.txt) Copyright 2023 The Bungee Project Authors.

## Crate License

The crate source is licensed under [MIT](LICENSE).
