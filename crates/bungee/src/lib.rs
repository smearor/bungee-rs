//! The Bungee typeface, embedded.
//!
//! The five standalone cuts of [Bungee](https://djr.com/bungee) by
//! David Jonathan Ross ship as [`EmbeddedFont`] entries,
//! feature-gated per variant (`regular`, `inline`, `shade`,
//! `outline`, `hairline`) so a binary only carries what it
//! declares - plus `rotated` for the pre-rotated cuts (signage
//! running up the board's edges) and `all` for the whole set. Bungee is a chromatic
//! urban-signage display family celebrating vertical-letter
//! storefront signs; `inline`/`shade`/`outline` layer over
//! `regular` for multi-color signage. The font is licensed under
//! the SIL Open Font License 1.1 (`assets/FONT-LICENSE.txt`),
//! upstream at <https://github.com/djrrb/bungee>.
//!
//! Every Bungee font also ships the ornament set: [`BannerShape`]
//! cap glyphs framing text into a continuous banner ([`Banner`]),
//! and standalone [`BlockShape`] pieces (shields, chevrons, ...)
//! meant to sit behind lettering - all plain glyph codepoints,
//! most in the private-use area.

mod banner;
mod banner_shape;
mod block_shape;

pub use banner::Banner;
pub use banner_shape::BannerShape;
pub use block_shape::BlockShape;
pub use smearor_commons_font::EmbeddedFont;
pub use smearor_commons_font::EmbeddedFonts;

/// `Bungee-Regular.ttf` - the solid fill cut.
#[cfg(feature = "regular")]
pub const BUNGEE_REGULAR: EmbeddedFont = EmbeddedFont {
    name: "Bungee-Regular.ttf",
    bytes: include_bytes!("../assets/Bungee-Regular.ttf"),
};

/// `BungeeInline-Regular.ttf` - the inline stripe cut, layers
/// over `BUNGEE_REGULAR`.
#[cfg(feature = "inline")]
pub const BUNGEE_INLINE: EmbeddedFont = EmbeddedFont {
    name: "BungeeInline-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeInline-Regular.ttf"),
};

/// `BungeeShade-Regular.ttf` - the drop-shade cut, layers behind
/// `BUNGEE_REGULAR`.
#[cfg(feature = "shade")]
pub const BUNGEE_SHADE: EmbeddedFont = EmbeddedFont {
    name: "BungeeShade-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeShade-Regular.ttf"),
};

/// `BungeeOutline-Regular.ttf` - the outline cut, layers over
/// `BUNGEE_REGULAR`.
#[cfg(feature = "outline")]
pub const BUNGEE_OUTLINE: EmbeddedFont = EmbeddedFont {
    name: "BungeeOutline-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeOutline-Regular.ttf"),
};

/// `BungeeHairline-Regular.ttf` - the hairline cut.
#[cfg(feature = "hairline")]
pub const BUNGEE_HAIRLINE: EmbeddedFont = EmbeddedFont {
    name: "BungeeHairline-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeHairline-Regular.ttf"),
};

/// `BungeeRotated-Regular.ttf` - the rotated solid cut.
#[cfg(feature = "rotated-regular")]
pub const BUNGEE_ROTATED_REGULAR: EmbeddedFont = EmbeddedFont {
    name: "BungeeRotated-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeRotated-Regular.ttf"),
};

/// `BungeeRotatedInline-Regular.ttf` - the rotated inline cut.
#[cfg(feature = "rotated-inline")]
pub const BUNGEE_ROTATED_INLINE: EmbeddedFont = EmbeddedFont {
    name: "BungeeRotatedInline-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeRotatedInline-Regular.ttf"),
};

/// `BungeeRotatedShade-Regular.ttf` - the rotated shade cut.
#[cfg(feature = "rotated-shade")]
pub const BUNGEE_ROTATED_SHADE: EmbeddedFont = EmbeddedFont {
    name: "BungeeRotatedShade-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeRotatedShade-Regular.ttf"),
};

/// `BungeeRotatedOutline-Regular.ttf` - the rotated outline cut.
#[cfg(feature = "rotated-outline")]
pub const BUNGEE_ROTATED_OUTLINE: EmbeddedFont = EmbeddedFont {
    name: "BungeeRotatedOutline-Regular.ttf",
    bytes: include_bytes!("../assets/BungeeRotatedOutline-Regular.ttf"),
};

/// The four rotated cuts - install with
/// `BUNGEE_ROTATED.install_app(app)`.
#[cfg(feature = "rotated")]
pub const BUNGEE_ROTATED: EmbeddedFonts = EmbeddedFonts::new(&[BUNGEE_ROTATED_REGULAR, BUNGEE_ROTATED_INLINE, BUNGEE_ROTATED_SHADE, BUNGEE_ROTATED_OUTLINE]);

/// All nine cuts - install with `BUNGEE.install_app(app)`.
#[cfg(feature = "all")]
pub const BUNGEE: EmbeddedFonts = EmbeddedFonts::new(&[
    BUNGEE_REGULAR,
    BUNGEE_INLINE,
    BUNGEE_SHADE,
    BUNGEE_OUTLINE,
    BUNGEE_HAIRLINE,
    BUNGEE_ROTATED_REGULAR,
    BUNGEE_ROTATED_INLINE,
    BUNGEE_ROTATED_SHADE,
    BUNGEE_ROTATED_OUTLINE,
]);
