//! The banner cap glyph built into every Bungee font.

/// A banner cap shape - `begin`/`end` frame a background layer
/// into a continuous sign banner hugging the lettering.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum BannerShape {
    /// Circle cap - `◖`/`◗`.
    Circle,
    /// Arrow cap - `U+E15A`/`➡`.
    Arrow,
    /// Big art-deco cap - `U+E165`/`U+E166`.
    DecoBig,
    /// Small art-deco cap - `U+E169`/`U+E16A`.
    Deco,
    /// Crown cap - `U+E16D`/`U+E16E`.
    Crown,
    /// Square cap - `U+E171`/`U+E172`.
    Square,
    /// Rounded cap - `U+E175`/`U+E176`.
    Rounded,
    /// Swallowtail pennant cap - `U+E185`/`U+E186`.
    Swallowtail,
}

impl BannerShape {
    /// The leading cap glyph.
    pub const fn begin(&self) -> char {
        match self {
            Self::Circle => '\u{25D6}',
            Self::Arrow => '\u{E15A}',
            Self::DecoBig => '\u{E165}',
            Self::Deco => '\u{E169}',
            Self::Crown => '\u{E16D}',
            Self::Square => '\u{E171}',
            Self::Rounded => '\u{E175}',
            Self::Swallowtail => '\u{E185}',
        }
    }

    /// The trailing cap glyph.
    pub const fn end(&self) -> char {
        match self {
            Self::Circle => '\u{25D7}',
            Self::Arrow => '\u{27A1}',
            Self::DecoBig => '\u{E166}',
            Self::Deco => '\u{E16A}',
            Self::Crown => '\u{E16E}',
            Self::Square => '\u{E172}',
            Self::Rounded => '\u{E176}',
            Self::Swallowtail => '\u{E186}',
        }
    }
}
