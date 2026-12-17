# Layering

The chromatic part of the family: `Regular`, `Shade`, `Inline` and
`Outline` share the same metrics, so drawing the same string in
several cuts at the same origin (or a deliberately offset origin)
produces multi-color signage from ordinary text runs - no bitmap
assets, no paths, just `show_text` a few times.

<figure class="diagram">
  <img src="img/layers.svg" alt="SIGNS three ways: flat gray Regular alone; a yellow Regular with a pink Shade offset down-right; yellow Regular with a blue Inline vein drawn on top">
  <figcaption>flat vs. offset shade vs. same-origin inline</figcaption>
</figure>

## Recipes

| Look | Passes |
|---|---|
| Flat sign | `Regular` |
| Cast shadow | `Shade` offset down-right, then `Regular` on top |
| Neon tube | `Regular`, then `Inline` at the same origin |
| Halo | `Outline` behind `Regular`, same origin |
| Full chromatic | `Shade` (offset) + `Outline` + `Regular` + `Inline` |

The offset for `Shade` is a taste parameter - on the order of a
few percent of the font size, down and to the right matches the
cut's own extrusion direction.

## cairo sketch

```rust
// three passes, three inks
for (face, dx, dy, color) in [
    (shade_face, 0.06 * size, 0.06 * size, pink),
    (regular_face, 0.0, 0.0, yellow),
    (inline_face, 0.0, 0.0, blue),
] {
    ctx.save()?;
    ctx.select_font_face(face, FontSlant::Normal, FontWeight::Normal);
    ctx.translate(dx, dy);
    ctx.set_source_color(color);
    ctx.move_to(x, y);
    ctx.show_text("SIGNS")?;
    ctx.restore()?;
}
```

Install exactly the cuts a scene paints - pulling `regular +
shade + inline` yields the full two-color sign look in roughly
350 KiB of embedded fonts.

## The dedicated `Layers` family

Upstream also ships `Bungee_Layers` - four additional cuts whose
glyphs are *only* the decorative parts (the shade piece without
the face, the inline vein without the body). Those compose the
same looks with tighter bounding boxes and are the production
choice when every layer carries its own color. They are not
packaged here yet - the `Bungee` family already stacks well
enough for our use, and the shapes can be added later if a scene
needs the dedicated layer cuts.
