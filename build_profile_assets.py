#!/usr/bin/env python3
"""Generador de todos los assets SVG animados y redondeados para jmolanoo/jmolanoo (v11).

Paleta maestra monocromática + acento sutil aqua:
  - Void Base       : #0a0b0d
  - Card Base       : #111316 / #0c0e11
  - Pill Surface    : #16191d
  - Graphite Border : #272b30 / #32383e
  - Primary Text    : #f5f7f8
  - Secondary Text  : #c8d0d8
  - Muted Text      : #8e96a0
  - Subtle Aqua     : #8ad8dc / #5ea8ad
"""

from __future__ import annotations

import base64
import html
from pathlib import Path
from typing import List, Tuple

C_VOID = "#0a0b0d"
C_CARD = "#111316"
C_CARD_END = "#0c0e11"
C_PILL = "#16191d"
C_BORDER = "#272b30"
C_BORDER_SUBTLE = "#32383e"
C_TEXT = "#f5f7f8"
C_TEXT_SEC = "#c8d0d8"
C_MUTED = "#8e96a0"
C_AQUA = "#8ad8dc"
C_AQUA_SOFT = "#5ea8ad"

FONT_SANS = "'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Ubuntu, sans-serif"

ROOT = Path("/home/molano/Perfil_Profesional/GitHub/jmolanoo")
ASSETS = ROOT / "assets" / "v11"
CARDS_DIR = ASSETS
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
        f'    <polygon points="-45,0 -15,0 -35,{ph} -65,{ph}" fill="#ffffff" opacity="0.06">\n'
        f'      <animateTransform attributeName="transform" type="translate" '
        f'values="-20 0;{pw + 85} 0;{pw + 85} 0" keyTimes="0;0.42;1" '
        f'dur="{dur}" begin="{delay}" repeatCount="indefinite"/>\n'
        f'    </polygon>\n'
        f'  </g>\n'
        f'  <rect width="{pw}" height="{ph}" rx="{rx}" fill="none" stroke="{stroke}" stroke-opacity="{stroke_opacity}" stroke-width="1"/>\n'
        f'  <text x="{text_x:.1f}" y="{ph / 2 + 4.3:.1f}" text-anchor="middle" '
        f'font-family="{font_family}" font-size="{font_size}" font-weight="600" fill="{text_color}">{safe_txt}</text>\n'
        f'</g>'
    )


def build_flat_terminal(x: int, y: int) -> str:
    """Simbolo de terminal plano (chevron > y linea _ parpadeante, sin recuadro)."""
    return (
        f'<g transform="translate({x}, {y})">\n'
        f'    <path d="M 4 5 L 18 16.5 L 4 28" fill="none" stroke="#e6eaee" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>\n'
        f'    <line x1="22" y1="28" x2="38" y2="28" stroke="{C_AQUA}" stroke-width="3.8" stroke-linecap="round">\n'
        f'      <animate attributeName="opacity" values="1;1;0.15;0.15;1" keyTimes="0;0.45;0.5;0.95;1" dur="1.2s" repeatCount="indefinite"/>\n'
        f'    </line>\n'
        f'</g>'
    )


def build_hero_main() -> str:
    w, h, r = 1200, 290, 22
    gif_file = PREVIEWS / "fondo-espacial.gif"
    if not gif_file.exists():
        raise FileNotFoundError(f"GIF de fondo no encontrado: {gif_file}")
    gif_b64 = base64.b64encode(gif_file.read_bytes()).decode("ascii")
    gif_uri = f"data:image/gif;base64,{gif_b64}"

    # Barra unificada grande (rx=10) con 4 iconos sutiles + divisores + shimmer blanco tenue
    specs = [
        ("Software Architecture", "M4 6h16M4 12h16M4 18h10"),
        ("Full-Stack Development", "M3 5h18v12H3zM8 21h8"),
        ("AI Integration", "M12 3v4M12 17v4M4.9 6.9l2.8 2.8M16.3 14.3l2.8 2.8M3 12h4M17 12h4"),
        ("Problem Solving", "M9.5 19h5M10 22h4M12 3a6 6 0 0 0-3.5 10.9c.7.6 1 1.3 1 2.1h5c0-.8.3-1.5 1-2.1A6 6 0 0 0 12 3z"),
    ]
    bar_w = 888
    bar_h = 40
    bar_x = (w - bar_w) / 2.0
    bar_y = 188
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
            f'<g transform="translate({ix:.1f}, 12) scale(0.67)" fill="none" stroke="{C_AQUA}" '
            f'stroke-opacity="0.85" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{icon_d}"/></g>'
        )
        spec_items_svg.append(
            f'<text x="{tx:.1f}" y="24.5" text-anchor="middle" '
            f'font-family="{FONT_SANS}" '
            f'font-size="12.4" font-weight="600" fill="{C_TEXT}">{html.escape(label, quote=True)}</text>'
        )
        if idx < len(specs) - 1:
            dx = seg_w * (idx + 1)
            spec_items_svg.append(
                f'<line x1="{dx:.1f}" y1="9" x2="{dx:.1f}" y2="31" '
                f'stroke="#ffffff" stroke-opacity="0.12" stroke-width="1"/>'
            )

    unified_spec_bar = f'''<g transform="translate({bar_x:.1f}, {bar_y})">
    <defs>
      <clipPath id="heroUnifiedBarClip">
        <rect width="{bar_w}" height="{bar_h}" rx="10" ry="10"/>
      </clipPath>
    </defs>
    <g clip-path="url(#heroUnifiedBarClip)">
      <rect width="{bar_w}" height="{bar_h}" rx="10" fill="{C_CARD}" fill-opacity="0.82"/>
      <polygon points="-70,0 -20,0 -50,{bar_h} -100,{bar_h}" fill="#ffffff" opacity="0.06">
        <animateTransform attributeName="transform" type="translate"
          values="-20 0;{bar_w + 110} 0;{bar_w + 110} 0" keyTimes="0;0.48;1"
          dur="6.5s" repeatCount="indefinite"/>
      </polygon>
    </g>
    <rect width="{bar_w}" height="{bar_h}" rx="10" fill="none" stroke="#ffffff" stroke-opacity="0.14" stroke-width="1"/>
    {''.join(spec_items_svg)}
  </g>'''

    terminal_svg = build_flat_terminal(418, 70)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jairo Molano — Software Engineering · Software Development">
  <defs>
    <clipPath id="heroClip">
      <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{r}" ry="{r}"/>
    </clipPath>

    <filter id="heroBgBlur" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
      <feGaussianBlur stdDeviation="7.5" edgeMode="duplicate"/>
      <feColorMatrix type="saturate" values="0.22"/>
    </filter>

    <!-- Scrim monocromatico sobrio para contraste elegante conservando movimiento -->
    <linearGradient id="heroScrim" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{C_VOID}" stop-opacity="0.36"/>
      <stop offset="50%" stop-color="{C_VOID}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{C_VOID}" stop-opacity="0.52"/>
    </linearGradient>

    <radialGradient id="centerReadability" cx="50%" cy="46%" r="52%">
      <stop offset="0%" stop-color="{C_VOID}" stop-opacity="0.36"/>
      <stop offset="100%" stop-color="{C_VOID}" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="heroDivider" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="35%" stop-color="{C_AQUA}" stop-opacity="0.30"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.28"/>
      <stop offset="65%" stop-color="{C_AQUA}" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#heroClip)">
    <image href="{gif_uri}" x="-32" y="-32" width="{w + 64}" height="{h + 64}" preserveAspectRatio="xMidYMid slice" filter="url(#heroBgBlur)"/>
    <rect width="{w}" height="{h}" fill="url(#heroScrim)"/>
    <rect width="{w}" height="{h}" fill="url(#centerReadability)"/>
  </g>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.2"/>

  <!-- Simbolo terminal plano + Titulo principal centrado -->
  {terminal_svg}
  <text x="474" y="104" text-anchor="start" font-family="{FONT_SANS}" font-size="48" font-weight="800" letter-spacing="-0.3" fill="#ffffff">Jairo Molano</text>

  <text x="600" y="142" text-anchor="middle" font-family="{FONT_SANS}" font-size="13.8" font-weight="500" letter-spacing="0.6" fill="{C_TEXT_SEC}">Software Engineering  ·  Software Development  ·  Problem Solving  ·  AI Integration</text>

  <line x1="280" y1="166" x2="920" y2="166" stroke="url(#heroDivider)" stroke-width="1"/>

  {unified_spec_bar}
</svg>
'''


def build_social_pill(
    clip_id: str,
    label: str,
    brand_glow: str,
    logo_svg: str,
    width: int,
    delay: str,
    y_offset: int = 1,
    canvas_h: int = 46,
) -> str:
    """Pill redondeada monocromatica (rx=21) con borde estatico y acento aqua muy sutil."""
    pill_w = width - 4
    pill_h = 44
    r = 21
    safe = html.escape(label, quote=True)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{canvas_h}" viewBox="0 0 {width} {canvas_h}" role="img" aria-label="{safe}">
  <defs>
    <clipPath id="{clip_id}">
      <rect x="0" y="0" width="{pill_w}" height="{pill_h}" rx="{r}" ry="{r}"/>
    </clipPath>
    <radialGradient id="pillGlow_{clip_id}" cx="16%" cy="50%" r="65%">
      <stop offset="0%" stop-color="{brand_glow}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{brand_glow}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pillStroke_{clip_id}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#30363d"/>
      <stop offset="50%" stop-color="{C_AQUA_SOFT}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#2c3138"/>
    </linearGradient>
  </defs>

  <g transform="translate(2, {y_offset})">
    <g clip-path="url(#{clip_id})">
      <rect x="0" y="0" width="{pill_w}" height="{pill_h}" rx="{r}" fill="{C_CARD}"/>
      <rect x="0" y="0" width="{pill_w}" height="{pill_h}" rx="{r}" fill="url(#pillGlow_{clip_id})"/>
      <polygon points="-50,0 -15,0 -35,{pill_h} -70,{pill_h}" fill="#ffffff" opacity="0.06">
        <animateTransform attributeName="transform" type="translate"
          values="-20 0;{pill_w + 90} 0;{pill_w + 90} 0" keyTimes="0;0.45;1"
          dur="6.0s" begin="{delay}" repeatCount="indefinite"/>
      </polygon>
    </g>
    <rect x="0.55" y="0.55" width="{pill_w - 1.1}" height="{pill_h - 1.1}" rx="{r}" fill="none" stroke="url(#pillStroke_{clip_id})" stroke-width="1.1"/>

    {logo_svg}
    <text x="{42 + (pill_w - 50) / 2:.1f}" y="27" text-anchor="middle" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{C_TEXT}">{safe}</text>
  </g>
</svg>
'''


def build_project_card(
    card_key: str,
    title: str,
    desc_lines: Tuple[str, str],
    tags: List[str],
    gif_file: Path,
    logo_file: Path,
) -> str:
    """Tarjeta de proyecto redondeada (v11) full-bleed monocromatica con texto blanco."""
    w, h, r = 580, 482, 22
    preview_h = 326
    if not gif_file.exists():
        raise FileNotFoundError(f"GIF requerido no encontrado: {gif_file}")
    if not logo_file.exists():
        raise FileNotFoundError(f"Logo requerido no encontrado: {logo_file}")

    gif_b64 = base64.b64encode(gif_file.read_bytes()).decode("ascii")
    gif_uri = f"data:image/gif;base64,{gif_b64}"
    logo_b64 = base64.b64encode(logo_file.read_bytes()).decode("ascii")
    logo_uri = f"data:image/png;base64,{logo_b64}"

    safe_title = html.escape(title, quote=True)
    safe_line1 = html.escape(desc_lines[0], quote=True)
    safe_line2 = html.escape(desc_lines[1], quote=True)

    # Pills rx=7 con shimmer blanco tenue y fuente sans-serif
    tag_x = 20
    tag_y = 436
    tags_svg: List[str] = []
    for tidx, t in enumerate(tags):
        tw = est_w(t, 6.8) + 24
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
                fill_opacity="0.96",
                stroke="#2f363d",
                stroke_opacity="0.95",
                text=t,
                font_family=FONT_SANS,
                font_size="11.2",
                text_color="#d4e4e6",
                delay=f"{tidx * 0.4:.2f}s",
                dur="6.0s",
            )
        )
        tag_x += tw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{safe_title}">
  <defs>
    <clipPath id="cardClip_{card_key}">
      <rect x="0" y="0" width="{w}" height="{h}" rx="{r}" ry="{r}"/>
    </clipPath>

    <clipPath id="gifClip_{card_key}">
      <rect x="0" y="0" width="{w}" height="{preview_h}"/>
    </clipPath>

    <linearGradient id="cardBg_{card_key}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_CARD}"/>
      <stop offset="100%" stop-color="{C_CARD_END}"/>
    </linearGradient>

    <radialGradient id="glowBR_{card_key}" cx="90%" cy="92%" r="55%">
      <stop offset="0%" stop-color="{C_AQUA}" stop-opacity="0.035"/>
      <stop offset="100%" stop-color="{C_AQUA}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <g clip-path="url(#cardClip_{card_key})">
    <rect width="{w}" height="{h}" fill="url(#cardBg_{card_key})"/>
    <rect width="{w}" height="{h}" fill="url(#glowBR_{card_key})"/>

    <!-- Preview full-bleed (mismo ancho que la card) -->
    <g clip-path="url(#gifClip_{card_key})">
      <rect x="0" y="0" width="{w}" height="{preview_h}" fill="{C_VOID}"/>
      <image href="{gif_uri}" x="0" y="0" width="{w}" height="{preview_h}" preserveAspectRatio="xMidYMid slice"/>
    </g>
    <line x1="0" y1="{preview_h}" x2="{w}" y2="{preview_h}" stroke="#ffffff" stroke-opacity="0.10" stroke-width="1"/>
  </g>

  <!-- Borde unico grafito visible solo en la seccion inferior (titulo, descripcion y pills) -->
  <path d="M 0.75 {preview_h} L 0.75 {h - r} A {r - 0.75} {r - 0.75} 0 0 0 {r} {h - 0.75} L {w - r} {h - 0.75} A {r - 0.75} {r - 0.75} 0 0 0 {w - 0.75} {h - r} L {w - 0.75} {preview_h}" fill="none" stroke="{C_BORDER}" stroke-width="1.3"/>

  <!-- Fila de encabezado minimalista: logo libre + titulo -->
  <image href="{logo_uri}" x="20" y="344" width="34" height="34" preserveAspectRatio="xMidYMid meet"/>
  <text x="66" y="369" font-family="{FONT_SANS}" font-size="22" font-weight="800" fill="#ffffff">{safe_title}</text>

  <!-- Descripcion limpia de 2 lineas en blanco -->
  <text x="20" y="399" font-family="{FONT_SANS}" font-size="12.8" font-weight="500" fill="#ffffff">{safe_line1}</text>
  <text x="20" y="418" font-family="{FONT_SANS}" font-size="12.8" font-weight="500" fill="#ffffff">{safe_line2}</text>

  {''.join(tags_svg)}
</svg>
'''


def build_stack_showcase() -> str:
    """Tarjeta STACK editorial centrada con mesh monocromatico sobrio y borde estatico."""
    w, h, r = 1200, 214, 22
    row1 = ["Java", "Spring Boot", "Spring Security", "React", "Node.js", "Databases"]
    row2 = ["Docker", "Tailwind CSS", "REST APIs", "Git & GitHub", "AI Integration"]
    center_x = 600.0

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
                    fill_opacity="0.84",
                    stroke="#ffffff",
                    stroke_opacity="0.14",
                    text=lbl,
                    font_family=FONT_SANS,
                    font_size="13.5",
                    text_color=C_TEXT,
                    delay=f"{base_delay + idx * 0.45:.2f}s",
                    dur="6.2s",
                )
            )
            cx += pw + gap
        return "\n  ".join(out)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Main Tech Stack">
  <defs>
    <clipPath id="stackClip">
      <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{r}" ry="{r}"/>
    </clipPath>

    <filter id="stackBlur" x="-35%" y="-35%" width="170%" height="170%">
      <feGaussianBlur stdDeviation="68"/>
    </filter>

    <linearGradient id="stackBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0c0e11"/>
      <stop offset="50%" stop-color="#111418"/>
      <stop offset="100%" stop-color="#0b0d10"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#stackClip)">
    <rect width="{w}" height="{h}" fill="url(#stackBg)"/>

    <!-- Mesh monocromatico sobrio con un toque ambiental muy sutil de teal oscuro -->
    <ellipse cx="220" cy="175" rx="280" ry="130" fill="#232830" opacity="0.36" filter="url(#stackBlur)">
      <animate attributeName="cx" values="220;340;220" dur="16s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="175;120;175" dur="14s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="520" cy="40" rx="260" ry="120" fill="#1b2026" opacity="0.40" filter="url(#stackBlur)">
      <animate attributeName="cx" values="520;660;520" dur="15s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="880" cy="170" rx="280" ry="130" fill="#2b313a" opacity="0.24" filter="url(#stackBlur)">
      <animate attributeName="cx" values="880;740;880" dur="18s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="980" cy="55" rx="240" ry="115" fill="#19363b" opacity="0.26" filter="url(#stackBlur)">
      <animate attributeName="cx" values="980;840;980" dur="17s" repeatCount="indefinite"/>
    </ellipse>
  </g>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.2"/>

  <text x="{center_x:.0f}" y="46" text-anchor="middle" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" letter-spacing="5" fill="{C_AQUA}" fill-opacity="0.88">STACK</text>

  {render_row(row1, 74, "stackR1", 0.0)}
  {render_row(row2, 128, "stackR2", 0.35)}
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    (ASSETS / "hero-main.svg").write_text(build_hero_main(), encoding="utf-8")
    (ASSETS / "stack-showcase.svg").write_text(build_stack_showcase(), encoding="utf-8")

    linkedin_logo = (
        '<g transform="translate(15, 11) scale(0.92)">'
        '<path fill="#f0f3f6" d="M20.45 2H3.55A1.55 1.55 0 0 0 2 3.55v16.9A1.55 1.55 0 0 0 3.55 22h16.9A1.55 1.55 0 0 0 22 20.45V3.55A1.55 1.55 0 0 0 20.45 2z"/>'
        f'<path fill="{C_CARD}" d="M8.08 18.8H5.35V9.98h2.73v8.82zM6.71 8.78a1.58 1.58 0 1 1 0-3.16 1.58 1.58 0 0 1 0 3.16zm12.09 10.02h-2.73v-4.29c0-1.02-.02-2.34-1.42-2.34-1.43 0-1.65 1.11-1.65 2.26v4.37H10.3V9.98h2.62v1.2h.04c.36-.69 1.26-1.42 2.59-1.42 2.77 0 3.25 1.82 3.25 4.2v4.84z"/>'
        '</g>'
    )
    portfolio_logo = (
        f'<g transform="translate(15, 11) scale(0.92)" fill="none" stroke="{C_AQUA}" stroke-opacity="0.88" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="12" cy="12" r="9"/>'
        '<ellipse cx="12" cy="12" rx="4" ry="9"/>'
        '<path d="M3.5 9h17M3.5 15h17"/>'
        '</g>'
    )

    pills_spec = [
        ("pill-linkedin.svg", "pillLiClip", "LinkedIn", "#ffffff", linkedin_logo, 176, "0s", 16, 62),
        ("pill-portfolio.svg", "pillPfClip", "Portfolio", C_AQUA_SOFT, portfolio_logo, 176, "0.6s", 1, 46),
    ]
    for fname, cid, lbl, glow_c, logo_svg, pw, d, y_off, ch in pills_spec:
        (ASSETS / fname).write_text(
            build_social_pill(cid, lbl, glow_c, logo_svg, pw, d, y_offset=y_off, canvas_h=ch),
            encoding="utf-8",
        )

    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    cards_spec = [
        (
            "project-misalud.svg",
            "misalud",
            "Mi Salud",
            (
                "Portal clínico integral con 4 portales por rol, telemedicina y agenda.",
                "Historia clínica SOAP, autorizaciones SLA y exportación PDF / HL7 FHIR.",
            ),
            ["React + TS", "Spring Boot", "MySQL", "HL7 FHIR"],
            PREVIEWS / "demo-misalud.gif",
            LOGOS / "logo-misalud.png",
        ),
        (
            "project-caseflow.svg",
            "caseflow",
            "CaseFlow",
            (
                "Plataforma multi-tenant de mesas de ayuda con SLA reales y Split-View.",
                "Bóveda BYOK universal para IA real, Google OAuth 2.0 y verificación OTP.",
            ),
            ["React + TS", "FastAPI", "AI BYOK", "Docker"],
            PREVIEWS / "demo-caseflow.gif",
            LOGOS / "logo-caseflow.png",
        ),
        (
            "project-flore.svg",
            "flore",
            "Floré Brunch",
            (
                "Web bilingüe (ES/EN) para restaurante con menú interactivo y carrito.",
                "Reservas inteligentes en 2 pasos, WhatsApp Web y panel administrativo.",
            ),
            ["React 19", "Node.js", "MongoDB", "Docker"],
            PREVIEWS / "demo-flore.gif",
            LOGOS / "logo-flore.png",
        ),
        (
            "project-supermarket.svg",
            "supermarket",
            "Supermarket",
            (
                "E-commerce con catálogo de 476 productos, búsqueda en vivo y carrito.",
                "Google OAuth 2.0, pagos con Wompi Colombia y panel analítico.",
            ),
            ["React 19", "Spring Boot", "MySQL", "Wompi"],
            PREVIEWS / "demo-supermarket.gif",
            LOGOS / "logo-supermarket.png",
        ),
    ]
    for fname, ckey, ttl, desc, tags, gif_f, logo_f in cards_spec:
        (CARDS_DIR / fname).write_text(
            build_project_card(ckey, ttl, desc, tags, gif_f, logo_f),
            encoding="utf-8",
        )

    print("Generated v11 assets in", ASSETS)


if __name__ == "__main__":
    main()
