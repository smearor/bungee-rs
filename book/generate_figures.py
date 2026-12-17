#!/usr/bin/env python3
"""Regenerates the SVG figures in src/img from the shipped TTFs.

Real glyph outlines via fontTools - the figures show the font as
it renders, not stylized approximations. Run from the book dir:

    python3 generate_figures.py
"""
import pathlib

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ASSETS = pathlib.Path(__file__).parent.parent / 'crates' / 'bungee' / 'assets'
OUT = pathlib.Path(__file__).parent / 'src' / 'img'

BG = '#05070b'      # sm-bg
SURFACE = '#10151f' # sm-surface
LINE = '#222b3b'    # sm-line
TEXT2 = '#9aa7bd'   # sm-text-2
YELLOW = '#f5b700'  # selective-yellow
BLUE = '#00a1e4'    # celestial-blue
PINK = '#dc0073'    # mexican-pink
GREEN = '#04e762'   # malachite

_cache = {}


def face(name):
    """(glyph_set, cmap, hmtx, upm) for an asset font."""
    if name not in _cache:
        font = TTFont(ASSETS / name)
        _cache[name] = (font.getGlyphSet(), font.getBestCmap(), font['hmtx'], font['head'].unitsPerEm)
    return _cache[name]


def glyph_path(font, cp):
    """SVG path data (y-flipped) + advance for a codepoint."""
    gs, cmap, hmtx, _ = face(font)
    gname = cmap[cp]
    pen = SVGPathPen(gs)
    tp = TransformPen(pen, (1, 0, 0, -1, 0, 0))
    gs[gname].draw(tp)
    return pen.getCommands(), hmtx[gname][0]


def advance(font, ch):
    gs, cmap, hmtx, _ = face(font)
    return hmtx[cmap[ord(ch)]][0]


def render_cps(font, cps, fills, x, y, scale, letter_spacing=0):
    """Render a list of codepoints as a horizontal run; `fills` is a
    single color or a per-glyph list. Returns (svg_fragments, width_px)."""
    if isinstance(fills, str):
        fills = [fills] * len(cps)
    parts, cx = [], x
    for cp, f in zip(cps, fills):
        d, adv = glyph_path(font, cp)
        parts.append(f'<path d="{d}" transform="translate({cx:.1f},{y:.1f}) scale({scale})" fill="{f}"/>')
        cx += (adv + letter_spacing) * scale
    return ''.join(parts), cx - x


def render_run(font, text, x, y, scale, fill, letter_spacing=0):
    """Render `text` as a horizontal run in one color."""
    return render_cps(font, [ord(c) for c in text], fill, x, y, scale, letter_spacing)


def run_width(font, text, scale):
    """Advance width of `text` in px at `scale`."""
    return sum(glyph_path(font, ord(c))[1] for c in text) * scale


def vertical_sign(font, word, scale, fill):
    """A rotated-font run wrapped in a rotate(90) group - reads
    top-to-bottom like a storefront column. Returns (frag, h_px)."""
    frags, w = render_run(font, word, 0, 0, scale, fill)
    return (f'<g transform="rotate(90)">{frags}</g>', w)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'font-family="\'Metropolis\',\'Roboto\',sans-serif">\n'
            f'  <rect x="0" y="0" width="{w}" height="{h}" rx="10" fill="{BG}"/>\n{body}</svg>\n')


def label(x, y, text, anchor='start', size=15, fill=TEXT2):
    return f'  <text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{text}</text>\n'


# ---------------------------------------------------------------- cuts.svg
def cuts():
    fonts = [('Bungee-Regular.ttf', 'Regular', YELLOW),
             ('BungeeInline-Regular.ttf', 'Inline', BLUE),
             ('BungeeShade-Regular.ttf', 'Shade', PINK),
             ('BungeeOutline-Regular.ttf', 'Outline', GREEN),
             ('BungeeHairline-Regular.ttf', 'Hairline', TEXT2)]
    body, y = '', 118
    scale = 0.11
    for fname, lname, color in fonts:
        frags, _w = render_run(fname, 'BUNGEE', 120, y, scale, color)
        body += frags + label(40, y - 30, lname, size=14)
        y += 118
    return svg(760, y - 40, body)


# ---------------------------------------------------------------- layers.svg
def layers():
    body = ''
    scale = 0.13
    word = 'SIGNS'
    _, cmap, _, _ = face('Bungee-Regular.ttf')
    total = sum(glyph_path('Bungee-Regular.ttf', ord(c))[1] for c in word) * scale
    x = (1060 - total) / 2
    rows = [
        (160, 'Regular alone', [  # the flat face
            ('Bungee-Regular.ttf', 0, 0, TEXT2)]),
        (380, 'Shade + Regular (offset)', [  # the classic drop stack
            ('BungeeShade-Regular.ttf', 16, 16, PINK),
            ('Bungee-Regular.ttf', 0, 0, YELLOW)]),
        (600, 'Regular + Inline (same origin)', [  # neon-tube stack
            ('Bungee-Regular.ttf', 0, 0, YELLOW),
            ('BungeeInline-Regular.ttf', 0, 0, BLUE)]),
    ]
    for baseline, caption, passes in rows:
        body += label(80, baseline - 100, caption, size=15)
        for fname, dx, dy, color in passes:
            frags, _w = render_run(fname, word, x + dx, baseline + dy, scale, color)
            body += frags
    return svg(1060, 700, body)


# ---------------------------------------------------------------- rotated.svg
def rotated():
    """Vertical sign: lay BungeeRotated glyphs out horizontally,
    rotate the run 90 deg so it reads top-down."""
    font = 'BungeeRotated-Regular.ttf'
    word = 'ARCADE'
    scale = 0.13
    x, y = 0, 0
    parts, cx = [], 0.0
    for ch in word:
        d, adv = glyph_path(font, ord(ch))
        parts.append(f'<path d="{d}" transform="translate({cx:.1f},0) scale({scale})" fill="{YELLOW}"/>')
        cx += adv * scale
    total = cx
    # rotate run 90deg clockwise (screen coords): +X -> +Y, so it reads downward.
    body = f'  <g transform="translate(70,60) rotate(90)">{"".join(parts)}</g>\n'
    body += label(150, 70, 'BungeeRotated:', size=15)
    body += label(150, 95, 'type horizontally,', size=15)
    body += label(150, 120, 'rotate the run 90\u00b0', size=15)
    return svg(320, int(total) + 120, body)


# ---------------------------------------------------------------- banner-anatomy.svg
def banner():
    font = 'Bungee-Regular.ttf'
    scale = 0.16
    text, begin, end = 'LIQUOR', 0xE185, 0xE186
    cps = [begin] + [ord(c) for c in text] + [end]
    parts, cx = [], 60.0
    baseline = 190
    for i, cp in enumerate(cps):
        d, adv = glyph_path(font, cp)
        f = PINK if i in (0, len(cps) - 1) else YELLOW
        parts.append(f'<path d="{d}" transform="translate({cx:.1f},{baseline}) scale({scale})" fill="{f}"/>')
        cx += adv * scale
    body = ''.join(parts)
    # braces marking caps vs text
    body += label(60, 250, 'begin cap', size=14, fill=PINK)
    body += label(cx - 60, 250, 'end cap', size=14, anchor='end', fill=PINK)
    body += label(cx / 2, 250, 'lettering', size=14, anchor='middle', fill=YELLOW)
    body += label(60, 60, 'one string: begin cap + lettering + end cap', size=15)
    return svg(int(cx) + 60, 300, body)


# ---------------------------------------------------------------- shape galleries
def gallery(title_font, items, cell_w, cell_h, cols, glyph_scale, pad_top=70, caption_map=None):
    """items: list of (cp_or_pair, caption). Renders begin/end pairs
    or single glyphs into a labelled grid."""
    n = len(items)
    rows = (n + cols - 1) // cols
    w, h = cols * cell_w + 80, rows * cell_h + pad_top + 40
    body = ''
    for i, (cps, caption) in enumerate(items):
        col, row = i % cols, i // cols
        cx = 40 + col * cell_w + cell_w / 2
        cy = pad_top + row * cell_h + cell_h / 2 + 10
        total_adv = sum(glyph_path(title_font, cp)[1] for cp in cps)
        gap = total_adv * 0.15
        x = cx - (total_adv + gap) * glyph_scale / 2
        for cp in cps:
            d, adv = glyph_path(title_font, cp)
            body += (f'<path d="{d}" transform="translate({x:.1f},{cy:.1f}) '
                     f'scale({glyph_scale})" fill="{YELLOW}"/>')
            x += (adv + total_adv * 0.15) * glyph_scale
        body += label(cx, pad_top + row * cell_h + cell_h - 12, caption, anchor='middle', size=13)
    return svg(w, h, body)


def banner_gallery():
    shapes = [(0x25D6, 0x25D7, 'Circle'), (0xE15A, 0x27A1, 'Arrow'),
              (0xE165, 0xE166, 'DecoBig'), (0xE169, 0xE16A, 'Deco'),
              (0xE16D, 0xE16E, 'Crown'), (0xE171, 0xE172, 'Square'),
              (0xE175, 0xE176, 'Rounded'), (0xE185, 0xE186, 'Swallowtail')]
    items = [(pair, name) for (b, e, name) in shapes for pair in [(b, e)]]
    return gallery('Bungee-Regular.ttf', items, cell_w=300, cell_h=170, cols=4, glyph_scale=0.095)


def block_gallery():
    shapes = [(0x2B1B, 'Square'), (0x2B24, 'Circle'), (0xE15D, 'Shield'),
              (0xE15E, 'BoxRounded'), (0xE160, 'SlantLeft'), (0xE15F, 'SlantRight'),
              (0xE184, 'ChevronLeft'), (0xE181, 'ChevronRight'),
              (0xE182, 'ChevronUp'), (0xE183, 'ChevronDown')]
    items = [((cp,), name) for cp, name in shapes]
    return gallery('Bungee-Regular.ttf', items, cell_w=240, cell_h=200, cols=5, glyph_scale=0.12)


# ------------------------------------------------------------ ex-vertical.svg
def ex_vertical():
    """A storefront strip: vertical signs down a shared wall, like
    the djr.com tester examples (laundromat, motel, liquor, pizza)."""
    font = 'BungeeRotated-Regular.ttf'
    scale = 0.115
    signs = [('LAUNDRY', YELLOW), ('MOTEL', BLUE), ('LIQUOR', PINK), ('PIZZA', GREEN)]
    pad, col_w = 30, 130
    heights = [run_width(font, w, scale) for w, _ in signs]
    wall_h = int(max(heights)) + 2 * pad
    body = f'  <rect x="30" y="40" width="{len(signs) * col_w}" height="{wall_h}" rx="6" fill="{SURFACE}"/>\n'
    for i, ((word, color), h) in enumerate(zip(signs, heights)):
        x = 30 + i * col_w + col_w // 2
        # center each sign on its column; rotate(90) sends +X to +Y
        frag, _ = vertical_sign(font, word, scale, color)
        body += f'  <g transform="translate({x},{40 + pad + (max(heights) - h) / 2:.0f})">{frag}</g>\n'
    body += label(40, wall_h + 80, 'storefront columns - every edge of the desk can carry a sign', size=15)
    return svg(len(signs) * col_w + 60, wall_h + 130, body)


# ------------------------------------------------------------ ex-chromatic.svg
def ex_chromatic():
    """One word per recipe - the color themes of the djr.com tester,
    redrawn in the Smearor palette."""
    rows = [
        ('COCKTAILS', [('BungeeShade-Regular.ttf', 18, 18, PINK),
                       ('Bungee-Regular.ttf', 0, 0, YELLOW)], 'shade + regular'),
        ('HARDWARE', [('BungeeOutline-Regular.ttf', 0, 0, BLUE),
                      ('Bungee-Regular.ttf', 0, 0, TEXT2)], 'outline + regular'),
        ('PIZZA', [('BungeeShade-Regular.ttf', 18, 18, GREEN),
                   ('Bungee-Regular.ttf', 0, 0, YELLOW),
                   ('BungeeInline-Regular.ttf', 0, 0, BLUE)], 'shade + regular + inline'),
        ('MOTEL', [('BungeeOutline-Regular.ttf', 0, 0, YELLOW),
                   ('Bungee-Regular.ttf', 0, 0, PINK)], 'outline + regular'),
    ]
    scale, y = 0.135, 160
    body = ''
    for word, passes, caption in rows:
        x = 60
        for fname, dx, dy, color in passes:
            frags, _ = render_run(fname, word, x + dx, y + dy, scale, color)
            body += frags
        w = run_width('Bungee-Regular.ttf', word, scale)
        body += label(60 + w + 60, y + 6, caption, size=15)
        y += 175
    return svg(1100, y - 30, body)


# ------------------------------------------------------------- ex-banners.svg
def ex_banners():
    """Banner vocabulary: same body ink, different cap pairs and
    accent inks - the one-string idiom."""
    font = 'Bungee-Regular.ttf'
    rows = [('PARKING', 0xE185, 0xE186, PINK),      # swallowtail
            ('VACANCY', 0xE175, 0xE176, GREEN),      # rounded
            ('BARBER', 0xE169, 0xE16A, BLUE),        # deco
            ('LIQUOR', 0xE171, 0x27A1, YELLOW)]      # square -> arrow one-way
    scale, y = 0.14, 150
    body = ''
    for word, begin, end, accent in rows:
        cps = [begin] + [ord(c) for c in word] + [end]
        fills = [accent] + [YELLOW if accent != YELLOW else TEXT2] * len(word) + [accent]
        frags, w = render_cps(font, cps, fills, 60, y, scale)
        body += frags
        y += 165
    return svg(1000, y - 20, body)


FIGURES = {'cuts.svg': cuts, 'layers.svg': layers, 'rotated.svg': rotated,
           'banner-anatomy.svg': banner, 'banner-shapes.svg': banner_gallery,
           'block-shapes.svg': block_gallery,
           'ex-vertical.svg': ex_vertical, 'ex-chromatic.svg': ex_chromatic,
           'ex-banners.svg': ex_banners}

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for fname, fn in FIGURES.items():
        (OUT / fname).write_text(fn())
        print('wrote', fname)
