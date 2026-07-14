"""
Builds One-Year-of-Engineering-Chaos.pptx — a downloadable PowerPoint mirror
of the Reveal.js keynote living in this folder.

Run from the `engineering-chaos-keynote/` directory:
    python3 scripts/build_pptx.py

Layout note: at our 144 DPI slide (1920x1080 px == 13.333x7.5 in), 1pt of
font size == 2px. All vertical spacing below accounts for that so stacked
text elements don't overlap (line-height approximated as pt*2*1.2).
"""
import os
import sys
import random
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

sys.path.insert(0, os.path.dirname(__file__))
from pptx_helpers import (
    PXW, PXH, SLIDE_W, SLIDE_H, px,
    WHITE, INK, DIM, CYAN, AMBER, GREEN, RED, BLACK,
    TITLE_FONT, BODY_FONT, MONO_FONT, IMG_DIR, MEME_DIR,
    add_background, add_gradient_scrim, add_textbox, add_rich_textbox,
    add_icon, add_glass_card, add_pill, add_meme, add_stat, add_kicker,
    add_footer_index, new_slide, add_rect, no_shadow, soft_shadow,
)

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TOTAL_SLIDES = 19
NAME2COLOR = {"cyan": CYAN, "amber": AMBER, "green": GREEN, "red": RED, "white": WHITE}


def lh(pt_size, factor=1.2):
    """Approximate line-height in px for a given point size at 144dpi (1pt=2px)."""
    return pt_size * 2 * factor


prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H


def heavy_scrim(slide):
    add_gradient_scrim(slide, [(0, 78), (0.35, 55), (1, 90)], angle=90)
    add_gradient_scrim(slide, [(0, 92), (0.5, 38), (0.62, 12), (1, 82)], angle=0)


def light_scrim(slide):
    add_gradient_scrim(slide, [(0, 60), (0.35, 40), (1, 78)], angle=90)


def p1_color(v):
    return RED if v >= 6 else (AMBER if v > 0 else GREEN)


def ticket_color(v):
    return RED if v >= 30 else (AMBER if v >= 12 else GREEN)


# ============================================================================
# SLIDE 1 — COVER
# ============================================================================
def build_cover():
    s = new_slide(prs)
    add_background(s, f"{IMG_DIR}/cover-datacenter.jpg")
    heavy_scrim(s)

    add_rich_textbox(s, 84, 88, 1000, 32, [[
        {"text": "●  ", "size": 16, "color": CYAN, "bold": True},
        {"text": "ENGINEERING RETROSPECTIVE   ·   FY 25–26", "size": 15, "color": CYAN,
         "bold": True, "font": MONO_FONT},
    ]])

    y = 140
    add_textbox(s, 84, y, 1500, lh(68), "ONE YEAR OF", size=68, color=WHITE, bold=True, font=TITLE_FONT)
    y += lh(68) + 6
    add_textbox(s, 84, y, 1700, lh(68), "ENGINEERING CHAOS", size=68, color=CYAN, bold=True, font=TITLE_FONT)
    y += lh(68) + 22
    add_textbox(s, 86, y, 900, lh(20), "JULY 2025  →  JULY 2026", size=20, color=DIM, font=MONO_FONT)
    y += lh(20) + 46

    stats = [("245", "TICKETS CLOSED", CYAN), ("37", "P1 FIRE DAYS", RED),
             ("13", "MONTHS SURVIVED", AMBER), ("180K+", "LINES OF CODE", GREEN)]
    for i, (num, label, color) in enumerate(stats):
        add_stat(s, 86 + i * 250, y, num, label, size=54, color=color, label_size=12)

    add_textbox(s, 84, PXH - 84, 700, 30, '"Survived. Somehow."', size=17, color=DIM,
                italic=True, font=MONO_FONT)
    add_footer_index(s, 1, TOTAL_SLIDES)


# ============================================================================
# SLIDE 2 — MASTER SCROLL OF TRUTH
# ============================================================================
def build_dashboard():
    s = new_slide(prs)
    add_background(s, f"{IMG_DIR}/dashboard-chip.jpg")
    heavy_scrim(s)

    add_kicker(s, "The Master Scroll of Truth", 84, 58)
    y = 96
    add_textbox(s, 84, y, 1200, lh(38) * 2 * 1.05 + 10, "One Year. One Dashboard.\nZero Sleep.", size=38,
                color=WHITE, bold=True, font=TITLE_FONT, line_spacing=1.05)
    y += lh(38) * 2 * 1.05 + 40

    cards = [("245", "TICKETS RESOLVED", "cyan", "ticket"), ("37", "P1 DAYS", "red", "siren"),
             ("13", "MONTHS COVERED", "amber", "calendar"), ("13", "FUP REPORTS · EVERY MONTH", "green", "bar-chart-3")]
    cw, ch, gap = 420, 182, 20
    cx0, cy0 = 84, y
    for i, (num, label, cname, icon) in enumerate(cards):
        cx = cx0 + i * (cw + gap)
        add_glass_card(s, cx, cy0, cw, ch, radius=0.14)
        add_icon(s, icon, cx + 24, cy0 + 20, 28, color=cname)
        ny = cy0 + 58
        add_textbox(s, cx + 24, ny, cw - 48, lh(30), num, size=30, color=NAME2COLOR[cname], bold=True, font=TITLE_FONT)
        add_textbox(s, cx + 24, ny + lh(30) + 6, cw - 48, 24, label, size=11.5, color=DIM, bold=True, font=MONO_FONT)

    y = cy0 + ch + 34

    domains = [("PHP Migration", "terminal"), ("Security", "shield"), ("Payments", "credit-card"),
               ("Storage", "hard-drive"), ("Video Infra", "video"), ("Analytics", "activity"),
               ("Architecture", "layers"), ("Databases", "database")]
    dw, dh, dgap, drowgap = 420, 66, 20, 16
    dx0, dy0 = 84, y
    for i, (label, icon) in enumerate(domains):
        col = i % 4
        row = i // 4
        dx = dx0 + col * (dw + dgap)
        dy = dy0 + row * (dh + drowgap)
        add_glass_card(s, dx, dy, dw, dh, radius=0.22, fill_alpha=10)
        add_icon(s, icon, dx + 20, dy + dh / 2 - 12, 24, color='white')
        add_textbox(s, dx + 58, dy, dw - 70, dh, label, size=15, color=WHITE, bold=True,
                    font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE)

    add_rich_textbox(s, 84, PXH - 60, 900, 26, [[
        {"text": "245", "size": 13, "color": WHITE, "bold": True, "font": MONO_FONT},
        {"text": " TICKETS  ·  ", "size": 13, "color": DIM, "font": MONO_FONT},
        {"text": "13", "size": 13, "color": WHITE, "bold": True, "font": MONO_FONT},
        {"text": " MONTHS  ·  ", "size": 13, "color": DIM, "font": MONO_FONT},
        {"text": "1", "size": 13, "color": WHITE, "bold": True, "font": MONO_FONT},
        {"text": " ENGINEERING TEAM", "size": 13, "color": DIM, "font": MONO_FONT},
    ]])
    add_footer_index(s, 2, TOTAL_SLIDES)


# ============================================================================
# SLIDE 3 — TIMELINE
# ============================================================================
TIMELINE = [
    ("JUL\n2025", "🔥", 62, 7), ("AUG\n2025", "🤑", 21, 0), ("SEP\n2025", "💀", 15, 0),
    ("OCT\n2025", "👋", 15, 7), ("NOV\n2025", "🧹", 38, 7), ("DEC\n2025", "🛡️", 24, 0),
    ("JAN\n2026", "🔑", 17, 0), ("FEB\n2026", "🙄", 17, 6), ("MAR\n2026", "⚡", 12, 0),
    ("APR\n2026", "📦", 6, 7), ("MAY\n2026", "✨", 9, 3), ("JUN\n2026", "🐘", 6, 0),
    ("JUL\n2026", "💎", 3, 0),
]


def build_timeline():
    s = new_slide(prs)
    add_background(s, f"{IMG_DIR}/pptx-matrix-bg.jpg")
    light_scrim(s)

    add_kicker(s, "The Roadmap of Chaos", 84, 58, color=GREEN)
    y = 96
    add_textbox(s, 84, y, 1500, lh(34) * 2 * 1.05 + 10, "13 Months. One Contribution Graph\nNobody Asked For.",
                size=34, color=WHITE, bold=True, font=TITLE_FONT, line_spacing=1.05)
    y += lh(34) * 2 * 1.05 + 44

    col_w = (PXW - 168) / 13
    top = y
    dot_cy = top + 62
    for i, (month, emoji, tickets, p1) in enumerate(TIMELINE):
        cx = 84 + i * col_w
        hot = p1 >= 6
        add_textbox(s, cx, top, col_w, 42, emoji, size=24, align=PP_ALIGN.CENTER)
        dot_color = RED if hot else CYAN
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, px(cx + col_w / 2 - 8), px(dot_cy - 8), px(16), px(16))
        dot.fill.solid(); dot.fill.fore_color.rgb = dot_color; dot.line.fill.background(); no_shadow(dot)
        ny = dot_cy + 24
        add_textbox(s, cx, ny, col_w, lh(20), str(tickets), size=20, color=(RED if hot else CYAN),
                    bold=True, font=TITLE_FONT, align=PP_ALIGN.CENTER)
        month_label_y = ny + lh(20) + 8
        add_textbox(s, cx, month_label_y, col_w, lh(10.5) * 2, month, size=10.5, color=DIM, font=MONO_FONT,
                    align=PP_ALIGN.CENTER, line_spacing=1.0)

    line = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(84), px(dot_cy), px(PXW - 84), px(dot_cy))
    line.line.color.rgb = CYAN
    line.line.width = Pt(1.4)

    heat_label_y = month_label_y + lh(10.5) * 2 + 30
    add_textbox(s, 84, heat_label_y, 900, 22, "P1 FIRE-DAY HEATMAP · DARKER RED = MORE PAIN", size=11.5,
                color=DIM, bold=True, font=MONO_FONT)
    hy = heat_label_y + 34
    for i, (month, emoji, tickets, p1) in enumerate(TIMELINE):
        cx = 84 + i * col_w
        cell = add_rect(s, cx, hy, col_w - 10, 34, radius=0.2)
        if p1 == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor(0x22, 0x24, 0x2a)
        elif p1 <= 3:
            cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor(0x8a, 0x63, 0x10)
        elif p1 <= 5:
            cell.fill.solid(); cell.fill.fore_color.rgb = AMBER
        else:
            cell.fill.solid(); cell.fill.fore_color.rgb = RED
        cell.line.fill.background()
        add_textbox(s, cx, hy + 40, col_w - 10, 20, str(p1), size=10.5, color=DIM, font=MONO_FONT,
                    align=PP_ALIGN.CENTER)

    pill_y = hy + 40 + lh(10.5) + 22
    add_pill(s, "Red glow = P1 fire month", 84, pill_y, 300, 42, dot_color=RED)
    add_pill(s, "245 tickets total", 396, pill_y, 220, 42)
    add_pill(s, "37 P1 days total", 628, pill_y, 220, 42)

    add_footer_index(s, 3, TOTAL_SLIDES)


# ============================================================================
# MONTH SLIDES (4-16)
# ============================================================================
MONTHS = [
  dict(idx=1, name="JULY", year="2025", tickets=62, p1=7, vibe="🔥 Help me!",
       bg="jul25-fire.jpg", meme="jul25-thisisfine.jpg",
       meme_cap='"Production said Hello."',
       caption="62 tickets. 7 P1 days. One very tired Slack channel.",
       delivs=[("bar-chart-3","cyan","FUP Data & Bandwidth Reports"),
               ("credit-card","green","PayUmoney Payment Gateway"),
               ("mail","amber","SES Mail Improvements"),
               ("search","cyan","Browser / UA Detection"),
               ("workflow","red","Attendance Queue System"),
               ("users","green","Primary Contact Week")]),
  dict(idx=2, name="AUGUST", year="2025", tickets=21, p1=0, vibe="🤑 Paisa Hi Paisa",
       bg="aug25-money.jpg", meme="aug25-leocheers.jpg",
       meme_cap='"When the dashboard finally makes sense."',
       caption="21 tickets. 0 P1s. Someone finally exhaled.",
       delivs=[("activity","cyan","Learner Analytics — DAU / MAU / WAU"),
               ("database-backup","amber","Historical Data Backfill"),
               ("database","green","New Mongo Collections"),
               ("check-circle","cyan","Certificate Automation"),
               ("download","red","Bunny Video Downloads"),
               ("send","green","SES Demo & Bounce Scripts")]),
  dict(idx=3, name="SEPTEMBER", year="2025", tickets=15, p1=0, vibe="💀 Maut ko Chhu ke...",
       bg="sep25-night.jpg", meme="sep25-hideharold.jpg",
       meme_cap='"2AM deployment. I\'m fine. Everything is fine."',
       caption="15 tickets. One database compact, precisely at 2AM.",
       delivs=[("database","cyan","MongoDB Compact — 16 Sep, 2AM"),
               ("rotate-ccw","amber","Zoho Subscription Sync"),
               ("shield","green","Razorpay Security APIs"),
               ("waves","cyan","Portal Heatmaps"),
               ("layers","red","Craft Migration"),
               ("bar-chart-3","green","FUP Data Reports")]),
  dict(idx=4, name="OCTOBER", year="2025", tickets=15, p1=7, vibe="👋 Tata Bye Bye",
       bg="oct25-storage.jpg", meme="oct25-onedoesnot.jpg",
       meme_cap='"One does not simply archive institutions without a P1 week."',
       caption="15 tickets. 7 P1 days. Goodbye canceled institutions.",
       delivs=[("folder-archive","cyan","Canceled Institution Archive"),
               ("trash-2","amber","Storage Cleanup"),
               ("mail","green","Archive Mail Cron"),
               ("video","cyan","Videocrypt + Vimeo Kickoff"),
               ("file-clock","red","Assessment Migration"),
               ("siren","red","P1 Week")]),
  dict(idx=5, name="NOVEMBER", year="2025", tickets=38, p1=7, vibe="🧹 Clean Sweep",
       bg="nov25-filmreel.jpg", meme="nov25-batmanslap.jpg",
       meme_cap='"Storage: keep the old videos. *SLAP* DELETE THEM."',
       caption="38 tickets. The biggest cleanup of the entire year.",
       delivs=[("trash-2","cyan","Deletion Pipelines"),
               ("video","amber","Vimeo + Videocrypt Cleanup"),
               ("gauge","green","Bunny Rate Limiting"),
               ("workflow","cyan","Automation Rules"),
               ("shuffle","red","Abandoned Cart Recovery"),
               ("recycle","green","Storage Cleanup — Round 2")]),
  dict(idx=6, name="DECEMBER", year="2025", tickets=24, p1=0, vibe="🛡️ Security Tight",
       bg="dec25-hacker.jpg", meme="dec25-distracted.jpg",
       meme_cap='"Dev eyeing the shiny feature while the VAPT report walks by."',
       caption="24 tickets. Two penetration tests. Zero survivors (bugs, not us).",
       delivs=[("shield","cyan","Scrut + Astra VAPT"),
               ("mail","amber","Bounce Automation"),
               ("lock","green","BCrypt Migration — Started"),
               ("video","cyan","Zoom Utilities"),
               ("fingerprint","red","Security Hardening"),
               ("check-circle","green","Free-Enrollment Fixes")]),
  dict(idx=7, name="JANUARY", year="2026", tickets=17, p1=0, vibe="🔑 Sahi Khel Gaya",
       bg="jan26-lock.jpg", meme="jan26-gruplan.jpg",
       meme_cap='"Plan: centralize bcrypt. Reality: legacy MD5 still lurking."',
       caption="17 tickets. One hashing strategy to rule them all.",
       delivs=[("lock","cyan","Central BCrypt Rollout"),
               ("search","amber","URL Sanity Checks"),
               ("users","green","Student 2.0"),
               ("video","cyan","Gumlet Video Utilities"),
               ("key","red","HMAC Integrity Checks"),
               ("credit-card","green","Invoice & GST Fixes")]),
  dict(idx=8, name="FEBRUARY", year="2026", tickets=17, p1=6, vibe="🙄 Kehna Kya Chahte Ho?",
       bg="feb26-videoedit.jpg", meme="feb26-spiderpoint.jpg",
       meme_cap='"Product: one small change. Dev: so, X? Product: no, Y."',
       caption="17 tickets. 6 P1 days. Nobody could agree on the spec.",
       delivs=[("video","cyan","Gumlet APIs"),
               ("message-square","amber","Subtitles + Transcription"),
               ("workflow","green","Webhook Pipelines"),
               ("mail","cyan","SES Private Counts"),
               ("bar-chart-3","red","Analytics Edge Cases"),
               ("package","green","Maven Migration")]),
  dict(idx=9, name="MARCH", year="2026", tickets=12, p1=0, vibe="⚡ Waqt Badal Gaya",
       bg="mar26-network.jpg", meme="mar26-panikkalm.png",
       meme_cap='"Storage bill high → compress everything → bill still high."',
       caption="12 tickets. Smaller images, smaller bills (allegedly).",
       delivs=[("image","cyan","Image CDN + Compression"),
               ("bell-ring","amber","Notification Logs Backend"),
               ("shield","green","Transunion Host Security"),
               ("lock","cyan","Vimeo DRM Migration"),
               ("rotate-ccw","red","Zoom SDK Retry Logic"),
               ("smartphone","green","App Force-Update")]),
  dict(idx=10, name="APRIL", year="2026", tickets=6, p1=7, vibe="📦 Ek Ka Double",
       bg="apr26-storage2.jpg", meme="apr26-spidertriple.jpg",
       meme_cap='"Vimeo storage. Bunny storage. Unified storage. Ek Ka Double."',
       caption="Only 6 tickets, but 7 P1 days. Small backlog, big fires.",
       delivs=[("hard-drive","cyan","Unified Storage Backend"),
               ("lock","amber","DRM Migration"),
               ("file-clock","green","Subtitle Migration"),
               ("folder-archive","cyan","Archive Consolidation"),
               ("gauge","red","Storage Cost Optimization")]),
  dict(idx=11, name="MAY", year="2026", tickets=9, p1=3, vibe="✨ Miracle Miracle",
       bg="may26-bokeh.jpg", meme="may26-pikachu.jpg",
       meme_cap='"When the race condition fixes itself on the first deploy."',
       caption="9 tickets. Somehow, everything just... worked.",
       delivs=[("zap","cyan","Query Optimization"),
               ("cpu","amber","Concurrency Fixes"),
               ("shuffle","green","Enrollment Fanout"),
               ("users","cyan","Private Support Panel"),
               ("bug-off","red","Firefox DRM Edge Case")]),
  dict(idx=12, name="JUNE", year="2026", tickets=6, p1=0, vibe="🐘 Shabaash Beta",
       bg="jun26-php.jpg", meme="jun26-successkid.jpg",
       meme_cap='"Migrated to PHP 8.4 with zero downtime. Shabaash beta."',
       caption="6 tickets. One entire language version jump.",
       delivs=[("terminal","cyan","PHP 8.2 → 8.4 Migration"),
               ("wrench","amber","Rector Automation"),
               ("package","green","Mongo, Stripe & JWT Bumps"),
               ("git-branch","cyan","Admission Concurrency Fixes"),
               ("check-circle","red","Pre-QA Verification Gates")]),
  dict(idx=13, name="JULY", year="2026", tickets=3, p1=0, vibe="💎 Pro-Max Developer",
       bg="jul26-laptop.jpg", meme="jul26-drake.jpg",
       meme_cap='"Reject: buggy code. Approve: zero-error, Pro-Max code."',
       caption="3 tickets. Peak developer arc, officially unlocked.",
       delivs=[("shield","cyan","Production Hardening"),
               ("key","amber","JWT HS256"),
               ("users","green","Bulk Enrollment"),
               ("gem","cyan","Zero-Error Tooling"),
               ("send","red","Reports, Mail & SMS")]),
]


def build_month(m, slide_no):
    s = new_slide(prs)
    add_background(s, f"{IMG_DIR}/{m['bg']}")
    heavy_scrim(s)

    y = 168
    add_textbox(s, 84, y, 400, lh(13), f"MONTH {m['idx']:02d} / 13", size=13, color=DIM,
                bold=True, font=MONO_FONT)
    y += lh(13) + 16
    add_textbox(s, 82, y, 700, lh(56), m['name'], size=56, color=WHITE, bold=True, font=TITLE_FONT)
    y += lh(56) + 2
    add_textbox(s, 82, y, 500, lh(24), m['year'], size=24, color=DIM, bold=True, font=TITLE_FONT)
    y += lh(24) + 34

    stat_y = y
    add_stat(s, 84, stat_y, str(m['tickets']), "TICKETS", size=32, color=ticket_color(m['tickets']), label_size=11.5)
    add_stat(s, 244, stat_y, str(m['p1']), "P1 DAYS", size=32, color=p1_color(m['p1']), label_size=11.5)
    y = stat_y + lh(32) * 1.25 + 4 + lh(11.5) + 30

    add_textbox(s, 84, y, 560, lh(22), m['vibe'], size=22, color=WHITE, bold=True, font=TITLE_FONT)

    delivs = m['delivs']
    n = len(delivs)
    cw, ch, gap = 340, 64, 20
    cx0 = 700
    rows = (n + 1) // 2
    total_h = rows * ch + (rows - 1) * gap
    cy0 = (PXH - total_h) / 2 - 10
    for i, (icon, color, text) in enumerate(delivs):
        col = i % 2
        row = i // 2
        cx = cx0 + col * (cw + gap)
        cy = cy0 + row * (ch + gap)
        add_glass_card(s, cx, cy, cw, ch, radius=0.22, fill_alpha=16)
        add_icon(s, icon, cx + 18, cy + ch / 2 - 12, 24, color=color)
        add_textbox(s, cx + 54, cy, cw - 66, ch, text, size=13.5, color=WHITE, bold=True,
                    font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_meme(s, f"{MEME_DIR}/{m['meme']}", m['meme_cap'], PXW - 300, 700, w=260,
             rotation=(4 if m['idx'] % 2 == 0 else -4))

    add_glass_card(s, 82, PXH - 76, 640, 44, radius=0.5, fill_alpha=45, border_alpha=20)
    add_textbox(s, 100, PXH - 76, 610, 44, m['caption'], size=12.5, color=WHITE, bold=True,
                font=MONO_FONT, anchor=MSO_ANCHOR.MIDDLE)

    add_footer_index(s, slide_no, TOTAL_SLIDES)


# ============================================================================
# SLIDE 17 — ENGINEERING IMPACT
# ============================================================================
def build_impact():
    s = new_slide(prs)
    add_background(s, f"{IMG_DIR}/impact-earth.jpg")
    heavy_scrim(s)

    add_kicker(s, "The Big Picture", 84, 58, color=AMBER)
    y = 96
    add_textbox(s, 84, y, 900, lh(40), "Engineering Impact", size=40, color=WHITE, bold=True, font=TITLE_FONT)
    y += lh(40) + 10
    add_textbox(s, 84, y, 1500, lh(17), "Thirteen months. One relentless team. Here's everything it added up to.",
                size=17, color=DIM, font=BODY_FONT)
    y += lh(17) + 36

    items = [
        ("245", "TICKETS", "cyan", None), ("37", "P1 DAYS", "red", None), ("13", "MONTHS", "amber", None),
        (None, "PAYMENT SYSTEMS", "green", "credit-card"), (None, "ANALYTICS", "cyan", "bar-chart-3"),
        (None, "STORAGE", "amber", "hard-drive"), (None, "SECURITY", "red", "shield"),
        (None, "VIDEO INFRA", "green", "video"), (None, "PHP MODERNIZATION", "cyan", "terminal"),
        (None, "INFRASTRUCTURE", "amber", "server"),
    ]
    cw, ch, gap = 344, 148, 18
    cx0, cy0 = 84, y
    for i, (num, label, cname, icon) in enumerate(items):
        col = i % 5
        row = i // 5
        cx = cx0 + col * (cw + gap)
        cy = cy0 + row * (ch + gap)
        add_glass_card(s, cx, cy, cw, ch, radius=0.14)
        if num:
            add_textbox(s, cx + 22, cy + 20, cw - 40, lh(32), num, size=32, color=NAME2COLOR[cname], bold=True, font=TITLE_FONT)
            add_textbox(s, cx + 22, cy + 20 + lh(32) + 8, cw - 40, 22, label, size=11, color=DIM, bold=True, font=MONO_FONT)
        else:
            add_icon(s, icon, cx + 24, cy + 22, 38, color=cname)
            add_textbox(s, cx + 24, cy + 22 + 38 + 14, cw - 40, 22, label, size=11, color=DIM, bold=True, font=MONO_FONT)

    y2 = cy0 + 2 * ch + gap + 34
    add_glass_card(s, 84, y2, 1752, 96, radius=0.14, fill_alpha=12)
    add_icon(s, "git-commit", 112, y2 + 28, 38, color='cyan')
    add_textbox(s, 170, y2 + 20, 700, lh(13), "FUP & BANDWIDTH REPORTS", size=13, color=WHITE, bold=True, font=MONO_FONT)
    add_textbox(s, 170, y2 + 20 + lh(13) + 6, 700, lh(13), "Shipped every single month. No exceptions.",
                size=13, color=DIM, font=BODY_FONT)
    add_pill(s, "Zero missed months", 1400, y2 + 28, 220, 42, dot_color=CYAN)
    add_pill(s, "13 / 13 delivered", 1636, y2 + 28, 200, 42)

    add_rich_textbox(s, 84, PXH - 60, 900, 26, [[
        {"text": "245", "size": 13, "color": WHITE, "bold": True, "font": MONO_FONT},
        {"text": " TICKETS  ·  ", "size": 13, "color": DIM, "font": MONO_FONT},
        {"text": "37", "size": 13, "color": WHITE, "bold": True, "font": MONO_FONT},
        {"text": " P1 DAYS  ·  ", "size": 13, "color": DIM, "font": MONO_FONT},
        {"text": "13", "size": 13, "color": WHITE, "bold": True, "font": MONO_FONT},
        {"text": " MONTHS OF SHIPPING", "size": 13, "color": DIM, "font": MONO_FONT},
    ]])
    add_footer_index(s, 17, TOTAL_SLIDES)


# ============================================================================
# SLIDE 18 — LESSONS LEARNED
# ============================================================================
def build_lessons():
    s = new_slide(prs)
    add_background(s, f"{IMG_DIR}/lessons-desk.jpg")
    heavy_scrim(s)

    add_kicker(s, "Hard-Earned Wisdom", 84, 58, color=RED)
    y = 96
    add_textbox(s, 84, y, 900, lh(38) * 2 * 1.05 + 10, "Lessons Learned\n(The Hard Way)", size=38, color=WHITE,
                bold=True, font=TITLE_FONT, line_spacing=1.05)
    y += lh(38) * 2 * 1.05 + 44

    lessons = [
        ("alert-triangle", "red", "RULE 01", "Never deploy Friday evening."),
        ("file-clock", "cyan", "RULE 02", "Logs save lives. Literally."),
        ("wand-2", "amber", "RULE 03", "Regex is black magic. Respect it."),
        ("database-backup", "green", "RULE 04", "Backups are love letters to future you."),
        ("workflow", "cyan", "RULE 05", "Queue everything. Trust nothing synchronous."),
        ("octagon-alert", "red", "RULE 06", "Trust nobody. Especially production."),
    ]
    cw, ch, gap = 568, 192, 24
    cx0, cy0 = 84, y
    for i, (icon, color, rule, text) in enumerate(lessons):
        col = i % 3
        row = i // 3
        cx = cx0 + col * (cw + gap)
        cy = cy0 + row * (ch + gap)
        add_glass_card(s, cx, cy, cw, ch, radius=0.10, fill_alpha=16)
        add_icon(s, icon, cx + 26, cy + 22, 30, color=color)
        ny = cy + 22 + 30 + 14
        add_textbox(s, cx + 26, ny, cw - 50, lh(12), rule, size=12, color=CYAN, bold=True, font=MONO_FONT)
        add_textbox(s, cx + 26, ny + lh(12) + 8, cw - 50, lh(17) * 1.5, text, size=17, color=WHITE, bold=True,
                    font=TITLE_FONT, line_spacing=1.1)

    add_footer_index(s, 18, TOTAL_SLIDES)


# ============================================================================
# SLIDE 19 — THANK YOU
# ============================================================================
def build_thankyou():
    s = new_slide(prs)
    add_background(s, f"{IMG_DIR}/thankyou-rocket.jpg")
    heavy_scrim(s)

    add_kicker(s, "FY 25–26 · Wrap", 84, 58, color=GREEN)
    y = 118
    add_textbox(s, 84, y, 1400, lh(58), "Mission Completed 🚀", size=58, color=WHITE, bold=True, font=TITLE_FONT)
    y += lh(58) + 24
    add_textbox(s, 84, y, 900, lh(22), "245 Tickets Later...", size=22, color=INK, font=BODY_FONT)
    y += lh(22) + 24
    add_textbox(s, 84, y, 800, lh(15) * 1.3 * 2 + 10,
                "Thirteen months. Thirty-seven fires. One production system still standing.\n"
                "Thank you for building this with us.",
                size=15, color=DIM, font=BODY_FONT, line_spacing=1.3)

    add_textbox(s, 84, PXH - 128, 700, lh(16) * 1.3 * 2 + 10, '"The bugs were temporary.\nThe commits are forever."',
                size=16, color=DIM, italic=True, font=MONO_FONT, line_spacing=1.3)

    random.seed(7)
    colors = [CYAN, AMBER, GREEN, RED, WHITE]
    for _ in range(60):
        cx = random.uniform(40, PXW - 40)
        cy = random.uniform(20, PXH * 0.55)
        size = random.uniform(6, 14)
        shape_type = random.choice([MSO_SHAPE.RECTANGLE, MSO_SHAPE.OVAL])
        conf = s.shapes.add_shape(shape_type, px(cx), px(cy), px(size), px(size * 0.6))
        conf.fill.solid()
        conf.fill.fore_color.rgb = random.choice(colors)
        conf.line.fill.background()
        no_shadow(conf)
        conf.rotation = random.uniform(0, 360)

    add_footer_index(s, 19, TOTAL_SLIDES)


# ---------------------------------------------------------------------------
build_cover()
build_dashboard()
build_timeline()
for i, m in enumerate(MONTHS):
    build_month(m, 4 + i)
build_impact()
build_lessons()
build_thankyou()

out_path = "One-Year-of-Engineering-Chaos.pptx"
prs.save(out_path)
print(f"Saved {out_path} with {len(prs.slides)} slides")
