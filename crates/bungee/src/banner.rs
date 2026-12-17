//! `text` framed by matching banner caps.

use crate::BannerShape;
use std::fmt;

/// `text` wrapped in matching banner caps - render the result on
/// the background layer, then the lettering on top: the caps hug
/// it into a continuous sign banner.
pub struct Banner(String);

impl Banner {
    /// Wraps `text` between the `begin`/`end` caps - pick the same
    /// [`BannerShape`] twice for matching ends, mix for arrows
    /// pointing one way.
    pub fn new(text: impl AsRef<str>, begin: BannerShape, end: BannerShape) -> Self {
        Self(format!("{}{}{}", begin.begin(), text.as_ref(), end.end()))
    }

    /// The banner string: begin cap + text + end cap.
    pub fn as_str(&self) -> &str {
        &self.0
    }
}

impl fmt::Display for Banner {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.0)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn banner_wraps_text_with_caps() {
        let banner = Banner::new("LAUNDRY", BannerShape::Rounded, BannerShape::Rounded);
        assert_eq!(banner.as_str(), "\u{E175}LAUNDRY\u{E176}");
    }
}
