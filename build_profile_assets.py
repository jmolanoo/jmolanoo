#!/usr/bin/env python3
"""Generador de todos los assets SVG animados y redondeados para jmolanoo/jmolanoo (v3).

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
from typing import List, Tuple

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
ASSETS = ROOT / "assets"
PREVIEWS = ASSETS / "previews"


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
    icon_svg: str = "",
    dot_color: str = "",
) -> str:
    safe_txt = html.escape(text, quote=True)
    if icon_svg:
        text_x = 32 + (pw - 38) / 2.0
    elif dot_color:
        text_x = 22 + (pw - 26) / 2.0
    else:
        text_x = pw / 2.0

    dot_part = f'<circle cx="13" cy="{ph / 2:.1f}" r="3" fill="{dot_color}"/>' if dot_color else ""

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
        f'  {icon_svg}{dot_part}\n'
        f'  <text x="{text_x:.1f}" y="{ph / 2 + 4.3:.1f}" text-anchor="middle" '
        f'font-family="{font_family}" font-size="{font_size}" font-weight="600" fill="{text_color}">{safe_txt}</text>\n'
        f'</g>'
    )


def build_hero_main() -> str:
    w, h, r = 1200, 355, 24
    bg_file = PREVIEWS / "fondo.jpg"
    if not bg_file.exists():
        raise FileNotFoundError(f"Imagen de fondo no encontrada: {bg_file}")
    bg_b64 = base64.b64encode(bg_file.read_bytes()).decode("ascii")
    bg_uri = f"data:image/jpeg;base64,{bg_b64}"

    spec_pills = [
        ("Software Architecture", "M4 6h16M4 12h16M4 18h10"),
        ("Full-Stack Development", "M3 5h18v12H3zM8 21h8"),
        ("AI Integration", "M12 3v4M12 17v4M4.9 6.9l2.8 2.8M16.3 14.3l2.8 2.8M3 12h4M17 12h4"),
        ("Problem Solving", "M9.5 19h5M10 22h4M12 3a6 6 0 0 0-3.5 10.9c.7.6 1 1.3 1 2.1h5c0-.8.3-1.5 1-2.1A6 6 0 0 0 12 3z"),
    ]
    tech_pills = ["Java", "Spring Boot", "React", "Node.js", "Databases", "Docker"]

    # Fila 1: 4 pills de especialidad centradas con shimmer individual
    spec_items: List[Tuple[str, str, int]] = [(lbl, path, est_w(lbl, 7.1) + 42) for lbl, path in spec_pills]
    gap1 = 12
    total_w1 = sum(item[2] for item in spec_items) + gap1 * (len(spec_items) - 1)
    sx = (w - total_w1) / 2.0
    spec_svg: List[str] = []
    for idx, (lbl, icon_d, pw) in enumerate(spec_items):
        icon_part = (
            f'<g transform="translate(12, 8) scale(0.67)" fill="none" stroke="{C_AQUA}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{icon_d}"/></g>'
        )
        spec_svg.append(
            render_shimmer_pill(
                clip_id=f"heroSpecClip_{idx}",
                x=sx,
                y=198,
                pw=pw,
                ph=33,
                rx=16,
                fill=C_PILL,
                fill_opacity="0.86",
                stroke=C_CYAN,
                stroke_opacity="0.72",
                text=lbl,
                font_family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif",
                font_size="12",
                text_color=C_TEXT,
                delay=f"{idx * 0.55:.2f}s",
                dur="4.6s",
                icon_svg=icon_part,
            )
        )
        sx += pw + gap1

    # Fila 2: 6 pills sin versiones con shimmer individual
    tech_items: List[Tuple[str, int]] = [(t, est_w(t, 7.2) + 32) for t in tech_pills]
    gap2 = 10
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
                ph=31,
                rx=15,
                fill=C_VOID,
                fill_opacity="0.84",
                stroke=C_CYAN,
                stroke_opacity="0.65",
                text=lbl,
                font_family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace",
                font_size="11.5",
                text_color=C_AQUA,
                delay=f"{0.3 + idx * 0.45:.2f}s",
                dur="4.4s",
                dot_color=C_AQUA,
            )
        )
        tx += pw + gap2

    # Estrellas parpadeantes distribuidas sobre la nebulosa de fondo.jpg
    twinkle_stars = [
        (95, 58, 1.8, "0s"), (168, 112, 1.5, "0.7s"), (275, 46, 1.7, "1.3s"),
        (415, 134, 1.5, "2.1s"), (540, 74, 1.6, "0.4s"), (695, 92, 1.8, "1.6s"),
        (782, 48, 2.0, "0.9s"), (865, 128, 1.5, "2.4s"), (970, 56, 1.7, "1.1s"),
        (1140, 148, 1.6, "1.8s"), (135, 295, 1.6, "0.5s"), (1020, 286, 1.8, "1.5s"),
    ]
    stars_svg = "\n  ".join(
        f'<circle class="star-twinkle" style="animation-delay:{d}" cx="{x}" cy="{y}" r="{rad}" fill="{C_AQUA}"/>'
        for x, y, rad, d in twinkle_stars
    )

    # Dos destellos grandes de 4 puntas alineados sobre las estrellas principales de fondo.jpg
    flares_svg = f'''
    <g transform="translate(1085, 72)">
      <circle r="18" fill="{C_AQUA}" opacity="0.22" filter="url(#starGlow)">
        <animate attributeName="r" values="12;24;12" dur="3.4s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.14;0.42;0.14" dur="3.4s" repeatCount="indefinite"/>
      </circle>
      <path d="M 0 -15 L 2.8 -2.8 L 15 0 L 2.8 2.8 L 0 15 L -2.8 2.8 L -15 0 L -2.8 -2.8 Z" fill="#ffffff">
        <animateTransform attributeName="transform" type="scale" values="0.82;1.18;0.82" dur="3.4s" repeatCount="indefinite"/>
      </path>
    </g>
    <g transform="translate(190, 212)">
      <circle r="14" fill="{C_CYAN}" opacity="0.22" filter="url(#starGlow)">
        <animate attributeName="r" values="9;19;9" dur="4.1s" begin="0.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.12;0.38;0.12" dur="4.1s" begin="0.8s" repeatCount="indefinite"/>
      </circle>
      <path d="M 0 -12 L 2.2 -2.2 L 12 0 L 2.2 2.2 L 0 12 L -2.2 2.2 L -12 0 L -2.2 -2.2 Z" fill="{C_AQUA}">
        <animateTransform attributeName="transform" type="scale" values="0.8;1.15;0.8" dur="4.1s" begin="0.8s" repeatCount="indefinite"/>
      </path>
    </g>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jairo Molano — Software Engineering">
  <defs>
    <style>
      .star-twinkle {{ animation: twinkle 3.2s ease-in-out infinite; }}
      .border-shimmer {{ animation: shimmerRun 9s linear infinite; }}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.22; }}
        50% {{ opacity: 0.98; }}
      }}
      @keyframes shimmerRun {{
        0% {{ stroke-dashoffset: 900; opacity: 0.55; }}
        50% {{ opacity: 0.95; }}
        100% {{ stroke-dashoffset: 0; opacity: 0.55; }}
      }}
    </style>

    <clipPath id="heroClip">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}"/>
    </clipPath>

    <filter id="starGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="5"/>
    </filter>

    <linearGradient id="heroScrim" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{C_VOID}" stop-opacity="0.46"/>
      <stop offset="50%" stop-color="{C_VOID}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{C_VOID}" stop-opacity="0.68"/>
    </linearGradient>

    <radialGradient id="centerReadability" cx="50%" cy="46%" r="52%">
      <stop offset="0%" stop-color="{C_VOID}" stop-opacity="0.58"/>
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

    <linearGradient id="shootGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C_AQUA}" stop-opacity="0"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.9"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#heroClip)">
    <!-- Fondo espacial real proporcionado por el usuario -->
    <image href="{bg_uri}" x="0" y="0" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="{w}" height="{h}" fill="url(#heroScrim)"/>
    <rect width="{w}" height="{h}" fill="url(#centerReadability)"/>

    <!-- Estrellas fugaces sutiles -->
    <line x1="-120" y1="75" x2="-35" y2="95" stroke="url(#shootGrad)" stroke-width="1.8" stroke-linecap="round">
      <animateTransform attributeName="transform" type="translate" values="0 0;1380 230;1380 230" keyTimes="0;0.24;1" dur="7.5s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0.9;0;0" keyTimes="0;0.1;0.24;1" dur="7.5s" repeatCount="indefinite"/>
    </line>
    <line x1="-120" y1="35" x2="-55" y2="50" stroke="url(#shootGrad)" stroke-width="1.4" stroke-linecap="round">
      <animateTransform attributeName="transform" type="translate" values="0 0;1320 190;1320 190" keyTimes="0;0.22;1" dur="9.5s" begin="3.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0.85;0;0" keyTimes="0;0.08;0.22;1" dur="9.5s" begin="3.2s" repeatCount="indefinite"/>
    </line>

    {stars_svg}
    {flares_svg}
  </g>

  <!-- Borde redondeado animado -->
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect class="border-shimmer" x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#tealFlow)" stroke-width="1.8" stroke-dasharray="220 680"/>

  <!-- Contenido principal -->
  <rect x="442" y="68" width="5" height="48" rx="2.5" fill="url(#tealFlow)"/>
  <text x="612" y="108" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="48" font-weight="800" letter-spacing="0.4" fill="{C_TEXT}">Jairo Molano</text>

  <text x="600" y="148" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace" font-size="14" font-weight="600" letter-spacing="1.6" fill="{C_AQUA}">Software Engineering  ·  Problem Solving  ·  AI Integration</text>

  <line x1="340" y1="173" x2="860" y2="173" stroke="url(#tealFlow)" stroke-opacity="0.55" stroke-width="1.2"/>

  {''.join(spec_svg)}
  {''.join(tech_svg)}
</svg>
'''


def build_about_planet() -> str:
    """Ilustracion orbital animada con fondo 100% transparente."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="220" viewBox="0 0 220 220" role="img" aria-label="Animated Teal Orbital Planet">
  <defs>
    <style>
      .planet-bob {{ animation: bobbing 5s ease-in-out infinite; }}
      @keyframes bobbing {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-7px); }}
      }}
    </style>

    <filter id="planetGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="12" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <radialGradient id="sphereGrad" cx="35%" cy="30%" r="70%">
      <stop offset="0%" stop-color="{C_AQUA}"/>
      <stop offset="38%" stop-color="{C_CYAN}"/>
      <stop offset="78%" stop-color="{C_TEAL}"/>
      <stop offset="100%" stop-color="#052b33"/>
    </radialGradient>

    <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_AQUA}"/>
      <stop offset="50%" stop-color="{C_CYAN}"/>
      <stop offset="100%" stop-color="{C_TEAL}"/>
    </linearGradient>

    <clipPath id="frontRingClip">
      <rect x="0" y="110" width="220" height="110"/>
    </clipPath>
  </defs>

  <g class="planet-bob">
    <circle cx="110" cy="110" r="64" fill="{C_CYAN}" opacity="0.16" filter="url(#planetGlow)"/>

    <g transform="rotate(-24 110 110)">
      <ellipse cx="110" cy="110" rx="88" ry="26" fill="none" stroke="url(#ringGrad)" stroke-width="5" stroke-opacity="0.45"/>
      <ellipse cx="110" cy="110" rx="74" ry="20" fill="none" stroke="{C_AQUA}" stroke-width="1.5" stroke-opacity="0.4" stroke-dasharray="8 6"/>
    </g>

    <circle cx="110" cy="110" r="46" fill="url(#sphereGrad)" filter="url(#planetGlow)"/>
    <path d="M 70 96 Q 110 108 150 96" fill="none" stroke="{C_AQUA}" stroke-opacity="0.32" stroke-width="2.5"/>
    <path d="M 67 118 Q 110 132 153 118" fill="none" stroke="{C_VOID}" stroke-opacity="0.24" stroke-width="4"/>

    <g transform="rotate(-24 110 110)" clip-path="url(#frontRingClip)">
      <ellipse cx="110" cy="110" rx="88" ry="26" fill="none" stroke="url(#ringGrad)" stroke-width="6"/>
      <ellipse cx="110" cy="110" rx="74" ry="20" fill="none" stroke="{C_AQUA}" stroke-width="1.8" stroke-opacity="0.8"/>
    </g>

    <g transform="rotate(-24 110 110)">
      <circle cx="198" cy="110" r="4.5" fill="{C_AQUA}">
        <animate attributeName="cx" values="198;110;22;110;198" dur="7s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="110;136;110;84;110" dur="7s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="1;1;0.35;0.25;1" dur="7s" repeatCount="indefinite"/>
      </circle>
    </g>

    <circle cx="42" cy="48" r="2.2" fill="{C_AQUA}">
      <animate attributeName="opacity" values="0.2;1;0.2" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="176" cy="52" r="1.8" fill="{C_CYAN}">
      <animate attributeName="opacity" values="0.9;0.2;0.9" dur="3.1s" repeatCount="indefinite"/>
    </circle>
    <circle cx="168" cy="176" r="2" fill="{C_AQUA}">
      <animate attributeName="opacity" values="0.3;0.95;0.3" dur="2.8s" repeatCount="indefinite"/>
    </circle>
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
    idx_label: str,
    role_badge: str,
    title: str,
    subtitle: str,
    tags: List[str],
    preview_file: Path,
    delay: str,
) -> str:
    w, h, r = 580, 415, 22
    if not preview_file.exists():
        raise FileNotFoundError(f"Preview requerida no encontrada: {preview_file}")
    b64 = base64.b64encode(preview_file.read_bytes()).decode("ascii")
    data_uri = f"data:image/jpeg;base64,{b64}"

    # Preview full-bleed ocupando el 100% del ancho superior de la card
    prev_h = 236
    safe_idx = html.escape(idx_label, quote=True)
    safe_role = html.escape(role_badge, quote=True)
    safe_title = html.escape(title, quote=True)
    safe_sub = html.escape(subtitle, quote=True)

    # Pills de tecnologia sin versiones con shimmer sutil
    tag_x = 24
    tag_y = 318
    tags_svg: List[str] = []
    for tidx, t in enumerate(tags):
        tw = est_w(t, 7.0) + 22
        if tag_x + tw > w - 24:
            break
        tags_svg.append(
            render_shimmer_pill(
                clip_id=f"tagClip_{idx_label[-2:]}_{tidx}",
                x=tag_x,
                y=tag_y,
                pw=tw,
                ph=25,
                rx=12,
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

    rw = est_w(role_badge, 6.8) + 26
    rx_pos = w - 18 - rw

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{safe_title}">
  <defs>
    <style>
      .dot-live {{ transform-box: fill-box; transform-origin: center; animation: livePulse 2.3s ease-in-out infinite; }}
      .card-rim {{ animation: rimGlow 7s linear infinite; animation-delay: {delay}; }}
      @keyframes livePulse {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.4; transform: scale(1.3); }}
      }}
      @keyframes rimGlow {{
        0% {{ stroke-dashoffset: 620; opacity: 0.45; }}
        50% {{ opacity: 0.9; }}
        100% {{ stroke-dashoffset: 0; opacity: 0.45; }}
      }}
    </style>

    <clipPath id="cardClip">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}"/>
    </clipPath>

    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_CARD}"/>
      <stop offset="100%" stop-color="#06191e"/>
    </linearGradient>

    <linearGradient id="previewFade" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{C_CARD}" stop-opacity="0"/>
      <stop offset="68%" stop-color="{C_CARD}" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="{C_CARD}" stop-opacity="1"/>
    </linearGradient>

    <linearGradient id="btnGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C_TEAL}"/>
      <stop offset="100%" stop-color="{C_CYAN}"/>
    </linearGradient>

    <linearGradient id="rimGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_CYAN}"/>
      <stop offset="50%" stop-color="{C_AQUA}"/>
      <stop offset="100%" stop-color="{C_TEAL}"/>
    </linearGradient>

    <linearGradient id="sweepGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C_AQUA}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{C_AQUA}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{C_AQUA}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="{w}" height="{h}" fill="url(#cardBg)"/>

    <!-- Preview full-bleed ocupando 100% del ancho superior -->
    <image href="{data_uri}" x="0" y="0" width="{w}" height="{prev_h}" preserveAspectRatio="xMidYMid slice"/>
    <rect x="-180" y="0" width="170" height="{prev_h}" fill="url(#sweepGrad)">
      <animate attributeName="x" values="-180;{w + 40};-180" dur="8s" repeatCount="indefinite"/>
    </rect>
    <rect x="0" y="{prev_h - 68}" width="{w}" height="70" fill="url(#previewFade)"/>
    <line x1="0" y1="{prev_h}" x2="{w}" y2="{prev_h}" stroke="{C_CYAN}" stroke-opacity="0.28" stroke-width="1"/>
  </g>

  <!-- Borde exterior redondeado y shimmer -->
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect class="card-rim" x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#rimGrad)" stroke-width="1.6" stroke-dasharray="180 440"/>

  <!-- Micro-pills flotando sobre la preview -->
  <rect x="18" y="16" width="112" height="24" rx="12" fill="{C_VOID}" fill-opacity="0.78" stroke="{C_TEAL}" stroke-width="1"/>
  <text x="74" y="32" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, monospace" font-size="10.5" font-weight="600" fill="{C_MUTED}">{safe_idx}</text>

  <rect x="{rx_pos}" y="16" width="{rw}" height="24" rx="12" fill="{C_VOID}" fill-opacity="0.78" stroke="{C_CYAN}" stroke-opacity="0.7" stroke-width="1"/>
  <circle class="dot-live" cx="{rx_pos + 13}" cy="28" r="3.2" fill="{C_AQUA}"/>
  <text x="{rx_pos + 21 + (rw - 25) / 2:.1f}" y="32" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, monospace" font-size="10" font-weight="600" fill="{C_AQUA}">{safe_role}</text>

  <!-- Bloque inferior integrado -->
  <text x="24" y="274" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="21" font-weight="800" fill="{C_TEXT}">{safe_title}</text>
  <text x="24" y="298" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="500" fill="{C_MUTED}">{safe_sub}</text>

  {''.join(tags_svg)}

  <rect x="24" y="360" width="168" height="34" rx="17" fill="url(#btnGrad)"/>
  <text x="108" y="382" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="700" fill="{C_VOID}">View Repository  ↗</text>

  <circle cx="504" cy="377" r="15" fill="{C_PILL}" stroke="{C_BORDER}" stroke-width="1"/>
  <text x="504" y="381" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" font-weight="700" fill="{C_MUTED}">&lt;/&gt;</text>
  <circle cx="540" cy="377" r="15" fill="{C_PILL}" stroke="{C_CYAN}" stroke-opacity="0.6" stroke-width="1"/>
  <text x="540" y="381" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{C_AQUA}">↗</text>
</svg>
'''


def build_stack_showcase() -> str:
    """Tarjeta STACK aurora sin versiones con efecto shimmer en cada pill."""
    w, h, r = 1200, 236, 24
    row1 = ["Java", "Spring Boot", "Spring Security", "React", "Node.js", "SQL & NoSQL"]
    row2 = ["Docker", "Tailwind CSS", "REST APIs", "Git & GitHub", "AI Agents & MCP"]

    def render_row(items: List[str], y: int, prefix: str, base_delay: float) -> str:
        sized = [(lbl, est_w(lbl, 7.6) + 34) for lbl in items]
        gap = 12
        tot = sum(x[1] for x in sized) + gap * (len(sized) - 1)
        cx = (w - tot) / 2.0
        out: List[str] = []
        for idx, (lbl, pw) in enumerate(sized):
            out.append(
                render_shimmer_pill(
                    clip_id=f"{prefix}_{idx}",
                    x=cx,
                    y=y,
                    pw=pw,
                    ph=38,
                    rx=19,
                    fill=C_CARD,
                    fill_opacity="0.76",
                    stroke=C_CYAN,
                    stroke_opacity="0.52",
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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Main Tech Stack">
  <defs>
    <style>
      .stack-rim {{ animation: stackRim 9s linear infinite; }}
      @keyframes stackRim {{
        0% {{ stroke-dashoffset: 800; opacity: 0.4; }}
        50% {{ opacity: 0.85; }}
        100% {{ stroke-dashoffset: 0; opacity: 0.4; }}
      }}
    </style>

    <clipPath id="stackClip">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}"/>
    </clipPath>

    <filter id="stackBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="65"/>
    </filter>

    <linearGradient id="stackBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_VOID}"/>
      <stop offset="50%" stop-color="{C_CARD}"/>
      <stop offset="100%" stop-color="#071d22"/>
    </linearGradient>

    <linearGradient id="stackRimGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C_TEAL}"/>
      <stop offset="50%" stop-color="{C_CYAN}"/>
      <stop offset="100%" stop-color="{C_AQUA}"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#stackClip)">
    <rect width="{w}" height="{h}" fill="url(#stackBg)"/>
    <ellipse cx="260" cy="180" rx="280" ry="120" fill="{C_PINE}" opacity="0.45" filter="url(#stackBlur)">
      <animate attributeName="cx" values="260;380;260" dur="12s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="920" cy="120" rx="290" ry="130" fill="{C_CYAN}" opacity="0.30" filter="url(#stackBlur)">
      <animate attributeName="cx" values="920;810;920" dur="10s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="610" cy="60" rx="240" ry="90" fill="{C_TEAL}" opacity="0.32" filter="url(#stackBlur)"/>
  </g>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect class="stack-rim" x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#stackRimGrad)" stroke-width="1.6" stroke-dasharray="200 600"/>

  <text x="600" y="54" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace" font-size="13" font-weight="700" letter-spacing="6" fill="{C_AQUA}">STACK</text>

  {render_row(row1, 84, "stackR1", 0.0)}
  {render_row(row2, 138, "stackR2", 0.35)}
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    (ASSETS / "hero-main.svg").write_text(build_hero_main(), encoding="utf-8")
    (ASSETS / "about-planet.svg").write_text(build_about_planet(), encoding="utf-8")
    (ASSETS / "stack-showcase.svg").write_text(build_stack_showcase(), encoding="utf-8")

    # Logos oficiales originales a color sin fondo de caja cuadrada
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
    credly_logo = (
        '<g transform="translate(15, 11) scale(0.92)">'
        '<circle cx="12" cy="10" r="7.5" fill="#FF6B00"/>'
        '<path fill="#FFFFFF" d="m12 5.4 1.35 2.75 3.03.44-2.19 2.13.52 3.01L12 12.3l-2.71 1.43.52-3.01-2.19-2.13 3.03-.44z"/>'
        '<path fill="#FF6B00" d="M8.5 16.5 7 22l5-2.6L17 22l-1.5-5.5z"/>'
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
        ("pill-credly.svg", "pillCrClip", "Credly Cert", "#FF6B00", credly_logo, 168, "0.9s"),
        ("pill-repos.svg", "pillGhClip", "GitHub", "#1cabb0", github_logo, 148, "1.35s"),
    ]
    for fname, cid, lbl, glow_c, logo_svg, pw, d in pills_spec:
        (ASSETS / fname).write_text(build_social_pill(cid, lbl, glow_c, logo_svg, pw, d), encoding="utf-8")

    cards_spec = [
        (
            "project-tienda.svg",
            "PROJECT / 01",
            "FREELANCE",
            "Tienda La Doña",
            "E-Commerce para cliente real · Variantes, Carrito, Admin & OTP SMTP",
            ["Java", "Spring Boot", "MySQL", "Thymeleaf"],
            PREVIEWS / "tienda.jpg",
            "0s",
        ),
        (
            "project-misalud.svg",
            "PROJECT / 02",
            "OWN CODE",
            "Mi Salud Platform",
            "4 Portales RBAC · Spring Security Custom Auth · JasperReports · i18n",
            ["Java", "Spring Security", "MySQL", "i18n"],
            PREVIEWS / "misalud.jpg",
            "1.2s",
        ),
        (
            "project-flore.svg",
            "PROJECT / 03",
            "FULL-STACK",
            "Flore Restaurant",
            "Web bilingüe ES/EN · Menú dinámico, Domicilios, Reservas & API REST",
            ["React", "Node.js", "MongoDB", "Zod + JWT"],
            PREVIEWS / "flore.jpg",
            "2.4s",
        ),
        (
            "project-misalud-v2.svg",
            "PROJECT / 04",
            "AI-NATIVE ARCH",
            "Mi Salud v2 — Docker",
            "Evolución desacoplada SPA + API REST + PostgreSQL (Dirección IA)",
            ["React", "Spring Boot", "PostgreSQL", "Docker"],
            PREVIEWS / "misalud_v2.jpg",
            "3.6s",
        ),
    ]
    for fname, idx_l, rb, ttl, sub, tags, prev, d in cards_spec:
        (ASSETS / fname).write_text(
            build_project_card(idx_l, rb, ttl, sub, tags, prev, d),
            encoding="utf-8",
        )

    print("Generated 11 v3 animated SVG assets in", ASSETS)


if __name__ == "__main__":
    main()
