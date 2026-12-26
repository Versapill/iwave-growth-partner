#!/usr/bin/env python3
"""Draws one picture per blog article and saves it in assets/blog (webp for the site, jpg for link previews).

    python3 tools/build_covers.py            all articles
    python3 tools/build_covers.py what-is-abm   only that one

Needs Google Chrome and Pillow. Each article has a scene in scenes(); its description for screen readers is the
"picture" line in content/blog. Positions are in pixels on a 1200 x 675 canvas. Background colours follow the article order, so neighbours never match.
Names and messages are made-up examples. Run build_blog.py afterwards.
"""
import base64
import io
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

import service_visuals as v
from build_blog import ORDER, ROOT

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = ROOT / "assets" / "blog"
VIOLET, SKY, INK, GREY, LINE, SOFT, MIST = "#554DF1", "#0091E0", "#0A0A0F", "#55576A", "#DCDBF3", "#EEEDFE", "#E3F3FC"
# background, colour of loose text and lines, highlight background, highlight text
THEMES = [
    ("radial-gradient(circle at 12% 10%,#fff 0,transparent 45%),linear-gradient(135deg,#EEEDFE,#CFCCFC)", INK, VIOLET, "#fff"),
    ("radial-gradient(circle at 88% 8%,#8F89FF 0,transparent 50%),linear-gradient(135deg,#554DF1,#3F37D6)", "#fff", INK, "#fff"),
    ("radial-gradient(circle at 85% 90%,#fff 0,transparent 45%),linear-gradient(135deg,#E3F3FC,#BFE3F8)", INK, VIOLET, "#fff"),
    ("radial-gradient(circle at 8% 90%,rgba(85,77,241,.75) 0,transparent 48%),radial-gradient(circle at 95% 5%,rgba(0,145,224,.55) 0,transparent 45%),#0A0A0F", "#fff", VIOLET, "#fff"),
    ("radial-gradient(circle at 10% 8%,#4FBDF5 0,transparent 50%),linear-gradient(135deg,#0091E0,#0070AD)", "#fff", INK, "#fff"),
]
BELL = '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4"/>'
BULB = '<path d="M9 18h6M10 21h4M8 14a6 6 0 1 1 8 0c-1 1-1 2-1 4H9c0-2 0-3-1-4z"/>'
CURSOR = '<path d="m5 3 15 9-7 1-3 7z" fill="currentColor"/>'
GEAR = '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.500v3M12 18.500v3M2.500 12h3M18.500 12h3M5.300 5.300l2.100 2.100M16.600 16.600l2.100 2.100M18.700 5.300l-2.100 2.100M7.400 16.600l-2.100 2.100"/><circle cx="12" cy="12" r="6.500"/>'
FACTORY = '<path d="M3 21V10l6 4v-4l6 4V4h5v17zM7 18h2M12 18h2M17 18h0"/>'


def ic(path, size, color="currentColor", sw=2):
    return f'<svg style="display:block;color:{color}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'


def box(x, y, w, h, inner="", bg="#fff", r=36, rot=0, more="", shadow=True):
    sh = "box-shadow:0 40px 70px -30px rgba(10,10,60,.45);" if shadow else ""
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border-radius:{r}px;transform:rotate({rot}deg);{sh}{more}">{inner}</div>'


def text(x, y, t, size=40, color=INK, weight=600, w=None, more=""):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;font-size:{size}px;color:{color};font-weight:{weight};line-height:1.2;letter-spacing:-.02em;{f"width:{w}px;" if w else "white-space:nowrap;"}{more}">{t}</div>'


def disc(x, y, size, path, bg=VIOLET, fg="#fff", k=.5, more="", sw=2):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;{more}">{ic(path, int(size * k), fg, sw)}</div>'


def bar(x, y, w, c=LINE, h=18):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:99px;background:{c}"></div>'


def mid(t, size=40, color="#fff", weight=600):
    return f'<div style="height:100%;display:flex;align-items:center;justify-content:center;gap:18px;text-align:center;font-size:{size}px;font-weight:{weight};color:{color};letter-spacing:-.02em;line-height:1.15">{t}</div>'


def svg(inner):
    return f'<svg style="position:absolute;inset:0" width="1200" height="675" viewBox="0 0 1200 675" fill="none" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'


def tick(x, y, size=56, bg=VIOLET, fg="#fff"):
    return disc(x, y, size, v.TICK, bg, fg, .55, sw=3)


def browser(x, y, w, h, inner, rot=0):
    dots = "".join(f'<i style="width:16px;height:16px;border-radius:50%;background:{LINE}"></i>' for _ in range(3))
    return box(x, y, w, h, f'<div style="height:56px;background:#F7F7FB;display:flex;gap:10px;align-items:center;padding-left:28px">{dots}</div>{inner}', r=30, rot=rot, more="overflow:hidden;")


def crop(file, area):
    b = io.BytesIO()
    Image.open(ROOT / "assets" / file).convert("RGB").crop(area).resize(((area[2] - area[0]) * 2, (area[3] - area[1]) * 2), Image.LANCZOS).save(b, "PNG")
    return "url(data:image/png;base64," + base64.b64encode(b.getvalue()).decode() + ") center/cover"


def scenes(fg, hi, hit):
    """fg: loose lines and text on the background; hi / hit: highlight box and its text."""
    faint = "rgba(255,255,255,.28)" if fg == "#fff" else "rgba(85,77,241,.25)"
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    sonr = "case-studies/social/sonr.webp"
    s = {}
    s["ask-for-an-opinion-not-a-meeting"] = (disc(120, 130, 130, v.PERSON, "#fff", VIOLET) + box(285, 120, 640, 180, mid("What's your view on this?", 48, hit), hi, 48, more="border-bottom-left-radius:10px;")
        + box(330, 370, 580, 180, mid("Happy to share it!", 48, INK), "#fff", 48, more="border-bottom-right-radius:10px;") + disc(950, 410, 130, v.PERSON, SKY))
    people = [(270, 110), (800, 90), (170, 410), (890, 420)]
    s["what-is-abm"] = (svg("".join(f'<circle cx="600" cy="338" r="{r}" stroke="{faint}" stroke-width="5"/>' for r in (150, 240, 335)) + "".join(f'<path d="M600 338 {x + 70} {y + 70}" stroke="{fg}" stroke-width="5" stroke-dasharray="4 18"/>' for x, y in people))
        + disc(490, 228, 220, v.BUILDING, "#fff", VIOLET, .5) + "".join(disc(x, y, 140, v.PERSON, "#fff" if i % 2 else SKY, VIOLET if i % 2 else "#fff") for i, (x, y) in enumerate(people)))
    s["b2b-clients-on-linkedin"] = (box(90, 150, 330, 370, f'<div style="height:120px;border-radius:36px 36px 0 0;background:{VIOLET}"></div>' + disc(36, 62, 116, v.PERSON, SKY, "#fff", more="border:8px solid #fff;box-sizing:border-box;") + bar(36, 210, 200, INK, 24) + bar(36, 256, 250) + bar(36, 292, 170), rot=-5)
        + box(435, 120, 330, 400, text(36, 34, "Your post", 40) + f'<div style="position:absolute;left:36px;top:104px;width:258px;height:170px;border-radius:24px;background:linear-gradient(135deg,{VIOLET},{SKY})"></div>' + f'<div style="position:absolute;left:36px;top:306px;display:flex;gap:26px">{ic(v.HEART, 58, VIOLET)}{ic(v.CHAT, 58, SKY)}</div>')
        + box(780, 150, 330, 370, box(30, 46, 230, 100, mid("Hi!", 44), VIOLET, 30, shadow=False) + box(70, 176, 230, 140, mid("Let's talk", 42, INK), MIST, 30, shadow=False), rot=5))
    s["recommended-by-chatgpt"] = (box(430, 80, 650, 120, mid("Who should we hire?", 46), VIOLET, 60) + box(120, 245, 800, 340, disc(44, 44, 84, '<path d="M12 3l2.200 6.800L21 12l-6.800 2.200L12 21l-2.200-6.800L3 12l6.800-2.200z"/>', INK) + text(156, 60, "I'd start with…", 42, GREY, 500)
        + box(44, 158, 712, 96, text(36, 22, "1. Your company", 44, VIOLET, 700) + tick(620, 20), SOFT, 28, shadow=False) + bar(80, 284, 420)))
    s["website-visitors-no-leads"] = (browser(110, 95, 620, 480, f'<div style="position:absolute;left:44px;top:96px;width:532px;height:170px;border-radius:24px;background:linear-gradient(135deg,{SOFT},{MIST})"></div>' + bar(44, 300, 380, INK, 28) + bar(44, 350, 480) + box(44, 396, 230, 56, "", LINE, 28, shadow=False))
        + "".join(f'<div style="position:absolute;left:{x}px;top:{y}px">{ic(CURSOR, 72, c, 1.5)}</div>' for x, y, c in ((230, 220, INK), (430, 270, VIOLET), (590, 200, INK), (520, 440, SKY), (340, 505, VIOLET)))
        + box(790, 200, 310, 290, f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">{ic(v.EMAIL, 100, GREY, 1.6)}<b style="font-size:46px;letter-spacing:-.02em">0 leads</b></div>', rot=4))
    rows = [("1", "A clear promise", hi, hit), ("2", "Proof", "#fff", INK), ("3", "Services", "#fff", INK), ("4", "Get in touch", SKY, "#fff")]
    s["b2b-homepage-section-by-section"] = ("".join(box(210 + i * 36, 62 + i * 142, 690, 122, f'<div style="height:100%;display:flex;align-items:center;gap:32px;padding-left:40px;color:{c};font-size:46px;font-weight:600;letter-spacing:-.02em"><i style="font-family:Instrument Serif;font-size:72px;font-weight:400;opacity:.75">{n}</i>{t}</div>', b, 30) for i, (n, t, b, c) in enumerate(rows)))
    s["704k-views-instagram-reel"] = (box(170, 130, 260, 430, "", crop(sonr, (866, 302, 1069, 612)), 34, -8) + box(770, 130, 260, 430, "", crop(sonr, (1287, 302, 1490, 612)), 34, 8)
        + box(425, 45, 350, 585, f'<div style="position:absolute;inset:14px;border-radius:42px;background:{crop(sonr, (1075, 302, 1281, 620))}"></div>' + disc(115, 225, 120, '<path d="M8 5v14l11-7z" fill="currentColor"/>', "rgba(255,255,255,.92)", VIOLET), INK, 54)
        + box(455, 520, 290, 100, mid("704K views", 44, INK, 700), "#fff", 50))
    s["linkedin-email-or-both"] = (box(130, 150, 400, 375, mid(ic(v.LINKEDIN, 220, "#fff", 1.6)), VIOLET if hi == INK or fg == INK else hi, 70, -5) + box(670, 150, 400, 375, mid(ic(v.EMAIL, 220, SKY, 1.6)), "#fff", 70, 5) + box(525, 262, 150, 150, mid("+", 110, INK, 500), "#fff", 75))
    cells = "".join(box(105 + (i % 6) * 168, 150 + (i // 6) * 200, 150, 176, f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{c}"><span style="font-size:28px;opacity:.75">Week</span><b style="font-size:66px;line-height:1.05">{i + 1}</b></div>', b, 30, shadow=False)
                    for i in range(12) for b, c in [((VIOLET, "#fff") if i < 4 else (SKY, "#fff") if i < 11 else ("#fff", INK))])
    s["12-week-abm-campaign"] = (cells)
    s["linkedin-lead-magnets"] = (svg(f'<g transform="translate(330 338) rotate(-90)"><path d="M-130 150V-10a130 130 0 0 1 260 0v160" stroke="#fff" stroke-width="92" stroke-linecap="butt"/><path d="M-130 150v-54M130 150v-54" stroke="{INK}" stroke-width="92" stroke-linecap="butt"/></g>') + "".join(box(x, y, w, 104, mid(t, 40, c), b, 40, r, "border-bottom-left-radius:8px;") for x, y, w, t, b, c, r in ((610, 95, 240, "Guide", "#fff", INK, -4), (820, 225, 270, "Send it!", INK, "#fff", 3), (600, 345, 250, "Yes please", "#fff", INK, 3), (790, 475, 290, "Guide 🙌", "#fff", INK, -3))))
    s["google-ads-b2b-checks"] = (box(150, 80, 900, 120, f'<div style="height:100%;display:flex;align-items:center;gap:28px;padding:0 44px;font-size:44px;font-weight:500">{ic(v.SEARCH, 56, VIOLET, 2.6)}b2b supplier near me</div>', "#fff", 60)
        + box(290, 245, 620, 370, "".join(tick(48, 32 + i * 64, 48, VIOLET if i < 4 else LINE) + bar(128, 47 + i * 64, w, INK if i == 0 else LINE, 20) for i, w in enumerate((330, 420, 280, 380, 300)))))
    s["seo-vs-aeo-vs-geo"] = ("".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:370px;height:370px;border-radius:50%;background:{b};mix-blend-mode:{"screen" if fg == "#fff" else "multiply"};opacity:.92"></div>' for x, y, b in ((225, 60, VIOLET), (605, 60, SKY), (415, 255, "#8F89FF")))
        + text(320, 180, "SEO", 78, "#fff", 700) + text(735, 180, "AEO", 78, "#fff", 700) + text(520, 470, "GEO", 78, "#fff", 700))
    s["good-website-in-days"] = (browser(230, 60, 740, 400, f'<div style="position:absolute;left:44px;top:92px;width:300px;height:264px;border-radius:26px;background:linear-gradient(135deg,{VIOLET},{SKY})"></div>' + bar(384, 110, 290, INK, 32) + bar(384, 160, 220, INK, 32) + bar(384, 220, 300) + bar(384, 254, 240) + box(384, 298, 190, 58, "", VIOLET, 29, shadow=False))
        + "".join(box(150 + i * 184, 505, 164, 104, mid(f"Day {i + 1}", 38, "#fff" if i == 4 else INK), INK if i == 4 and fg == "#fff" else VIOLET if i == 4 else "#fff", 30) for i in range(5)))
    s["abm-buying-triggers"] = (svg("".join(f'<circle cx="600" cy="338" r="{r}" stroke="{faint}" stroke-width="4"/>' for r in (110, 200, 290)) + f'<path d="M600 338 L805 133 A290 290 0 0 1 890 338Z" fill="{VIOLET}" opacity=".55"/><path d="M600 338 805 133" stroke="{fg}" stroke-width="6"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{SKY}"/>' for x, y in ((480, 210), (690, 480), (430, 400), (760, 270), (560, 520))))
        + disc(525, 263, 150, BELL, "#fff", VIOLET) + box(800, 90, 300, 104, mid("New CTO", 42, INK), "#fff", 52) + box(95, 150, 320, 104, mid("New office", 42, INK), "#fff", 52) + box(800, 480, 300, 104, mid("Hiring", 42, INK), "#fff", 52))
    s["founder-profile-or-company-page"] = ("".join(box(x, 110, 430, 455, f'<div style="height:150px;border-radius:44px 44px 0 0;background:{c}"></div>' + disc(135, 70, 160, p, "#fff", c, .55, "box-shadow:0 10px 30px -8px rgba(10,10,60,.4);") + f'<div style="position:absolute;top:262px;width:100%;text-align:center;font-size:46px;font-weight:600;letter-spacing:-.02em">{t}</div>' + bar(95, 344, 240) + bar(135, 382, 160), r=44, rot=r) for x, c, p, t, r in ((140, VIOLET, v.PERSON, "You", -4), (630, INK if fg == "#fff" else SKY, v.BUILDING, "Your company", 4))))
    s["after-connection-accepted"] = (box(210, 95, 780, 150, f'<div style="height:100%;display:flex;align-items:center;gap:32px;padding-left:36px;font-size:44px;font-weight:600;letter-spacing:-.02em"><span style="display:flex;width:84px;height:84px;border-radius:50%;background:{SKY};align-items:center;justify-content:center">{ic(v.TICK, 46, "#fff", 3)}</span>Connection accepted</div>', "#fff", 75)
        + box(210, 295, 780, 285, text(48, 48, f'Thanks for connecting. I<br>noticed your<span style="display:inline-block;width:5px;height:50px;background:{VIOLET};margin-left:8px;vertical-align:-8px"></span>', 46, INK, 500) + disc(660, 170, 84, '<path d="M4 12 20 4l-5 16-4-7z"/>', VIOLET), "#fff", 48))
    s["how-to-measure-abm"] = (box(110, 85, 980, 505, svg(f'<path d="M70 400H910" stroke="{LINE}" stroke-width="8"/><path d="M80 380C260 372 330 300 470 270S760 190 890 90" stroke="{VIOLET}" stroke-width="14"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#fff" stroke="{SKY}" stroke-width="11"/>' for x, y in ((235, 350), (470, 270), (690, 209))))
        + text(70, 425, "Month 1", 34, GREY, 500) + text(790, 425, "Month 24", 34, GREY, 500) + text(175, 255, "Replies", 38) + text(385, 170, "Meetings", 38) + disc(835, 40, 104, '<path d="M6 21V4M6 5h11l-2 4 2 4H6"/>', INK)))
    s["why-outbound-gets-ignored"] = ("".join(box(230 + (0 if i != 2 else -50), 52 + i * 118 + (0 if i < 3 else 12), 740 + (0 if i != 2 else 100), 100 if i != 2 else 116, disc(26, 18 if i != 2 else 24, 66, v.EMAIL, LINE if i != 2 else "#fff", "#fff" if i != 2 else VIOLET, .55) + (bar(124, 32, 260, "#C9C8DD") + bar(124, 62, w, "#E6E6EF", 14) if i != 2 else text(124, 32, "This one is about you", 44, "#fff")), "#fff" if i != 2 else (VIOLET if hi == INK else hi), 28, more="" if i == 2 else "opacity:.5;") for i, w in enumerate((480, 400, 0, 440, 360))))
    s["linkedin-profile-checklist"] = (box(250, 75, 700, 525, f'<div style="height:170px;border-radius:44px 44px 0 0;background:linear-gradient(120deg,{SKY},{VIOLET})"></div>' + disc(50, 90, 165, v.PERSON, SOFT, VIOLET, .55, "border:10px solid #fff;box-sizing:border-box;") + bar(50, 290, 330, INK, 32) + bar(50, 344, 470, LINE, 22) + bar(50, 420, 560) + bar(50, 456, 480), r=44)
        + tick(905, 105, 92) + tick(905, 335, 92) + tick(905, 480, 92) + tick(205, 240, 92))
    wk = [v.PEN, v.CHART, v.PLAY, v.LAYERS, v.CHAT]
    s["one-idea-week-of-content"] = (svg("".join(f'<path d="M600 230C600 330 {186 + i * 207} 270 {186 + i * 207} 370" stroke="{fg}" stroke-width="5" stroke-dasharray="4 16" opacity=".6"/>' for i in range(5))) + disc(505, 60, 190, BULB, hi, hit, .55)
        + "".join(box(98 + i * 207, 370, 176, 220, f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;font-size:38px;font-weight:600">{ic(wk[i], 76, VIOLET if i % 2 == 0 else SKY)}{d}</div>', "#fff", 34) for i, d in enumerate(days)))
    s["linkedin-for-manufacturing"] = (box(330, 55, 540, 565, disc(36, 32, 84, v.PERSON, SOFT, VIOLET) + bar(144, 46, 220, INK, 22) + bar(144, 82, 150) + f'<div style="position:absolute;left:36px;top:146px;width:468px;height:290px;border-radius:28px;background:linear-gradient(135deg,{VIOLET},{SKY});display:flex;align-items:center;justify-content:center">{ic(FACTORY, 210, "#fff", 1.5)}</div>' + f'<div style="position:absolute;left:40px;top:468px;display:flex;gap:34px">{ic(v.HEART, 60, VIOLET)}{ic(v.CHAT, 60, VIOLET)}</div>', r=44)
        + f'<div style="position:absolute;left:70px;top:330px;opacity:.9">{ic(GEAR, 230, fg, 1.3)}</div><div style="position:absolute;left:905px;top:90px;opacity:.9">{ic(GEAR, 200, fg, 1.3)}</div>')
    s["industrial-company-websites"] = (browser(140, 75, 920, 525, f'<div style="position:absolute;left:48px;top:104px;width:400px;height:372px;border-radius:28px;background:linear-gradient(#ffffff22 2px,transparent 2px) 0 0/40px 40px,linear-gradient(90deg,#ffffff22 2px,transparent 2px) 0 0/40px 40px,{VIOLET};display:flex;align-items:center;justify-content:center">{ic(GEAR, 260, "#fff", 1.2)}</div>'
        + text(500, 104, "Specifications", 46) + "".join(tick(500, 192 + i * 74, 50, SKY) + bar(572, 208 + i * 74, w) for i, w in enumerate((270, 210, 250))) + box(500, 416, 300, 62, mid("Request a quote", 32), INK, 31, shadow=False)))
    s["website-readable-for-ai"] = (browser(190, 70, 600, 535, bar(48, 104, 380, INK, 34) + "".join(bar(48, y, w) for y, w in ((172, 490), (208, 430), (290, 500), (326, 460), (362, 380), (440, 470), (476, 300))) + f'<div style="position:absolute;left:0;right:0;top:250px;height:150px;background:linear-gradient(transparent,rgba(85,77,241,.28));border-bottom:7px solid {VIOLET}"></div>')
        + box(715, 215, 310, 250, mid('<span><b style="font-size:120px;line-height:1">8</b><span style="font-size:52px;opacity:.75">/10</span></span>', 60, hit), hi, 48, 4))
    s["google-ads-vs-linkedin-ads"] = (box(120, 120, 450, 435, disc(145, 50, 160, v.SEARCH, SKY, "#fff", .55, sw=2.4) + f'<div style="position:absolute;top:246px;width:100%;text-align:center;font-size:44px;font-weight:600;line-height:1.2;letter-spacing:-.02em">What they<br>search for</div>', r=48) + box(630, 120, 450, 435, disc(145, 50, 160, v.PERSON, VIOLET, "#fff", .55) + f'<div style="position:absolute;top:246px;width:100%;text-align:center;font-size:44px;font-weight:600;line-height:1.2;letter-spacing:-.02em">Who<br>they are</div>', r=48)
        + box(530, 268, 140, 140, mid("or", 58, "#fff"), INK, 70))
    s["commenting-on-prospects-posts"] = (box(200, 55, 720, 330, disc(40, 36, 92, v.PERSON, SKY) + bar(158, 52, 240, INK, 24) + bar(158, 92, 160) + bar(40, 172, 620) + bar(40, 212, 560) + bar(40, 252, 400), r=44)
        + box(330, 350, 690, 235, disc(36, 38, 92, v.PERSON, "#fff", VIOLET) + text(158, 38, "Great point. We saw the<br>same with our clients.", 44, "#fff") + f'<div style="position:absolute;left:158px;top:164px">{ic(v.HEART, 46, "#fff")}</div>', VIOLET if fg == INK else hi, 44))
    s["how-often-to-post-on-linkedin"] = ("".join(box(80 + i * 212, 190, 192, 300, f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;color:{"#fff" if i % 2 else INK};font-size:46px;font-weight:600">{d}{ic(v.PEN if i % 2 else "<path d=&quot;M8 12h8&quot;/>".replace("&quot;", chr(34)), 86, "#fff" if i % 2 else LINE)}</div>', (VIOLET if hi == INK or fg == INK else hi) if i % 2 else "#fff", 40) for i, d in enumerate(days)))
    s["physical-mail-in-abm"] = (box(330, 60, 540, 390, f'<div style="font-family:Instrument Serif;font-style:italic;font-weight:400;font-size:66px;line-height:1.15;padding:44px 52px">Hi Anna,<br>I thought you\'d<br>like this…</div>', "#fff", 24, -3)
        + svg(f'<path d="M250 330 600 510 950 330V600a24 24 0 0 1-24 24H274a24 24 0 0 1-24-24z" fill="{SKY if fg == INK else "#8F89FF"}"/><path d="M256 616 540 440M944 616 660 440" stroke="#fff" stroke-width="5" opacity=".6"/>') + disc(545, 465, 110, v.HEART, "#fff", VIOLET))
    return s


SCENES = {slug: scenes(*THEMES[i % len(THEMES)][1:])[slug] for i, slug in enumerate(ORDER)}


def render(slug):
    bg = THEMES[ORDER.index(slug) % len(THEMES)][0]
    page = f'''<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=block" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:675px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:{INK};background:{bg}}}</style>{SCENES[slug]}'''
    with tempfile.TemporaryDirectory() as d:
        src, png = Path(d) / "c.html", Path(d) / "c.png"
        src.write_text(page, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d}/profile", "--window-size=1200,675", "--virtual-time-budget=6000", f"--screenshot={png}", src.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
        im = Image.open(png).convert("RGB")
    assert im.size == (1200, 675), im.size
    im.save(OUT / f"{slug}.webp", quality=84, method=6)
    im.save(OUT / f"{slug}.jpg", quality=84, optimize=True)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    slugs = sys.argv[1:] or ORDER
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(render, slugs))
    print(f"{len(slugs)} pictures saved in assets/blog")
