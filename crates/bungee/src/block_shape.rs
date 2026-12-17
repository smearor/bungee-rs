//! The standalone block shape glyph built into every Bungee font.

/// A block shape - standalone signage pieces meant to sit behind
/// lettering (badges, shields, direction markers).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum BlockShape {
    /// `⬛` - square block.
    Square,
    /// `⬤` - circle block.
    Circle,
    /// `U+E15D` - shield badge.
    Shield,
    /// `U+E15E` - rounded box.
    BoxRounded,
    /// `U+E160` - parallelogram slanting left.
    SlantLeft,
    /// `U+E15F` - parallelogram slanting right.
    SlantRight,
    /// `U+E184` - chevron pointing left.
    ChevronLeft,
    /// `U+E181` - chevron pointing right.
    ChevronRight,
    /// `U+E182` - chevron pointing up.
    ChevronUp,
    /// `U+E183` - chevron pointing down.
    ChevronDown,
}

impl BlockShape {
    /// The shape glyph.
    pub const fn glyph(&self) -> char {
        match self {
            Self::Square => '\u{2B1B}',
            Self::Circle => '\u{2B24}',
            Self::Shield => '\u{E15D}',
            Self::BoxRounded => '\u{E15E}',
            Self::SlantLeft => '\u{E160}',
            Self::SlantRight => '\u{E15F}',
            Self::ChevronLeft => '\u{E184}',
            Self::ChevronRight => '\u{E181}',
            Self::ChevronUp => '\u{E182}',
            Self::ChevronDown => '\u{E183}',
        }
    }
}
