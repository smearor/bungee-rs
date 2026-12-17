# Development

Standard Smearor crate conventions: Rust edition 2024, one type
per file, rustdoc on every public item, inline `#[cfg(test)]`
tests, `max_width = 160` rustfmt settings.

## Verify

```bash
cargo check --workspace
cargo clippy --workspace --all-targets
cargo test --workspace
cargo fmt --all          # .rustfmt.toml uses unstable opts (nightly warns)
```

Build the book:

```bash
cd book
mdbook build             # output lands in book/book/
mdbook serve             # http://localhost:3000
```

## Regenerating the figures

Every SVG under `src/img/` is generated from the shipped glyph
outlines - the figures show the font as it actually renders.
Regenerate them after touching fonts or layout:

```bash
cd book
python3 generate_figures.py   # needs: fontTools
```

`generate_figures.py` loads the TTFs from `crates/bungee/assets`,
traces glyph outlines through fontTools' `SVGPathPen`, and
composes the figures (cuts specimen, layering demos, rotated sign,
banner anatomy, both ornament galleries) on the Smearor dark
palette. Adding a figure means adding a builder function and an
entry in `FIGURES`.
