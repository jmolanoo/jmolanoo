#!/usr/bin/env python3
"""Generador de todos los assets SVG animados y redondeados para jmolanoo/jmolanoo (v6).

Paleta maestra:
  - Deep Ocean Teal : #00687a
  - Pine Teal       : #11676a
  - Turquoise Cyan  : #1cabb0
  - Ice Aqua Mint   : #a7eff1
  - Void Base       : #060d10 / #091317
"""

from __future__ import annotations

import base64
import html
from pathlib import Path
from typing import Dict, List, Tuple

C_VOID = "#060d10"
C_CARD = "#091317"
C_PILL = "#0c1d23"
C_TEAL = "#00687a"
C_PINE = "#11676a"
C_CYAN = "#1cabb0"
C_AQUA = "#a7eff1"
C_TEXT = "#f2fbfc"
C_MUTED = "#9ecad0"
C_BORDER = "#13343b"

ROOT = Path("/home/molano/Perfil_Profesional/GitHub/jmolanoo")
ASSETS = ROOT / "assets" / "v7"
CARDS_DIR = ROOT / "assets" / "v8"
PREVIEWS = ROOT / "assets" / "previews"
LOGOS = ROOT / "assets" / "logos"


def est_w(text: str, char_w: float = 7.2) -> int:
    return max(44, int(round(len(text) * char_w)))


def render_shimmer_pill(
    clip_id: str,
    x: float,
    y: float,
    pw: int,
    ph: int,
    rx: int,
    fill: str,
    fill_opacity: str,
    stroke: str,
    stroke_opacity: str,
    text: str,
    font_family: str,
    font_size: str,
    text_color: str,
    delay: str,
    dur: str = "4.8s",
) -> str:
    safe_txt = html.escape(text, quote=True)
    text_x = pw / 2.0
    return (
        f'<g transform="translate({x:.1f}, {y:.1f})">\n'
        f'  <defs>\n'
        f'    <clipPath id="{clip_id}">\n'
        f'      <rect width="{pw}" height="{ph}" rx="{rx}" ry="{rx}"/>\n'
        f'    </clipPath>\n'
        f'  </defs>\n'
        f'  <g clip-path="url(#{clip_id})">\n'
        f'    <rect width="{pw}" height="{ph}" rx="{rx}" fill="{fill}" fill-opacity="{fill_opacity}"/>\n'
        f'    <polygon points="-45,0 -15,0 -35,{ph} -65,{ph}" fill="{C_AQUA}" opacity="0.24">\n'
        f'      <animateTransform attributeName="transform" type="translate" '
        f'values="-20 0;{pw + 85} 0;{pw + 85} 0" keyTimes="0;0.42;1" '
        f'dur="{dur}" begin="{delay}" repeatCount="indefinite"/>\n'
        f'    </polygon>\n'
        f'  </g>\n'
        f'  <rect width="{pw}" height="{ph}" rx="{rx}" fill="none" stroke="{stroke}" stroke-opacity="{stroke_opacity}" stroke-width="1.2"/>\n'
        f'  <text x="{text_x:.1f}" y="{ph / 2 + 4.3:.1f}" text-anchor="middle" '
        f'font-family="{font_family}" font-size="{font_size}" font-weight="600" fill="{text_color}">{safe_txt}</text>\n'
        f'</g>'
    )


def build_pixel_terminal(x: int, y: int) -> str:
    """Simbolo de terminal pixel-art (>_ en ventana compacta, ~38x34px)."""
    u = 3  # 13x11 celdas = 39x33 px
    cells: List[Tuple[int, int, int, int, str]] = [
        # Marco ventana pixel-art
        (1, 0, 11, 1, C_CYAN),
        (0, 1, 1, 9, C_CYAN),
        (12, 1, 1, 9, C_CYAN),
        (1, 10, 11, 1, C_CYAN),
        # Fondo oscuro interno + barra superior
        (1, 1, 11, 9, C_VOID),
        (1, 1, 11, 2, "#0d2b33"),
        (2, 1, 1, 1, C_AQUA),
        (4, 1, 1, 1, C_CYAN),
        # Simbolo ">" en pixel-art
        (2, 4, 1, 1, C_AQUA),
        (3, 5, 1, 1, C_AQUA),
        (4, 6, 1, 1, "#ffffff"),
        (3, 7, 1, 1, C_AQUA),
        (2, 8, 1, 1, C_AQUA),
        # Simbolo "_" parpadeante en pixel-art
    ]
    rects = "\n    ".join(
        f'<rect x="{cx * u}" y="{cy * u}" width="{cw * u}" height="{ch * u}" fill="{col}"/>'
        for cx, cy, cw, ch, col in cells
    )
    return (
        f'<g transform="translate({x}, {y})" shape-rendering="crispEdges">\n'
        f'    {rects}\n'
        f'    <rect x="{6 * u}" y="{8 * u}" width="{4 * u}" height="{u}" fill="{C_AQUA}">\n'
        f'      <animate attributeName="opacity" values="1;0.15;1" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/>\n'
        f'    </rect>\n'
        f'</g>'
    )


def build_hero_main() -> str:
    w, h, r = 1200, 355, 22
    gif_file = PREVIEWS / "fondo-espacial.gif"
    if not gif_file.exists():
        raise FileNotFoundError(f"GIF de fondo no encontrado: {gif_file}")
    gif_b64 = base64.b64encode(gif_file.read_bytes()).decode("ascii")
    gif_uri = f"data:image/gif;base64,{gif_b64}"

    # Barra unificada grande (rx=10) con los 4 iconos restaurados + divisores + shimmer
    specs = [
        ("Software Architecture", "M4 6h16M4 12h16M4 18h10"),
        ("Full-Stack Development", "M3 5h18v12H3zM8 21h8"),
        ("AI Integration", "M12 3v4M12 17v4M4.9 6.9l2.8 2.8M16.3 14.3l2.8 2.8M3 12h4M17 12h4"),
        ("Problem Solving", "M9.5 19h5M10 22h4M12 3a6 6 0 0 0-3.5 10.9c.7.6 1 1.3 1 2.1h5c0-.8.3-1.5 1-2.1A6 6 0 0 0 12 3z"),
    ]
    bar_w = 888
    bar_h = 38
    bar_x = (w - bar_w) / 2.0
    bar_y = 190
    seg_w = bar_w / len(specs)

    spec_items_svg: List[str] = []
    for idx, (label, icon_d) in enumerate(specs):
        seg_x = seg_w * idx
        est_txt_w = len(label) * 6.8
        icon_w = 18
        total_inner = icon_w + 6 + est_txt_w
        ix = seg_x + (seg_w - total_inner) / 2.0
        tx = ix + icon_w + 6 + est_txt_w / 2.0

        spec_items_svg.append(
            f'<g transform="translate({ix:.1f}, 11) scale(0.67)" fill="none" stroke="{C_AQUA}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{icon_d}"/></g>'
        )
        spec_items_svg.append(
            f'<text x="{tx:.1f}" y="23.5" text-anchor="middle" '
            f'font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" '
            f'font-size="12.2" font-weight="600" fill="{C_TEXT}">{html.escape(label, quote=True)}</text>'
        )
        if idx < len(specs) - 1:
            dx = seg_w * (idx + 1)
            spec_items_svg.append(
                f'<line x1="{dx:.1f}" y1="9" x2="{dx:.1f}" y2="{bar_h - 9}" '
                f'stroke="{C_CYAN}" stroke-opacity="0.45" stroke-width="1.2"/>'
            )

    unified_spec_bar = f'''<g transform="translate({bar_x:.1f}, {bar_y})">
    <defs>
      <clipPath id="heroUnifiedBarClip">
        <rect width="{bar_w}" height="{bar_h}" rx="10" ry="10"/>
      </clipPath>
    </defs>
    <g clip-path="url(#heroUnifiedBarClip)">
      <rect width="{bar_w}" height="{bar_h}" rx="10" fill="{C_PILL}" fill-opacity="0.84"/>
      <polygon points="-70,0 -20,0 -50,{bar_h} -100,{bar_h}" fill="{C_AQUA}" opacity="0.20">
        <animateTransform attributeName="transform" type="translate"
          values="-20 0;{bar_w + 110} 0;{bar_w + 110} 0" keyTimes="0;0.48;1"
          dur="5.5s" repeatCount="indefinite"/>
      </polygon>
    </g>
    <rect width="{bar_w}" height="{bar_h}" rx="10" fill="none" stroke="{C_CYAN}" stroke-opacity="0.72" stroke-width="1.3"/>
    {''.join(spec_items_svg)}
  </g>'''

    # Pills inferiores (rx=7 de v4, sin punto/vineta, con shimmer)
    tech_pills = ["Java", "Spring Boot", "React", "Node.js", "Databases", "Docker"]
    tech_items: List[Tuple[str, int]] = [(t, est_w(t, 7.5) + 28) for t in tech_pills]
    gap2 = 12
    total_w2 = sum(item[1] for item in tech_items) + gap2 * (len(tech_items) - 1)
    tx = (w - total_w2) / 2.0
    tech_svg: List[str] = []
    for idx, (lbl, pw) in enumerate(tech_items):
        tech_svg.append(
            render_shimmer_pill(
                clip_id=f"heroTechClip_{idx}",
                x=tx,
                y=248,
                pw=pw,
                ph=33,
                rx=7,
                fill=C_VOID,
                fill_opacity="0.82",
                stroke=C_CYAN,
                stroke_opacity="0.68",
                text=lbl,
                font_family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace",
                font_size="12",
                text_color=C_AQUA,
                delay=f"{idx * 0.45:.2f}s",
                dur="4.4s",
            )
        )
        tx += pw + gap2

    terminal_svg = build_pixel_terminal(384, 72)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jairo Molano — Software Engineering · Software Development">
  <defs>
    <style>
      .border-shimmer {{ animation: shimmerRun 9s linear infinite; }}
      @keyframes shimmerRun {{
        0% {{ stroke-dashoffset: 900; opacity: 0.55; }}
        50% {{ opacity: 0.95; }}
        100% {{ stroke-dashoffset: 0; opacity: 0.55; }}
      }}
    </style>

    <clipPath id="heroClip">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}"/>
    </clipPath>

    <!-- Scrim suavizado para dejar el fondo espacial ligeramente mas claro -->
    <linearGradient id="heroScrim" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{C_VOID}" stop-opacity="0.20"/>
      <stop offset="50%" stop-color="{C_VOID}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{C_VOID}" stop-opacity="0.38"/>
    </linearGradient>

    <radialGradient id="centerReadability" cx="50%" cy="46%" r="52%">
      <stop offset="0%" stop-color="{C_VOID}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{C_VOID}" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="tealFlow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C_TEAL}">
        <animate attributeName="stop-color" values="{C_TEAL};{C_CYAN};{C_AQUA};{C_TEAL}" dur="8s" repeatCount="indefinite"/>
      </stop>
      <stop offset="50%" stop-color="{C_CYAN}">
        <animate attributeName="stop-color" values="{C_CYAN};{C_AQUA};{C_PINE};{C_CYAN}" dur="8s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="{C_AQUA}">
        <animate attributeName="stop-color" values="{C_AQUA};{C_TEAL};{C_CYAN};{C_AQUA}" dur="8s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>
  </defs>

  <g clip-path="url(#heroClip)">
    <image href="{gif_uri}" x="0" y="0" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="{w}" height="{h}" fill="url(#heroScrim)"/>
    <rect width="{w}" height="{h}" fill="url(#centerReadability)"/>
  </g>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect class="border-shimmer" x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#tealFlow)" stroke-width="1.8" stroke-dasharray="220 680"/>

  <!-- Terminal pixel-art + Titulo principal centrado -->
  {terminal_svg}
  <text x="450" y="104" text-anchor="start" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="48" font-weight="800" letter-spacing="0.4" fill="{C_TEXT}">Jairo Molano</text>

  <text x="600" y="144" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace" font-size="13.5" font-weight="600" letter-spacing="1.2" fill="{C_AQUA}">Software Engineering  ·  Software Development  ·  Problem Solving  ·  AI Integration</text>

  <line x1="280" y1="168" x2="920" y2="168" stroke="url(#tealFlow)" stroke-opacity="0.55" stroke-width="1.2"/>

  {unified_spec_bar}
  {''.join(tech_svg)}
</svg>
'''


def build_about_planet() -> str:
    """Planeta pixel-art animado con fondo transparente en paleta del GIF espacial."""
    pal: Dict[str, str] = {
        "D": "#0d2530",
        "T": "#13505b",
        "C": "#1c7c8c",
        "B": "#2c99a8",
        "M": "#4cb89f",
        "G": "#64d2b4",
        "A": "#a7eff1",
        "L": "#e0fbfc",
    }

    cx, cy, rad = 13.5, 13.5, 6.2
    ring_back: List[Tuple[int, int, str]] = []
    ring_front: List[Tuple[int, int, str]] = []
    for gx in range(3, 25):
        for gy in range(4, 24):
            dx = gx - cx
            dy = gy - cy
            rx_rot = dx * 0.91 - dy * 0.41
            ry_rot = dx * 0.41 + dy * 0.91
            ell = (rx_rot / 10.6) ** 2 + (ry_rot / 2.7) ** 2
            in_sphere = (dx * dx + dy * dy) <= (rad * rad)
            if 0.66 <= ell <= 1.18:
                col = "L" if rx_rot < -3 else ("A" if ell < 0.92 else ("M" if rx_rot < 4 else "C"))
                if ry_rot < 0 and in_sphere:
                    continue
                if ry_rot < 0:
                    ring_back.append((gx, gy, col))
                else:
                    ring_front.append((gx, gy, col))

    sphere_pixels: List[Tuple[int, int, str]] = []
    for gx in range(6, 22):
        for gy in range(6, 22):
            dx = gx - cx
            dy = gy - cy
            dist2 = dx * dx + dy * dy
            if dist2 <= rad * rad:
                light = -dx * 0.55 - dy * 0.65
                band = (gx + gy * 2) % 5 == 0
                if dist2 > (rad - 0.95) ** 2 and dx + dy > 2:
                    col = "D"
                elif light > 4.2:
                    col = "L"
                elif light > 2.2:
                    col = "A" if not band else "G"
                elif light > 0.2:
                    col = "G" if band else "M"
                elif light > -2.0:
                    col = "B" if not band else "C"
                elif light > -4.0:
                    col = "C" if not band else "T"
                else:
                    col = "T" if dist2 < (rad - 1.2) ** 2 else "D"
                sphere_pixels.append((gx, gy, col))

    px_size = 7
    ox, oy = 14, 14

    def to_rects(plist: List[Tuple[int, int, str]]) -> str:
        return "\n    ".join(
            f'<rect x="{ox + gx * px_size}" y="{oy + gy * px_size}" width="{px_size}" height="{px_size}" fill="{pal[c]}"/>'
            for gx, gy, c in plist
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="224" height="224" viewBox="0 0 224 224" shape-rendering="crispEdges" role="img" aria-label="Pixel Art Animated Space Planet">
  <defs>
    <style>
      .planet-bob {{ animation: pxBob 4.8s steps(6, end) infinite; }}
      .px-star-a {{ animation: pxTwinkle 2.4s steps(3, end) infinite; }}
      .px-star-b {{ animation: pxTwinkle 3.1s steps(3, end) infinite 0.9s; }}
      @keyframes pxBob {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-6px); }}
      }}
      @keyframes pxTwinkle {{
        0%, 100% {{ opacity: 0.25; }}
        50% {{ opacity: 1; }}
      }}
    </style>
  </defs>

  <g class="planet-bob">
    {to_rects(ring_back)}
    {to_rects(sphere_pixels)}
    {to_rects(ring_front)}

    <g class="px-star-a" fill="#e0fbfc">
      <rect x="35" y="42" width="5" height="5"/>
      <rect x="30" y="47" width="5" height="5"/>
      <rect x="35" y="47" width="5" height="5" fill="#f4f9d8"/>
      <rect x="40" y="47" width="5" height="5"/>
      <rect x="35" y="52" width="5" height="5"/>
    </g>
    <g class="px-star-b" fill="#a7eff1">
      <rect x="176" y="48" width="5" height="5"/>
      <rect x="171" y="53" width="5" height="5"/>
      <rect x="176" y="53" width="5" height="5" fill="#e0fbfc"/>
      <rect x="181" y="53" width="5" height="5"/>
      <rect x="176" y="58" width="5" height="5"/>
    </g>

    <g>
      <rect x="28" y="156" width="10" height="10" fill="#a7eff1"/>
      <rect x="30" y="158" width="4" height="4" fill="#e0fbfc"/>
      <animateTransform attributeName="transform" type="translate"
        values="0 0;142 -96;0 0" dur="8s" calcMode="discrete" repeatCount="indefinite"/>
    </g>
  </g>
</svg>
'''


def build_social_pill(
    clip_id: str,
    label: str,
    brand_glow: str,
    logo_svg: str,
    width: int,
    delay: str,
) -> str:
    """Pill bien redondeada en capsula (rx=22) con logo oficial original a color + shimmer."""
    h = 44
    r = 22
    safe = html.escape(label, quote=True)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}" role="img" aria-label="{safe}">
  <defs>
    <style>
      .pill-border {{ animation: pillShimmer 4.5s ease-in-out infinite; animation-delay: {delay}; }}
      @keyframes pillShimmer {{
        0%, 100% {{ stroke-opacity: 0.45; }}
        50% {{ stroke-opacity: 0.95; }}
      }}
    </style>
    <clipPath id="{clip_id}">
      <rect x="1.5" y="1.5" width="{width - 3}" height="{h - 3}" rx="{r}" ry="{r}"/>
    </clipPath>
    <radialGradient id="pillGlow" cx="16%" cy="50%" r="65%">
      <stop offset="0%" stop-color="{brand_glow}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{C_TEAL}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pillStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{brand_glow}"/>
      <stop offset="55%" stop-color="{C_CYAN}"/>
      <stop offset="100%" stop-color="{C_AQUA}"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#{clip_id})">
    <rect x="1.5" y="1.5" width="{width - 3}" height="{h - 3}" rx="{r}" fill="{C_CARD}"/>
    <rect x="1.5" y="1.5" width="{width - 3}" height="{h - 3}" rx="{r}" fill="url(#pillGlow)"/>
    <polygon points="-50,0 -15,0 -35,{h} -70,{h}" fill="{C_AQUA}" opacity="0.22">
      <animateTransform attributeName="transform" type="translate"
        values="-20 0;{width + 90} 0;{width + 90} 0" keyTimes="0;0.45;1"
        dur="4.8s" begin="{delay}" repeatCount="indefinite"/>
    </polygon>
  </g>
  <rect class="pill-border" x="1.5" y="1.5" width="{width - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#pillStroke)" stroke-width="1.6"/>

  {logo_svg}
  <text x="{42 + (width - 50) / 2:.1f}" y="27" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="14" font-weight="600" fill="{C_TEXT}">{safe}</text>
</svg>
'''


def build_project_card(
    card_key: str,
    title: str,
    category: str,
    desc_lines: Tuple[str, str],
    tags: List[str],
    repo_handle: str,
    gif_file: Path,
    logo_file: Path,
) -> str:
    """Tarjeta de proyecto redondeada (v8) con GIF en vivo, logo oficial y estetica teal/aqua."""
    w, h, r = 580, 504, 22
    if not gif_file.exists():
        raise FileNotFoundError(f"GIF requerido no encontrado: {gif_file}")
    if not logo_file.exists():
        raise FileNotFoundError(f"Logo requerido no encontrado: {logo_file}")

    gif_b64 = base64.b64encode(gif_file.read_bytes()).decode("ascii")
    gif_uri = f"data:image/gif;base64,{gif_b64}"
    logo_b64 = base64.b64encode(logo_file.read_bytes()).decode("ascii")
    logo_uri = f"data:image/png;base64,{logo_b64}"

    safe_title = html.escape(title, quote=True)
    safe_cat = html.escape(category, quote=True)
    safe_line1 = html.escape(desc_lines[0], quote=True)
    safe_line2 = html.escape(desc_lines[1], quote=True)
    safe_handle = html.escape(repo_handle, quote=True)

    cat_w = int(len(category) * 6.4 + 22)
    cat_x = 560 - cat_w

    # Pills rx=7 con shimmer
    tag_x = 20
    tag_y = 419
    tags_svg: List[str] = []
    for tidx, t in enumerate(tags):
        tw = est_w(t, 7.0) + 22
        if tag_x + tw > w - 20:
            break
        tags_svg.append(
            render_shimmer_pill(
                clip_id=f"tagClip_{card_key}_{tidx}",
                x=tag_x,
                y=tag_y,
                pw=tw,
                ph=26,
                rx=7,
                fill=C_PILL,
                fill_opacity="0.95",
                stroke=C_TEAL,
                stroke_opacity="0.95",
                text=t,
                font_family="ui-monospace, JetBrains Mono, monospace",
                font_size="10.5",
                text_color=C_AQUA,
                delay=f"{tidx * 0.4:.2f}s",
                dur="5.0s",
            )
        )
        tag_x += tw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{safe_title}">
  <defs>
    <clipPath id="cardClip_{card_key}">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}"/>
    </clipPath>

    <clipPath id="gifClip_{card_key}">
      <rect x="14" y="14" width="552" height="302" rx="14" ry="14"/>
    </clipPath>

    <linearGradient id="cardBg_{card_key}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_CARD}"/>
      <stop offset="100%" stop-color="#06191e"/>
    </linearGradient>

    <radialGradient id="glowTL_{card_key}" cx="12%" cy="8%" r="55%">
      <stop offset="0%" stop-color="{C_TEAL}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{C_TEAL}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="glowBR_{card_key}" cx="90%" cy="92%" r="55%">
      <stop offset="0%" stop-color="{C_CYAN}" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="{C_CYAN}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <g clip-path="url(#cardClip_{card_key})">
    <rect width="{w}" height="{h}" fill="url(#cardBg_{card_key})"/>
    <rect width="{w}" height="{h}" fill="url(#glowTL_{card_key})"/>
    <rect width="{w}" height="{h}" fill="url(#glowBR_{card_key})"/>

    <!-- Marco interior redondeado para el GIF en vivo -->
    <g clip-path="url(#gifClip_{card_key})">
      <rect x="14" y="14" width="552" height="302" fill="{C_VOID}"/>
      <image href="{gif_uri}" x="14" y="14" width="552" height="302" preserveAspectRatio="xMidYMid slice"/>
    </g>
    <rect x="14" y="14" width="552" height="302" rx="14" fill="none" stroke="{C_CYAN}" stroke-opacity="0.34" stroke-width="1"/>

    <!-- Badge LIVE superior derecho -->
    <rect x="498" y="24" width="56" height="22" rx="11" fill="{C_VOID}" fill-opacity="0.78" stroke="{C_AQUA}" stroke-opacity="0.45" stroke-width="1"/>
    <circle cx="511" cy="35" r="3" fill="{C_AQUA}">
      <animate attributeName="opacity" values="1;0.35;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="533" y="38.5" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, monospace" font-size="9.5" font-weight="700" letter-spacing="0.6" fill="{C_TEXT}">LIVE</text>
  </g>

  <!-- Borde doble estatico acorde a v7 -->
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="{C_CYAN}" stroke-opacity="0.28" stroke-width="1"/>

  <!-- Fila de encabezado: logo glass + titulo + categoria -->
  <rect x="20" y="330" width="36" height="36" rx="10" fill="{C_PILL}" stroke="{C_CYAN}" stroke-opacity="0.45" stroke-width="1"/>
  <image href="{logo_uri}" x="26" y="336" width="24" height="24" preserveAspectRatio="xMidYMid meet"/>
  <text x="68" y="355" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="21" font-weight="800" fill="{C_TEXT}">{safe_title}</text>

  <rect x="{cat_x}" y="337" width="{cat_w}" height="22" rx="11" fill="{C_PILL}" stroke="{C_BORDER}" stroke-width="1"/>
  <text x="{cat_x + cat_w / 2:.1f}" y="351.3" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, monospace" font-size="9.8" font-weight="600" fill="{C_MUTED}">{safe_cat}</text>

  <!-- Descripcion limpia de 2 lineas -->
  <text x="20" y="385" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="500" fill="{C_MUTED}">{safe_line1}</text>
  <text x="20" y="403" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="500" fill="{C_MUTED}">{safe_line2}</text>

  {''.join(tags_svg)}

  <!-- Fila inferior de accion -->
  <rect x="20" y="456" width="172" height="34" rx="10" fill="{C_AQUA}"/>
  <text x="106" y="477" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="700" fill="{C_VOID}">View Repository  ↗</text>

  <text x="480" y="477" text-anchor="end" font-family="ui-monospace, JetBrains Mono, monospace" font-size="11" font-weight="500" fill="#6ea3aa">{safe_handle}</text>

  <rect x="492" y="458" width="30" height="30" rx="8" fill="{C_PILL}" stroke="{C_BORDER}" stroke-width="1"/>
  <text x="507" y="477" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" font-weight="700" fill="{C_MUTED}">&lt;/&gt;</text>
  <rect x="530" y="458" width="30" height="30" rx="8" fill="{C_PILL}" stroke="{C_AQUA}" stroke-opacity="0.65" stroke-width="1"/>
  <text x="545" y="477" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{C_AQUA}">↗</text>
</svg>
'''


def build_stack_rocket_pixel_art() -> str:
    """Cohete espacial pixel-art animado a la izquierda dentro de la tarjeta STACK."""
    # Grid 18x22 en celda 7px (~126x154)
    u = 7
    grid = [
        "........AA........",
        ".......ALL........",
        ".......ALA........",
        "......AALLA.......",
        "......ACCCA.......",
        ".....ACCLLCA......",
        ".....ACLAACA......",
        ".....ACCCCCA......",
        ".....ATTTCCA......",
        "....CATTTCCAC.....",
        "....CATTTCCAC.....",
        "...CCATTTCCACC....",
        "...CCTTTTCCCTC....",
        "..CC.TTTTCC..CC...",
        "..C..TTTTCC...C...",
        ".....T.TT.T.......",
        "......AAAA........",
    ]
    cmap: Dict[str, str] = {
        "A": "#a7eff1",
        "L": "#e0fbfc",
        "C": "#1cabb0",
        "T": "#00687a",
    }
    rects: List[str] = []
    for gy, row in enumerate(grid):
        for gx, ch in enumerate(row):
            if ch in cmap:
                rects.append(
                    f'<rect x="{gx * u}" y="{gy * u}" width="{u}" height="{u}" fill="{cmap[ch]}"/>'
                )

    return f'''<g transform="translate(52, 34)" shape-rendering="crispEdges">
    <g class="rocket-bob">
      {''.join(rects)}
      <!-- Propulsor pixel-art animado -->
      <g class="rocket-flame">
        <rect x="{7 * u}" y="{17 * u}" width="{4 * u}" height="{u}" fill="#f4f9d8"/>
        <rect x="{7 * u}" y="{18 * u}" width="{4 * u}" height="{u}" fill="#a7eff1"/>
        <rect x="{8 * u}" y="{19 * u}" width="{2 * u}" height="{u}" fill="#1cabb0"/>
        <rect x="{8 * u}" y="{20 * u}" width="{u}" height="{u}" fill="#00687a"/>
      </g>
    </g>
    <!-- Estrellitas pixel-art alrededor -->
    <rect x="6" y="18" width="5" height="5" fill="#e0fbfc">
      <animate attributeName="opacity" values="0.2;1;0.2" dur="2.1s" calcMode="discrete" repeatCount="indefinite"/>
    </rect>
    <rect x="122" y="28" width="5" height="5" fill="#a7eff1">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.7s" calcMode="discrete" repeatCount="indefinite"/>
    </rect>
    <rect x="116" y="128" width="5" height="5" fill="#64d2b4">
      <animate attributeName="opacity" values="0.3;0.95;0.3" dur="2.4s" calcMode="discrete" repeatCount="indefinite"/>
    </rect>
  </g>'''


def build_stack_showcase() -> str:
    """Tarjeta STACK con fondo mesh blur multi-tono dinamico y pixel-art a la izquierda."""
    w, h, r = 1200, 236, 22
    row1 = ["Java", "Spring Boot", "Spring Security", "React", "Node.js", "Databases"]
    row2 = ["Docker", "Tailwind CSS", "REST APIs", "Git & GitHub", "AI Integration"]
    center_x = 690.0  # Centrado equilibrado dejando espacio al pixel-art izquierdo

    def render_row(items: List[str], y: int, prefix: str, base_delay: float) -> str:
        sized = [(lbl, est_w(lbl, 7.6) + 34) for lbl in items]
        gap = 12
        tot = sum(x[1] for x in sized) + gap * (len(sized) - 1)
        cx = center_x - tot / 2.0
        out: List[str] = []
        for idx, (lbl, pw) in enumerate(sized):
            out.append(
                render_shimmer_pill(
                    clip_id=f"{prefix}_{idx}",
                    x=cx,
                    y=y,
                    pw=pw,
                    ph=38,
                    rx=9,
                    fill=C_CARD,
                    fill_opacity="0.72",
                    stroke=C_AQUA,
                    stroke_opacity="0.48",
                    text=lbl,
                    font_family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif",
                    font_size="13.5",
                    text_color=C_TEXT,
                    delay=f"{base_delay + idx * 0.45:.2f}s",
                    dur="5.2s",
                )
            )
            cx += pw + gap
        return "\n  ".join(out)

    rocket_svg = build_stack_rocket_pixel_art()

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Main Tech Stack">
  <defs>
    <style>
      .stack-rim {{ animation: stackRim 9s linear infinite; }}
      .rocket-bob {{ animation: rBob 4.2s steps(6, end) infinite; }}
      .rocket-flame {{ animation: rFlame 0.6s steps(2, end) infinite; }}
      @keyframes stackRim {{
        0% {{ stroke-dashoffset: 800; opacity: 0.4; }}
        50% {{ opacity: 0.85; }}
        100% {{ stroke-dashoffset: 0; opacity: 0.4; }}
      }}
      @keyframes rBob {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-6px); }}
      }}
      @keyframes rFlame {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.5; }}
      }}
    </style>

    <clipPath id="stackClip">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}"/>
    </clipPath>

    <filter id="stackBlur" x="-35%" y="-35%" width="170%" height="170%">
      <feGaussianBlur stdDeviation="62"/>
    </filter>

    <linearGradient id="stackBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050b12"/>
      <stop offset="50%" stop-color="#091520"/>
      <stop offset="100%" stop-color="#071d22"/>
    </linearGradient>

    <linearGradient id="stackRimGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C_TEAL}"/>
      <stop offset="35%" stop-color="#11676a"/>
      <stop offset="70%" stop-color="{C_CYAN}"/>
      <stop offset="100%" stop-color="{C_AQUA}"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#stackClip)">
    <rect width="{w}" height="{h}" fill="url(#stackBg)"/>

    <!-- Mesh blur multi-tono revuelto y animado dentro de la paleta teal/aqua -->
    <ellipse cx="180" cy="185" rx="260" ry="130" fill="#0a4f5c" opacity="0.48" filter="url(#stackBlur)">
      <animate attributeName="cx" values="180;310;180" dur="13s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="185;120;185" dur="11s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="470" cy="50" rx="240" ry="120" fill="#11676a" opacity="0.44" filter="url(#stackBlur)">
      <animate attributeName="cx" values="470;620;470" dur="10s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="760" cy="195" rx="280" ry="130" fill="#4cb89f" opacity="0.32" filter="url(#stackBlur)">
      <animate attributeName="cx" values="760;630;760" dur="12s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="1040" cy="70" rx="260" ry="130" fill="{C_CYAN}" opacity="0.38" filter="url(#stackBlur)">
      <animate attributeName="cx" values="1040;900;1040" dur="11s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="590" cy="125" rx="220" ry="95" fill="{C_TEAL}" opacity="0.42" filter="url(#stackBlur)"/>
  </g>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect class="stack-rim" x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#stackRimGrad)" stroke-width="1.6" stroke-dasharray="200 600"/>

  <!-- Pixel-art a la izquierda -->
  {rocket_svg}

  <text x="{center_x:.0f}" y="54" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace" font-size="13" font-weight="700" letter-spacing="6" fill="{C_AQUA}">STACK</text>

  {render_row(row1, 84, "stackR1", 0.0)}
  {render_row(row2, 138, "stackR2", 0.35)}
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    (ASSETS / "hero-main.svg").write_text(build_hero_main(), encoding="utf-8")
    (ASSETS / "about-planet.svg").write_text(build_about_planet(), encoding="utf-8")
    (ASSETS / "stack-showcase.svg").write_text(build_stack_showcase(), encoding="utf-8")

    linkedin_logo = (
        '<g transform="translate(15, 11) scale(0.92)">'
        '<path fill="#0A66C2" d="M20.45 2H3.55A1.55 1.55 0 0 0 2 3.55v16.9A1.55 1.55 0 0 0 3.55 22h16.9A1.55 1.55 0 0 0 22 20.45V3.55A1.55 1.55 0 0 0 20.45 2z"/>'
        '<path fill="#FFFFFF" d="M8.08 18.8H5.35V9.98h2.73v8.82zM6.71 8.78a1.58 1.58 0 1 1 0-3.16 1.58 1.58 0 0 1 0 3.16zm12.09 10.02h-2.73v-4.29c0-1.02-.02-2.34-1.42-2.34-1.43 0-1.65 1.11-1.65 2.26v4.37H10.3V9.98h2.62v1.2h.04c.36-.69 1.26-1.42 2.59-1.42 2.77 0 3.25 1.82 3.25 4.2v4.84z"/>'
        '</g>'
    )
    gmail_logo = (
        '<g transform="translate(15, 12) scale(0.9)">'
        '<path fill="#4285F4" d="M2 18.5V7.8l4.5 3.4V19H3.5A1.5 1.5 0 0 1 2 17.5z"/>'
        '<path fill="#34A853" d="M22 18.5V7.8l-4.5 3.4V19h3a1.5 1.5 0 0 0 1.5-1.5z"/>'
        '<path fill="#FBBC05" d="M17.5 11.2V5.5L22 8.9z"/>'
        '<path fill="#EA4335" d="M6.5 11.2 12 15.3l5.5-4.1V5.5L12 9.6 6.5 5.5z"/>'
        '<path fill="#C5221F" d="M2 8.9l4.5-3.4v5.7L2 7.8z"/>'
        '</g>'
    )
    portfolio_logo = (
        '<g transform="translate(15, 11) scale(0.92)" fill="none" stroke="#a7eff1" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="12" cy="12" r="9"/>'
        '<ellipse cx="12" cy="12" rx="4" ry="9"/>'
        '<path d="M3.5 9h17M3.5 15h17"/>'
        '</g>'
    )
    github_logo = (
        '<g transform="translate(15, 11) scale(0.92)">'
        '<path fill="#FFFFFF" fill-rule="evenodd" clip-rule="evenodd" '
        'd="M12 2C6.475 2 2 6.475 2 12a9.994 9.994 0 0 0 6.838 9.488c.5.087.687-.213.687-.476 '
        '0-.237-.013-1.024-.013-1.862-2.512.463-3.162-.612-3.362-1.175-.113-.288-.6-1.175-1.025-1.413-.35-.187-.85-.65-.013-.662.788-.013 '
        '1.35.725 1.538 1.025.9 1.512 2.337 1.087 2.912.825.088-.65.35-1.087.638-1.337-2.225-.25-4.55-1.113-4.55-4.938 '
        '0-1.088.387-1.987 1.025-2.688-.1-.25-.45-1.275.1-2.65 0 0 .837-.262 2.75 1.026a9.28 9.28 0 0 1 2.5-.338c.85 0 '
        '1.7.112 2.5.337 1.912-1.3 2.75-1.024 2.75-1.024.55 1.375.2 2.4.1 2.65.637.7 1.025 1.587 1.025 2.687 '
        '0 3.838-2.337 4.688-4.562 4.938.362.312.675.912.675 1.85 0 1.337-.013 2.412-.013 2.75 0 .262.188.574.688.474A10.016 '
        '10.016 0 0 0 22 12c0-5.525-4.475-10-10-10z"/>'
        '</g>'
    )

    pills_spec = [
        ("pill-linkedin.svg", "pillLiClip", "LinkedIn", "#0A66C2", linkedin_logo, 152, "0s"),
        ("pill-email.svg", "pillEmClip", "Email", "#EA4335", gmail_logo, 134, "0.45s"),
        ("pill-portfolio.svg", "pillPfClip", "Portfolio", "#1cabb0", portfolio_logo, 154, "0.9s"),
        ("pill-repos.svg", "pillGhClip", "GitHub", "#1cabb0", github_logo, 148, "1.35s"),
    ]
    for fname, cid, lbl, glow_c, logo_svg, pw, d in pills_spec:
        (ASSETS / fname).write_text(build_social_pill(cid, lbl, glow_c, logo_svg, pw, d), encoding="utf-8")

    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    cards_spec = [
        (
            "project-misalud.svg",
            "misalud",
            "Mi Salud",
            "HEALTHCARE · RBAC",
            (
                "Portal clínico integral con 4 portales por rol, telemedicina y agenda.",
                "Historia clínica SOAP, autorizaciones SLA y exportación PDF / HL7 FHIR.",
            ),
            ["React + TS", "Spring Boot", "MySQL", "HL7 FHIR"],
            "jmolanoo/Project-Mi-Salud",
            PREVIEWS / "demo-misalud.gif",
            LOGOS / "logo-misalud.png",
        ),
        (
            "project-caseflow.svg",
            "caseflow",
            "CaseFlow",
            "SAAS · AI BYOK",
            (
                "Plataforma multi-tenant de mesas de ayuda con SLA reales y Split-View.",
                "Bóveda BYOK universal para IA real, Google OAuth 2.0 y verificación OTP.",
            ),
            ["React + TS", "FastAPI", "AI BYOK", "Docker"],
            "jmolanoo/CaseFlow",
            PREVIEWS / "demo-caseflow.gif",
            LOGOS / "logo-caseflow.png",
        ),
        (
            "project-flore.svg",
            "flore",
            "Floré Brunch",
            "RESTAURANT · ES/EN",
            (
                "Web bilingüe (ES/EN) para restaurante con menú interactivo y carrito.",
                "Reservas inteligentes en 2 pasos, WhatsApp Web y panel administrativo.",
            ),
            ["React 19", "Node.js", "MongoDB", "Docker"],
            "jmolanoo/flore_project",
            PREVIEWS / "demo-flore.gif",
            LOGOS / "logo-flore.png",
        ),
        (
            "project-supermarket.svg",
            "supermarket",
            "Supermarket",
            "E-COMMERCE · WOMPI",
            (
                "E-commerce con catálogo de 476 productos, búsqueda en vivo y carrito.",
                "Google OAuth 2.0, pagos con Wompi Colombia y panel analítico.",
            ),
            ["React 19", "Spring Boot", "MySQL", "Wompi"],
            "jmolanoo/supermarket",
            PREVIEWS / "demo-supermarket.gif",
            LOGOS / "logo-supermarket.png",
        ),
    ]
    for fname, ckey, ttl, cat, desc, tags, handle, gif_f, logo_f in cards_spec:
        (CARDS_DIR / fname).write_text(
            build_project_card(ckey, ttl, cat, desc, tags, handle, gif_f, logo_f),
            encoding="utf-8",
        )

    print("Generated v7 core assets in", ASSETS, "and 4 v8 project cards in", CARDS_DIR)


if __name__ == "__main__":
    main()
