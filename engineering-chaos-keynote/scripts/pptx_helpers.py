"""Reusable helpers for building the cinematic keynote in python-pptx."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
import copy
from lxml import etree
from PIL import Image

# ---------------------------------------------------------------- geometry --
PXW, PXH = 1920, 1080
DPI = 144.0  # 1920/13.333in


def px(v):
    return Emu(int(round(v * 914400 / DPI)))


SLIDE_W = px(PXW)
SLIDE_H = px(PXH)

# ------------------------------------------------------------------ colors --
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0xEE, 0xF2, 0xF7)
DIM = RGBColor(0xAA, 0xB4, 0xC4)
CYAN = RGBColor(0x00, 0xD4, 0xFF)
AMBER = RGBColor(0xFF, 0xB0, 0x00)
GREEN = RGBColor(0x7C, 0xFF, 0x6B)
RED = RGBColor(0xFF, 0x5F, 0x6D)
BLACK = RGBColor(0x03, 0x05, 0x0A)
GLASS_BORDER = RGBColor(0xFF, 0xFF, 0xFF)

TITLE_FONT = "Poppins"
BODY_FONT = "Inter"
MONO_FONT = "Consolas"

ICON_DIR = "assets/icons_png"
IMG_DIR = "assets/img"
MEME_DIR = "assets/memes"


# ---------------------------------------------------------------- internals -
def _set_alpha(fill_or_line_elm_solidfill, alpha_pct):
    """alpha_pct: 0-100 (100 = fully opaque)."""
    srgbClr = fill_or_line_elm_solidfill.find(qn('a:srgbClr'))
    if srgbClr is None:
        return
    for tag in ('a:alpha',):
        existing = srgbClr.find(qn(tag))
        if existing is not None:
            srgbClr.remove(existing)
    alpha = etree.SubElement(srgbClr, qn('a:alpha'))
    alpha.set('val', str(int(alpha_pct * 1000)))


def set_fill_alpha(shape, alpha_pct):
    shape.fill.solid()
    solidFill = shape.fill._xPr.find(qn('a:solidFill'))
    _set_alpha(solidFill, alpha_pct)


def set_line_alpha(shape, alpha_pct):
    solidFill = shape.line._get_or_add_ln().find(qn('a:solidFill'))
    if solidFill is not None:
        _set_alpha(solidFill, alpha_pct)


def no_shadow(shape):
    shape.shadow.inherit = False


def soft_shadow(shape, blur_px=40, dist_px=18, alpha_pct=55, direction=5400000):
    """Add a soft drop shadow via raw XML (outerShdw)."""
    sp = shape._element
    spPr = sp.find(qn('p:spPr')) if sp.find(qn('p:spPr')) is not None else sp.find(qn('a:spPr'))
    if spPr is None:
        return
    existing = spPr.find(qn('a:effectLst'))
    if existing is not None:
        spPr.remove(existing)
    effectLst = etree.SubElement(spPr, qn('a:effectLst'))
    shdw = etree.SubElement(effectLst, qn('a:outerShdw'))
    shdw.set('blurRad', str(int(blur_px * 914400 / DPI)))
    shdw.set('dist', str(int(dist_px * 914400 / DPI)))
    shdw.set('dir', str(direction))
    shdw.set('rotWithShape', '0')
    clr = etree.SubElement(shdw, qn('a:srgbClr'))
    clr.set('val', '000000')
    a = etree.SubElement(clr, qn('a:alpha'))
    a.set('val', str(int(alpha_pct * 1000)))


def add_cover_picture(slide, image_path, x, y, w, h):
    """Add a picture that fills the x/y/w/h box with CSS object-fit:cover semantics."""
    with Image.open(image_path) as im:
        iw, ih = im.size
    target_ratio = w / h
    img_ratio = iw / ih
    pic = slide.shapes.add_picture(image_path, px(x), px(y), width=px(w), height=px(h))
    if img_ratio > target_ratio:
        crop = (1 - target_ratio / img_ratio) / 2
        pic.crop_left = crop
        pic.crop_right = crop
    elif img_ratio < target_ratio:
        crop = (1 - img_ratio / target_ratio) / 2
        pic.crop_top = crop
        pic.crop_bottom = crop
    return pic


def add_background(slide, image_path):
    pic = add_cover_picture(slide, image_path, 0, 0, PXW, PXH)
    slide.shapes._spTree.remove(pic._element)
    slide.shapes._spTree.insert(2, pic._element)
    return pic


def add_rect(slide, x, y, w, h, radius=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, px(x), px(y), px(w), px(h))
    shape.line.fill.background()
    no_shadow(shape)
    if radius:
        try:
            shape.adjustments[0] = radius
        except Exception:
            pass
    return shape


def add_gradient_scrim(slide, stops, angle=90):
    """stops: list of (position_0_1, alpha_pct). Black gradient overlay."""
    rect = add_rect(slide, 0, 0, PXW, PXH)
    rect.fill.gradient()
    gs_list = rect.fill.gradient_stops
    # python-pptx exposes a fixed 2-stop gradient by default; rebuild via XML for N stops
    gradFill = rect.fill._xPr.find(qn('a:gradFill'))
    gsLst = gradFill.find(qn('a:gsLst'))
    for child in list(gsLst):
        gsLst.remove(child)
    for pos, alpha in stops:
        gs = etree.SubElement(gsLst, qn('a:gs'))
        gs.set('pos', str(int(pos * 100000)))
        clr = etree.SubElement(gs, qn('a:srgbClr'))
        clr.set('val', '000000')
        a = etree.SubElement(clr, qn('a:alpha'))
        a.set('val', str(int(alpha * 1000)))
    lin = gradFill.find(qn('a:lin'))
    if lin is None:
        lin = etree.SubElement(gradFill, qn('a:lin'))
    lin.set('ang', str(int(angle * 60000)))
    lin.set('scaled', '1')
    return rect


def add_textbox(slide, x, y, w, h, text, size=18, color=WHITE, bold=False,
                 italic=False, font=BODY_FONT, align=PP_ALIGN.LEFT,
                 anchor=MSO_ANCHOR.TOP, spacing=None, line_spacing=1.0,
                 letter_spacing=None, wrap=True):
    tb = slide.shapes.add_textbox(px(x), px(y), px(w), px(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        run = p.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.name = font
        run.font.color.rgb = color
    return tb


def add_rich_textbox(slide, x, y, w, h, runs_per_line, align=PP_ALIGN.LEFT,
                      anchor=MSO_ANCHOR.TOP, line_spacing=1.0, wrap=True):
    """runs_per_line: list of lines, each a list of dicts:
       {text, size, color, bold, font, italic}"""
    tb = slide.shapes.add_textbox(px(x), px(y), px(w), px(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    for i, line in enumerate(runs_per_line):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        for spec in line:
            run = p.add_run()
            run.text = spec.get('text', '')
            run.font.size = Pt(spec.get('size', 18))
            run.font.bold = spec.get('bold', False)
            run.font.italic = spec.get('italic', False)
            run.font.name = spec.get('font', BODY_FONT)
            run.font.color.rgb = spec.get('color', WHITE)
    return tb


def add_icon(slide, name, x, y, size, color='white'):
    path = f"{ICON_DIR}/{name}-{color}.png"
    return slide.shapes.add_picture(path, px(x), px(y), width=px(size), height=px(size))


def add_glass_card(slide, x, y, w, h, radius=0.10, fill_alpha=14, border_color=None,
                    border_alpha=25):
    card = add_rect(slide, x, y, w, h, radius=radius)
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    solidFill = card.fill._xPr.find(qn('a:solidFill'))
    _set_alpha(solidFill, fill_alpha)
    card.line.color.rgb = border_color or WHITE
    card.line.width = Pt(1)
    ln_solidFill = card.line._get_or_add_ln().find(qn('a:solidFill'))
    if ln_solidFill is None:
        card.line.fill.solid()
        card.line.color.rgb = border_color or WHITE
        ln_solidFill = card.line._get_or_add_ln().find(qn('a:solidFill'))
    _set_alpha(ln_solidFill, border_alpha)
    soft_shadow(card, blur_px=50, dist_px=14, alpha_pct=45)
    return card


def add_pill(slide, text, x, y, w, h, size=13, dot_color=None):
    pill = add_glass_card(slide, x, y, w, h, radius=0.5, fill_alpha=10, border_alpha=22)
    tx = x + (18 if not dot_color else 30)
    add_textbox(slide, tx, y, w - (tx - x) - 10, h, text, size=size, color=WHITE,
                bold=True, font=MONO_FONT, anchor=MSO_ANCHOR.MIDDLE)
    if dot_color:
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, px(x + 14), px(y + h / 2 - 4), px(8), px(8))
        dot.line.fill.background()
        dot.fill.solid()
        dot.fill.fore_color.rgb = dot_color
        no_shadow(dot)
    return pill


def add_meme(slide, image_path, caption, x, y, w=280, rotation=-3, caption_h=124):
    pad = 12
    img_h = w * 0.50
    frame_h = pad * 2 + img_h + caption_h
    frame = add_rect(slide, x, y, w, frame_h, radius=0.10)
    frame.fill.solid()
    frame.fill.fore_color.rgb = RGBColor(0xFA, 0xFA, 0xFA)
    frame.line.fill.background()
    frame.rotation = rotation
    soft_shadow(frame, blur_px=60, dist_px=22, alpha_pct=60)

    pic = add_cover_picture(slide, image_path, x + pad, y + pad, w - pad * 2, img_h)
    pic.rotation = rotation

    cap = add_textbox(slide, x + pad, y + pad + img_h + 8, w - pad * 2, caption_h - 8,
                       caption, size=10.5, color=RGBColor(0x11, 0x11, 0x11), bold=True,
                       font=MONO_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP, line_spacing=1.15)
    cap.rotation = rotation
    return frame


def add_stat(slide, x, y, number, label, size=48, color=CYAN, label_size=13):
    # font-size is in points; at 144dpi, 1pt == 2px, so leave headroom for line-height (~1.25x)
    number_h = size * 2 * 1.25
    add_textbox(slide, x, y, 260, number_h, number, size=size, color=color, bold=True, font=TITLE_FONT)
    add_textbox(slide, x, y + number_h + 4, 260, 24, label.upper(), size=label_size, color=DIM,
                bold=True, font=MONO_FONT)


def add_kicker(slide, text, x, y, color=CYAN):
    line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(x), px(y + 10), px(x + 26), px(y + 10))
    line.line.color.rgb = color
    line.line.width = Pt(2)
    add_textbox(slide, x + 38, y, 700, 26, text.upper(), size=14, color=color, bold=True, font=MONO_FONT)


def add_footer_index(slide, idx, total):
    add_textbox(slide, PXW - 160, PXH - 56, 130, 24, f"{idx:02d} / {total:02d}", size=12,
                color=DIM, font=MONO_FONT, align=PP_ALIGN.RIGHT)


def new_slide(prs):
    blank = prs.slide_layouts[6]
    return prs.slides.add_slide(blank)
