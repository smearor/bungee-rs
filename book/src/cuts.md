# The Cuts

Nine TrueType fonts ship in `assets/`, split into two families -
each cut is an `EmbeddedFont` constant behind a feature flag of
the same name, so binaries only embed what they use.

## `Bungee` - the horizontal cuts

| Feature | Constant | File | Purpose |
|---|---|---|---|
| `regular` | `BUNGEE_REGULAR` | `Bungee-Regular.ttf` | The solid display face - the base every other layer decorates. |
| `inline` | `BUNGEE_INLINE` | `BungeeInline-Regular.ttf` | Inner stroke - standalone it reads as a neon tube, layered over Regular it inserts a contrasting vein. |
| `shade` | `BUNGEE_SHADE` | `BungeeShade-Regular.ttf` | 3-D extrusion face - offset beneath Regular it paints the cast shadow. |
| `outline` | `BUNGEE_OUTLINE` | `BungeeOutline-Regular.ttf` | Perimeter contour - layered behind Regular it adds a halo. |
| `hairline` | `BUNGEE_HAIRLINE` | `BungeeHairline-Regular.ttf` | The thinnest cut - sub-labels and quiet signage. |

<figure class="diagram">
  <img src="img/cuts.svg" alt="BUNGEE set in Regular (solid yellow), Inline (blue inner stroke), Shade (pink 3-D face), Outline (green contour) and Hairline (thin gray)">
  <figcaption>the five horizontal cuts, same word, same metrics</figcaption>
</figure>

## `BungeeRotated` - the pre-rotated cuts

| Feature | Constant | File |
|---|---|---|
| `rotated-regular` | `BUNGEE_ROTATED_REGULAR` | `BungeeRotated-Regular.ttf` |
| `rotated-inline` | `BUNGEE_ROTATED_INLINE` | `BungeeRotatedInline-Regular.ttf` |
| `rotated-shade` | `BUNGEE_ROTATED_SHADE` | `BungeeRotatedShade-Regular.ttf` |
| `rotated-outline` | `BUNGEE_ROTATED_OUTLINE` | `BungeeRotatedOutline-Regular.ttf` |

Same layerable design space as the horizontal family, minus a
hairline (upstream ships none). Letters are stored rotated 90
degrees so a horizontal text run, rotated as a block, reads
vertically - see [Vertical Signage](./rotated.md).

## Sets and feature aggregates

| Feature | Constant | Contents |
|---|---|---|
| `all` | `BUNGEE` | All nine cuts. |
| `rotated` | `BUNGEE_ROTATED` | The four rotated cuts only. |

## Font family names

When selecting a face through fontconfig or the cairo "toy" text
API, the family names are `Bungee` and `Bungee Rotated` - the cut
travels in the *style*, so `select_font_face("Bungee", ...)` alone
cannot distinguish them: Bungee encodes the cut in the file name
and in OpenType layers, not in font weights. Choose cuts by
installing only the ones a scene needs, or by resolving the face
through fontconfig's fullname (e.g. `Bungee Inline`).
