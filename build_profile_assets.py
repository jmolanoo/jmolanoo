#!/usr/bin/env python3
"""Generador de todos los assets SVG animados y redondeados para jmolanoo/jmolanoo (v13).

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
import re
from pathlib import Path
from typing import Dict, List, Tuple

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
ASSETS = ROOT / "assets" / "v13"
CARDS_DIR = ASSETS
PREVIEWS = ROOT / "assets" / "previews"
LOGOS = ROOT / "assets" / "logos"
ICONS_DIR = ROOT / "assets" / "icons"

INLINE_ICONS: Dict[str, str] = {
    "restapi": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
        f'stroke="{C_AQUA}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M8 6L3 12l5 6"/>'
        '<path d="M16 6l5 6-5 6"/>'
        '<line x1="14" y1="4" x2="10" y2="20"/>'
        '</svg>'
    ),
    "oauth": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
        f'stroke="{C_AQUA}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>'
        '<path d="M9 12l2 2 4-4"/>'
        '</svg>'
    ),
    "fhir": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="#E85D3F">'
        '<path d="M12 2c.7 3.2 4.3 5.1 5.6 8.3 1.4 3.4-.3 8.1-4.1 9.5 1.3-1.6 1.5-3.9.4-5.6-.6 1.4-2 2.2-3.4 2.1'
        '-.2-1.8.6-3.7 1.8-5.1-2.5.9-4.5 3.1-4.8 5.9-.9-1.1-1.3-2.6-1-4.1C7.1 9.4 9.5 6.8 11.4 4.1'
        '.2-.7.4-1.4.6-2.1z"/>'
        '</svg>'
    ),
    "ai": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
        f'stroke="{C_AQUA}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z"/>'
        '<path d="M19 16l.9 2.1L22 19l-2.1.9L19 22l-.9-2.1L16 19l2.1-.9L19 16z"/>'
        '</svg>'
    ),
}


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


def est_pill_text_w(text: str) -> float:
    """Ancho proporcional ajustado para texto de 12.5px en sans-serif."""
    narrow = set("ilI., tfrj1")
    wide = set("WMGOQmw")
    total = 0.0
    for ch in text:
        if ch in narrow:
            total += 3.8
        elif ch in wide:
            total += 8.4
        elif ch.isupper():
            total += 7.2
        else:
            total += 6.4
    return total


def embed_icon_svg(key: str, raw_svg: str, x: float, y: float, size: int = 16) -> str:
    """Incrusta un SVG de icono aislando todos sus IDs y clases CSS para evitar colisiones."""
    cleaned = re.sub(r"<\?xml[^>]*\?>", "", raw_svg, flags=re.IGNORECASE)
    cleaned = re.sub(r"<!DOCTYPE[^>]*>", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"<!--.*?-->", "", cleaned, flags=re.DOTALL)
    cleaned = re.sub(r"<title[^>]*>.*?</title>", "", cleaned, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r"<metadata[^>]*>.*?</metadata>", "", cleaned, flags=re.DOTALL | re.IGNORECASE)
    cleaned = cleaned.strip()

    m_open = re.search(r"<svg\b([^>]*)>", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if not m_open:
        raise ValueError(f"SVG inválido para icono '{key}'")
    attrs_str = m_open.group(1)
    end_idx = cleaned.rfind("</svg>")
    if end_idx == -1:
        raise ValueError(f"Falta </svg> en icono '{key}'")
    inner = cleaned[m_open.end():end_idx]

    # Extraer viewBox (fallback a width/height o 0 0 128 128)
    m_vb = re.search(r'viewBox\s*=\s*["\']([^"\']+)["\']', attrs_str, flags=re.IGNORECASE)
    if m_vb:
        vb = " ".join(m_vb.group(1).split())
    else:
        mw = re.search(r'\bwidth\s*=\s*["\']([\d.]+)', attrs_str, flags=re.IGNORECASE)
        mh = re.search(r'\bheight\s*=\s*["\']([\d.]+)', attrs_str, flags=re.IGNORECASE)
        if mw and mh:
            vb = f"0 0 {mw.group(1)} {mh.group(1)}"
        else:
            vb = "0 0 128 128"

    # Normalizar atributos heredables clave del <svg> raíz (ej. fill/stroke en INLINE_ICONS)
    inherit_attrs: List[str] = []
    for attr in ("fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"):
        ma = re.search(rf'\b{attr}\s*=\s*["\']([^"\']+)["\']', attrs_str, flags=re.IGNORECASE)
        if ma:
            inherit_attrs.append(f'{attr}="{ma.group(1)}"')
    inherit_str = (" " + " ".join(inherit_attrs)) if inherit_attrs else ""

    prefix = f"ic_{re.sub(r'[^a-zA-Z0-9_]', '_', key)}_"

    # Aislar todos los IDs y sus referencias url(#...) / href="#..." / xlink:href="#..."
    found_ids = re.findall(r'\bid\s*=\s*["\']([^"\']+)["\']', inner)
    unique_ids = sorted(set(found_ids), key=len, reverse=True)
    inner = re.sub(r'\bxlink:href\s*=', 'href=', inner)
    for oid in unique_ids:
        nid = f"{prefix}{oid}"
        esc = re.escape(oid)
        inner = re.sub(rf'\bid\s*=\s*(["\']){esc}\1', rf'id=\1{nid}\1', inner)
        inner = re.sub(rf'url\(\s*(["\']?)#{esc}\1\s*\)', rf'url(\1#{nid}\1)', inner)
        inner = re.sub(rf'\bhref\s*=\s*(["\'])#{esc}\1', rf'href=\1#{nid}\1', inner)

    # Aislar clases CSS dentro de <style> si el icono las declara
    class_map: Dict[str, str] = {}

    def rewrite_style(match: re.Match[str]) -> str:
        css = match.group(1)
        for cls_name in set(re.findall(r'\.([a-zA-Z_][a-zA-Z0-9_-]*)(?=\s*[,{:\.\s])', css)):
            class_map[cls_name] = f"{prefix}{cls_name}"
        for old_c in sorted(class_map.keys(), key=len, reverse=True):
            new_c = class_map[old_c]
            css = re.sub(rf'\.{re.escape(old_c)}(?![a-zA-Z0-9_-])', f'.{new_c}', css)
        return f"<style>{css}</style>"

    inner = re.sub(r"<style[^>]*>(.*?)</style>", rewrite_style, inner, flags=re.DOTALL | re.IGNORECASE)
    if class_map:
        def rewrite_class_attr(match: re.Match[str]) -> str:
            quote = match.group(1)
            tokens = match.group(2).split()
            mapped = [class_map.get(t, t) for t in tokens]
            return f'class={quote}{" ".join(mapped)}{quote}'

        inner = re.sub(r'\bclass\s*=\s*(["\'])([^"\']+)\1', rewrite_class_attr, inner)

    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" viewBox="{vb}"{inherit_str}>{inner}</svg>'


def load_icon_svg(key: str) -> str:
    if key in INLINE_ICONS:
        return INLINE_ICONS[key]
    icon_file = ICONS_DIR / f"{key}.svg"
    if not icon_file.exists():
        raise FileNotFoundError(f"Icono SVG no encontrado: {icon_file}")
    return icon_file.read_text(encoding="utf-8")


def build_tech_stack() -> str:
    """Tarjeta unica unificada Tech Stack & Tools organizada por categorias estilo CV."""
    w, h, r = 1200, 442, 22
    pad_x = 34
    block_step = 82
    start_y = 30
    ph = 36
    rx = 9
    gap = 8

    categories: List[Tuple[str, List[Tuple[str, str]]]] = [
        (
            "BACKEND & APIS",
            [
                ("java", "Java"),
                ("spring", "Spring Boot"),
                ("hibernate", "Hibernate"),
                ("python", "Python"),
                ("fastapi", "FastAPI"),
                ("nodejs", "Node.js"),
                ("express", "Express"),
                ("restapi", "REST APIs"),
            ],
        ),
        (
            "FRONTEND & UI",
            [
                ("react", "React"),
                ("typescript", "TypeScript"),
                ("javascript", "JavaScript"),
                ("vite", "Vite"),
                ("tailwindcss", "Tailwind CSS"),
                ("bootstrap", "Bootstrap"),
                ("html5", "HTML5"),
                ("css3", "CSS3"),
            ],
        ),
        (
            "DATABASES & INFRASTRUCTURE",
            [
                ("mysql", "MySQL"),
                ("postgresql", "PostgreSQL"),
                ("mongodb", "MongoDB"),
                ("sqlite", "SQLite"),
                ("docker", "Docker"),
                ("nginx", "Nginx"),
                ("linux", "Linux"),
                ("bash", "Bash"),
                ("githubactions", "GitHub Actions"),
            ],
        ),
        (
            "SECURITY, TESTING & AI",
            [
                ("springsecurity", "Spring Security"),
                ("jwt", "JWT"),
                ("oauth", "OAuth 2.0"),
                ("zod", "Zod"),
                ("fhir", "HL7 FHIR"),
                ("junit", "JUnit"),
                ("pytest", "Pytest"),
                ("vitest", "Vitest"),
                ("ai", "AI Integration"),
            ],
        ),
        (
            "WORKFLOW & DEV TOOLS",
            [
                ("git", "Git"),
                ("github", "GitHub"),
                ("vscode", "VS Code"),
                ("intellij", "IntelliJ IDEA"),
                ("postman", "Postman"),
                ("maven", "Maven"),
                ("npm", "npm"),
                ("markdown", "Markdown"),
            ],
        ),
    ]

    content_parts: List[str] = []
    for row_idx, (cat_title, items) in enumerate(categories):
        label_y = start_y + row_idx * block_step
        pills_y = label_y + 18
        safe_cat = html.escape(cat_title, quote=True)
        line_start_x = pad_x + len(cat_title) * 7.6 + 14

        content_parts.append(
            f'<text x="{pad_x}" y="{label_y + 6}" font-family="{FONT_SANS}" font-size="10.5" '
            f'font-weight="700" letter-spacing="2.2" fill="{C_AQUA}" fill-opacity="0.88">{safe_cat}</text>'
        )
        content_parts.append(
            f'<line x1="{line_start_x:.1f}" y1="{label_y + 2.5:.1f}" x2="{w - pad_x}" y2="{label_y + 2.5:.1f}" '
            f'stroke="#ffffff" stroke-opacity="0.08" stroke-width="1"/>'
        )

        cx = float(pad_x)
        for col_idx, (icon_key, label) in enumerate(items):
            tw = est_pill_text_w(label)
            pw = int(round(10 + 20 + 8 + tw + 13))
            clip_id = f"tsClip_{row_idx}_{col_idx}"
            delay = f"{row_idx * 0.55 + col_idx * 0.28:.2f}s"
            icon_markup = embed_icon_svg(icon_key, load_icon_svg(icon_key), 10, 8, 20)
            safe_lbl = html.escape(label, quote=True)

            content_parts.append(
                f'<g transform="translate({cx:.1f}, {pills_y})">\n'
                f'  <defs><clipPath id="{clip_id}"><rect width="{pw}" height="{ph}" rx="{rx}" ry="{rx}"/></clipPath></defs>\n'
                f'  <g clip-path="url(#{clip_id})">\n'
                f'    <rect width="{pw}" height="{ph}" rx="{rx}" fill="{C_CARD}" fill-opacity="0.84"/>\n'
                f'    <polygon points="-40,0 -14,0 -30,{ph} -56,{ph}" fill="#ffffff" opacity="0.055">\n'
                f'      <animateTransform attributeName="transform" type="translate" '
                f'values="-18 0;{pw + 78} 0;{pw + 78} 0" keyTimes="0;0.38;1" '
                f'dur="7.2s" begin="{delay}" repeatCount="indefinite"/>\n'
                f'    </polygon>\n'
                f'  </g>\n'
                f'  <rect width="{pw}" height="{ph}" rx="{rx}" fill="none" stroke="#ffffff" stroke-opacity="0.11" stroke-width="1"/>\n'
                f'  {icon_markup}\n'
                f'  <text x="38" y="22.5" font-family="{FONT_SANS}" font-size="12.8" font-weight="500" fill="{C_TEXT}">{safe_lbl}</text>\n'
                f'</g>'
            )
            cx += pw + gap

        row_right = cx - gap
        assert row_right <= w - pad_x, f"Fila '{cat_title}' desborda: {row_right:.1f} > {w - pad_x}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Tech Stack and Tools">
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

    <!-- Mesh monocromatico sobrio con toque ambiental muy sutil de teal oscuro -->
    <ellipse cx="220" cy="340" rx="320" ry="180" fill="#232830" opacity="0.36" filter="url(#stackBlur)">
      <animate attributeName="cx" values="220;360;220" dur="18s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="340;260;340" dur="15s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="560" cy="70" rx="300" ry="160" fill="#1b2026" opacity="0.40" filter="url(#stackBlur)">
      <animate attributeName="cx" values="560;720;560" dur="16s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="920" cy="330" rx="320" ry="175" fill="#2b313a" opacity="0.24" filter="url(#stackBlur)">
      <animate attributeName="cx" values="920;760;920" dur="19s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="1010" cy="110" rx="280" ry="155" fill="#19363b" opacity="0.26" filter="url(#stackBlur)">
      <animate attributeName="cx" values="1010;860;1010" dur="17s" repeatCount="indefinite"/>
    </ellipse>
  </g>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.2"/>

  {chr(10).join("  " + p for p in content_parts)}
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    (ASSETS / "hero-main.svg").write_text(build_hero_main(), encoding="utf-8")
    (ASSETS / "tech-stack.svg").write_text(build_tech_stack(), encoding="utf-8")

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

    print("Generated v13 assets in", ASSETS)


if __name__ == "__main__":
    main()
