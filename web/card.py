"""HTML listing card and matching Open Graph PNG for /count."""

from __future__ import annotations

import html
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from urllib.parse import urlencode

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from countdown import Countdown, CountQuery

BRAND = "Date Radar"
FONT_DIR = Path("/usr/share/fonts/truetype/macos")
FALLBACK_FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

OG_WIDTH = 1200
OG_HEIGHT = 630


def og_image_path(origin: str, query: CountQuery) -> str:
    qs = urlencode({"name": query.name, "date": query.date_param})
    return f"{origin}/count.png?{qs}"


def page_url(origin: str, query: CountQuery) -> str:
    qs = urlencode({"name": query.name, "date": query.date_param})
    return f"{origin}/count?{qs}"


def render_error_html(message: str, example: str = "/count?name=Takeover&date=2026-10-10") -> str:
    safe_message = html.escape(message)
    safe_example = html.escape(example)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>400 · {html.escape(BRAND)}</title>
  <style>
    :root {{ color-scheme: dark; }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: Inter, "Helvetica Neue", system-ui, sans-serif;
      background: #0b0d10;
      color: #f2f4f7;
    }}
    main {{
      width: min(36rem, calc(100vw - 2.5rem));
      padding: 2rem 2.1rem 2.2rem;
      border: 1px solid #2a303a;
      border-radius: 1.25rem;
      background: #14181f;
    }}
    p {{ color: #a7adb8; line-height: 1.5; }}
    code {{
      color: #f2f4f7;
      background: #0b0d10;
      padding: 0.15rem 0.4rem;
      border-radius: 0.35rem;
    }}
  </style>
</head>
<body>
  <main>
    <p style="letter-spacing:.18em;text-transform:uppercase;font-size:.72rem;color:#8b919c;margin:0 0 1rem;">Date Radar</p>
    <h1 style="margin:0 0 .75rem;font-size:1.65rem;">Couldn’t build this preview</h1>
    <p>{safe_message}</p>
    <p>Try <code>{safe_example}</code></p>
  </main>
</body>
</html>
"""


def _car_svg() -> str:
    """Side-profile sleek EV for the listing stage."""
    return """
<svg class="car" viewBox="0 0 980 360" role="img" aria-label="Electric car preview">
  <defs>
    <linearGradient id="body" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f7f8fb"/>
      <stop offset="42%" stop-color="#cfd5de"/>
      <stop offset="100%" stop-color="#8e97a5"/>
    </linearGradient>
    <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9ec7e8"/>
      <stop offset="100%" stop-color="#243040"/>
    </linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e82127" stop-opacity=".35"/>
      <stop offset="100%" stop-color="#e82127" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="halo" cx="50%" cy="78%" r="48%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity=".16"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <ellipse cx="490" cy="318" rx="390" ry="22" fill="url(#halo)"/>
  <ellipse cx="490" cy="328" rx="300" ry="10" fill="#e82127" opacity=".28"/>
  <g opacity=".22" transform="translate(0 18) scale(1, -1) translate(0 -640)">
    <path d="M118 232 C150 232 168 176 214 164 L318 148 C360 98 430 78 500 76 L612 80 C690 86 748 128 792 164 L868 178 C896 182 910 204 902 228 L118 232 Z" fill="#9aa3b0"/>
  </g>
  <path d="M108 236 C142 236 160 184 208 170 L312 154 C354 104 428 82 502 80 L618 84 C698 90 758 134 802 170 L880 184 C910 188 922 212 912 236 Z" fill="url(#body)" stroke="#f5f7fa" stroke-width="3"/>
  <path d="M330 154 L392 96 C430 84 470 80 502 80 L612 84 C668 88 710 112 742 140 L802 170 L318 170 Z" fill="url(#glass)" opacity=".92"/>
  <path d="M392 96 L404 154 L742 154 L742 140 C710 112 668 88 612 84 L502 80 C470 80 430 84 392 96 Z" fill="#d7e6f4" opacity=".35"/>
  <path d="M208 170 L312 154 L318 170 Z" fill="#9aa7b8"/>
  <rect x="430" y="168" width="86" height="6" rx="3" fill="#1a1d22" opacity=".55"/>
  <rect x="560" y="168" width="86" height="6" rx="3" fill="#1a1d22" opacity=".55"/>
  <path d="M860 198 L892 204 L888 220 L854 216 Z" fill="#ff4d2e"/>
  <path d="M200 198 L168 206 L172 218 L206 212 Z" fill="#f4f7ff" opacity=".9"/>
  <g>
    <circle cx="300" cy="236" r="52" fill="#12141a"/>
    <circle cx="300" cy="236" r="34" fill="#2a3038" stroke="#c5ccd6" stroke-width="4"/>
    <circle cx="300" cy="236" r="12" fill="#0e1014"/>
    <circle cx="720" cy="236" r="52" fill="#12141a"/>
    <circle cx="720" cy="236" r="34" fill="#2a3038" stroke="#c5ccd6" stroke-width="4"/>
    <circle cx="720" cy="236" r="12" fill="#0e1014"/>
  </g>
  <path d="M108 236 L912 236" stroke="#1c2026" stroke-width="6" opacity=".35"/>
</svg>
"""


def render_html(query: CountQuery, countdown: Countdown, origin: str) -> str:
    name = html.escape(query.name)
    days = html.escape(countdown.days_display)
    label = html.escape(countdown.label)
    when = html.escape(countdown.readable_date)
    canonical = html.escape(page_url(origin, query), quote=True)
    image = html.escape(og_image_path(origin, query), quote=True)
    title = f"{name} · {label} {days}"
    description = f"{when} · {BRAND} countdown"
    today_class = "is-today" if countdown.status == "today" else ""
    past_class = "is-past" if countdown.status == "past" else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="theme-color" content="#0b0d10">
  <link rel="canonical" href="{canonical}">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{html.escape(BRAND)}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="{OG_WIDTH}">
  <meta property="og:image:height" content="{OG_HEIGHT}">
  <meta property="og:image:alt" content="{title}">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{html.escape(description)}">
  <meta name="twitter:image" content="{image}">
  <meta name="twitter:image:alt" content="{title}">

  <style>
    :root {{ color-scheme: dark; }}
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; min-height: 100%; }}
    body {{
      font-family: Inter, "Helvetica Neue", ui-sans-serif, system-ui, sans-serif;
      background:
        radial-gradient(1200px 500px at 50% -10%, rgba(232,33,39,.18), transparent 55%),
        linear-gradient(180deg, #141820 0%, #0b0d10 42%, #07080a 100%);
      color: #f4f6f8;
      display: grid;
      place-items: center;
      padding: 2.5rem 1.25rem;
    }}
    .listing {{
      width: min(46rem, 100%);
      background: linear-gradient(180deg, #1b2028 0%, #12151b 100%);
      border: 1px solid rgba(255,255,255,.08);
      border-radius: 1.6rem;
      overflow: hidden;
      box-shadow: 0 30px 80px rgba(0,0,0,.45);
    }}
    .top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 1.05rem 1.35rem 0;
      letter-spacing: .18em;
      text-transform: uppercase;
      font-size: .68rem;
      color: #9aa1ad;
    }}
    .badge {{
      letter-spacing: .12em;
      color: #f4f6f8;
      border: 1px solid rgba(255,255,255,.14);
      padding: .28rem .55rem;
      border-radius: 999px;
    }}
    .stage {{
      position: relative;
      padding: 1.4rem 1.4rem .4rem;
      background:
        radial-gradient(ellipse at 50% 78%, rgba(232,33,39,.22), transparent 52%),
        linear-gradient(180deg, transparent, rgba(0,0,0,.28));
    }}
    .car {{ width: 100%; height: auto; display: block; filter: drop-shadow(0 18px 24px rgba(0,0,0,.45)); }}
    .copy {{ padding: 0 1.6rem 1.7rem; }}
    h1 {{
      font-size: clamp(2.1rem, 6vw, 3.4rem);
      font-weight: 650;
      letter-spacing: -.04em;
      margin: .15rem 0 1rem;
    }}
    .stat {{
      display: grid;
      grid-template-columns: 1fr auto;
      align-items: end;
      gap: .35rem 1.2rem;
      border-top: 1px solid rgba(255,255,255,.08);
      padding-top: 1.1rem;
    }}
    .label {{
      grid-column: 1;
      text-transform: uppercase;
      letter-spacing: .18em;
      font-size: .8rem;
      font-weight: 650;
      color: #d0d5dd;
    }}
    .days {{
      grid-column: 2;
      grid-row: 1 / span 2;
      font-size: clamp(3.2rem, 11vw, 5rem);
      font-weight: 700;
      letter-spacing: -.06em;
      line-height: .85;
      align-self: center;
    }}
    .is-today .days {{ color: #7ee0a3; }}
    .is-past .days {{ color: #ff8b84; font-size: clamp(2.4rem, 8vw, 3.6rem); }}
    time {{
      grid-column: 1;
      color: #c6ccd6;
      font-size: 1.08rem;
    }}
    footer {{
      padding: .9rem 1.6rem 1.15rem;
      color: #6f7682;
      font-size: .82rem;
      border-top: 1px solid rgba(255,255,255,.06);
    }}
  </style>
</head>
<body>
  <article class="listing {today_class} {past_class}">
    <div class="top">
      <span>{html.escape(BRAND)}</span>
      <span class="badge">Inventory preview</span>
    </div>
    <div class="stage">
      {_car_svg()}
    </div>
    <div class="copy">
      <h1>{name}</h1>
      <div class="stat">
        <span class="label">{label}</span>
        <div class="days">{days}</div>
        <time datetime="{html.escape(query.date_param)}">{when}</time>
      </div>
    </div>
    <footer>Share this Date Radar countdown. The preview image matches this card.</footer>
  </article>
</body>
</html>
"""


@lru_cache(maxsize=8)
def _font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    names = {
        "regular": ("Inter-Regular.ttf", "DejaVuSans.ttf"),
        "medium": ("Inter-Medium.ttf", "DejaVuSans.ttf"),
        "semibold": ("Inter-SemiBold.ttf", "DejaVuSans-Bold.ttf"),
        "bold": ("Inter-Bold.ttf", "DejaVuSans-Bold.ttf"),
    }
    primary, fallback = names[weight]
    for folder in (FONT_DIR, FALLBACK_FONT_DIR):
        path = folder / primary
        if path.exists():
            return ImageFont.truetype(str(path), size)
        path = folder / fallback
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def _fit_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> str:
    if draw.textlength(text, font=font) <= max_width:
        return text
    ellipsis = "…"
    trimmed = text
    while trimmed and draw.textlength(trimmed + ellipsis, font=font) > max_width:
        trimmed = trimmed[:-1]
    return (trimmed + ellipsis) if trimmed else ellipsis


def _cubic(p0, p1, p2, p3, steps: int = 18) -> list[tuple[float, float]]:
    points = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
        points.append((x, y))
    return points


def _map_svg(points, box: tuple[int, int, int, int], view=(980.0, 360.0)):
    x0, y0, x1, y1 = box
    sx = (x1 - x0) / view[0]
    sy = (y1 - y0) / view[1]
    return [(x0 + x * sx, y0 + y * sy) for x, y in points]


def _draw_car(img: Image.Image, box: tuple[int, int, int, int]) -> None:
    """Same side-profile EV geometry as the HTML SVG, sampled onto the OG canvas."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0

    halo = _map_svg([(100, 318), (880, 340)], box)
    (hx0, hy0), (hx1, hy1) = halo[0], halo[1]
    draw.ellipse([hx0, hy0 - 8, hx1, hy1 + 8], fill=(232, 33, 39, 52))
    glow = _map_svg([(190, 322), (790, 338)], box)
    draw.ellipse([glow[0][0], glow[0][1], glow[1][0], glow[1][1]], fill=(255, 255, 255, 28))

    body_svg = (
        _cubic((108, 236), (142, 236), (160, 184), (208, 170))
        + [(312, 154)]
        + _cubic((312, 154), (354, 104), (428, 82), (502, 80))
        + [(618, 84)]
        + _cubic((618, 84), (698, 90), (758, 134), (802, 170))
        + [(880, 184)]
        + _cubic((880, 184), (910, 188), (922, 212), (912, 236))
    )
    draw.polygon(_map_svg(body_svg, box), fill=(214, 220, 228, 255))

    glass_svg = (
        [(330, 154), (392, 96)]
        + _cubic((392, 96), (430, 84), (470, 80), (502, 80))
        + [(612, 84)]
        + _cubic((612, 84), (668, 88), (710, 112), (742, 140))
        + [(802, 170), (318, 170)]
    )
    draw.polygon(_map_svg(glass_svg, box), fill=(90, 130, 160, 235))

    highlight = _map_svg(
        [(392, 96), (404, 148), (742, 148), (742, 140), (612, 84), (502, 80)],
        box,
    )
    draw.polygon(highlight, fill=(215, 230, 244, 70))

    tail = _map_svg([(860, 198), (892, 204), (888, 220), (854, 216)], box)
    draw.polygon(tail, fill=(255, 77, 46, 255))
    head = _map_svg([(200, 198), (168, 206), (172, 218), (206, 212)], box)
    draw.polygon(head, fill=(244, 247, 255, 230))

    scale = min(w / 980.0, h / 360.0)
    for cx, cy in ((300, 236), (720, 236)):
        wx, wy = _map_svg([(cx, cy)], box)[0]
        r = 52 * scale
        draw.ellipse([wx - r, wy - r, wx + r, wy + r], fill=(18, 20, 26, 255))
        draw.ellipse(
            [wx - r * 0.65, wy - r * 0.65, wx + r * 0.65, wy + r * 0.65],
            outline=(197, 204, 214, 255),
            width=max(3, int(r * 0.12)),
        )
        draw.ellipse(
            [wx - r * 0.22, wy - r * 0.22, wx + r * 0.22, wy + r * 0.22],
            fill=(10, 12, 16, 255),
        )

    img.alpha_composite(overlay)


def render_png(query: CountQuery, countdown: Countdown) -> bytes:
    scale = 2
    w, h = OG_WIDTH * scale, OG_HEIGHT * scale
    img = Image.new("RGBA", (w, h), (11, 13, 16, 255))
    draw = ImageDraw.Draw(img)

    top, bottom = (18, 22, 30), (8, 9, 12)
    for y in range(h):
        t = y / (h - 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)) + (255,)
        draw.line([(0, y), (w, y)], fill=color)

    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse(
        [w * 0.18, h * 0.42, w * 0.98, h * 1.12],
        fill=(232, 33, 39, 58),
    )
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)))

    brand_font = _font("medium", 28 * scale)
    name_font = _font("bold", 72 * scale)
    label_font = _font("medium", 26 * scale)
    days_font = _font("bold", 118 * scale)
    date_font = _font("regular", 32 * scale)
    badge_font = _font("medium", 22 * scale)

    pad = 72 * scale
    draw.text((pad, 56 * scale), BRAND.upper(), font=brand_font, fill=(168, 174, 184, 255))
    badge = "INVENTORY PREVIEW"
    badge_w = draw.textlength(badge, font=badge_font)
    bx = w - pad - badge_w
    draw.rounded_rectangle(
        [bx - 18, 48 * scale, w - pad + 18, 48 * scale + 44 * scale],
        radius=22 * scale,
        outline=(255, 255, 255, 40),
        width=2,
    )
    draw.text((bx, 58 * scale), badge, font=badge_font, fill=(236, 239, 243, 255))

    name = _fit_text(draw, query.name, name_font, w - pad * 2)
    draw.text((pad, 120 * scale), name, font=name_font, fill=(244, 246, 248, 255))

    _draw_car(img, (int(w * 0.38), int(h * 0.22), int(w * 0.98), int(h * 0.86)))

    label = countdown.label.upper()
    days = countdown.days_display
    days_color = (244, 246, 248, 255)
    if countdown.status == "today":
        days_color = (126, 224, 163, 255)
    elif countdown.status == "past":
        days_color = (255, 139, 132, 255)

    draw.text((pad, 430 * scale), label, font=label_font, fill=(154, 161, 173, 255))
    draw.text((pad, 468 * scale), days, font=days_font, fill=days_color)
    draw.text((pad, 590 * scale), countdown.readable_date, font=date_font, fill=(198, 204, 214, 255))

    rgb = img.convert("RGB").resize((OG_WIDTH, OG_HEIGHT), Image.Resampling.LANCZOS)
    buf = BytesIO()
    rgb.save(buf, format="PNG", optimize=True)
    return buf.getvalue()
