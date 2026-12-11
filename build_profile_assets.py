#!/usr/bin/env python3
"""Generador de todos los assets SVG animados y redondeados para jmolanoo/jmolanoo.

Paleta maestra (extraida de readmeejemplo.pdf):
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
ASSETS = ROOT / "assets"
PREVIEWS = ASSETS / "previews"


def est_w(text: str, char_w: float = 7.2) -> int:
    return max(44, int(round(len(text) * char_w)))


def build_hero_main() -> str:
    w, h, r = 1200, 355, 24
    spec_pills = [
        ("Backend Architecture", "M4 6h16M4 12h16M4 18h10"),
        ("Full-Stack Web", "M3 5h18v12H3zM8 21h8"),
        ("AI Agents & MCP", "M12 3v4M12 17v4M4.9 6.9l2.8 2.8M16.3 14.3l2.8 2.8M3 12h4M17 12h4"),
        ("Database Design", "M5 7c0-1.7 3.1-3 7-3s7 1.3 7 3v10c0 1.7-3.1 3-7 3s-7-1.3-7-3z"),
    ]
    tech_pills = ["Java 21", "Spring Boot 3", "React 19", "Node.js", "PostgreSQL", "Docker"]

    # Fila 1: 4 pills de especialidad centradas
    spec_items: List[Tuple[str, str, int]] = [(lbl, path, est_w(lbl, 7.1) + 42) for lbl, path in spec_pills]
    gap1 = 12
    total_w1 = sum(item[2] for item in spec_items) + gap1 * (len(spec_items) - 1)
    sx = (w - total_w1) / 2.0
    spec_svg: List[str] = []
    for idx, (lbl, icon_d, pw) in enumerate(spec_items):
        safe = html.escape(lbl, quote=True)
        delay = f"{idx * 0.25:.2f}s"
        spec_svg.append(
            f'<g transform="translate({sx:.1f}, 212)">'
            f'<g class="pill-float" style="animation-delay:{delay}">'
            f'<rect width="{pw}" height="32" rx="16" fill="{C_PILL}" fill-opacity="0.88" stroke="{C_CYAN}" stroke-opacity="0.55" stroke-width="1"/>'
            f'<g transform="translate(12, 8) scale(0.67)" fill="none" stroke="{C_AQUA}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{icon_d}"/></g>'
            f'<text x="{32 + (pw - 38) / 2:.1f}" y="20" text-anchor="middle" '
            f'font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12" font-weight="600" fill="{C_TEXT}">{safe}</text>'
            f'</g></g>'
        )
        sx += pw + gap1

    # Fila 2: 6 pills de tecnologias centradas
    tech_items: List[Tuple[str, int]] = [(t, est_w(t, 7.0) + 28) for t in tech_pills]
    gap2 = 10
    total_w2 = sum(item[1] for item in tech_items) + gap2 * (len(tech_items) - 1)
    tx = (w - total_w2) / 2.0
    tech_svg: List[str] = []
    for idx, (lbl, pw) in enumerate(tech_items):
        safe = html.escape(lbl, quote=True)
        delay = f"{idx * 0.22:.2f}s"
        tech_svg.append(
            f'<g class="pill-pulse" style="animation-delay:{delay}" transform="translate({tx:.1f}, 260)">'
            f'<rect width="{pw}" height="30" rx="15" fill="{C_VOID}" fill-opacity="0.82" stroke="{C_TEAL}" stroke-width="1.2"/>'
            f'<circle cx="13" cy="15" r="3" fill="{C_AQUA}"/>'
            f'<text x="{22 + (pw - 26) / 2:.1f}" y="19" text-anchor="middle" '
            f'font-family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace" font-size="11.5" font-weight="600" fill="{C_AQUA}">{safe}</text>'
            f'</g>'
        )
        tx += pw + gap2

    stars_coords = [
        (110, 62, 1.8, "0s"), (235, 95, 1.3, "0.8s"), (380, 48, 1.5, "1.6s"),
        (830, 56, 1.6, "0.4s"), (960, 108, 1.4, "1.2s"), (1085, 68, 2.0, "2.0s"),
        (160, 290, 1.4, "1.4s"), (1040, 296, 1.7, "0.6s"),
    ]
    stars_svg = "\n  ".join(
        f'<circle class="star-twinkle" style="animation-delay:{d}" cx="{x}" cy="{y}" r="{rad}" fill="{C_AQUA}"/>'
        for x, y, rad, d in stars_coords
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jairo Molano Salgado — Software Developer">
  <defs>
    <style>
      .star-twinkle {{ animation: twinkle 3.6s ease-in-out infinite; }}
      .pill-float {{ animation: softFloat 5.5s ease-in-out infinite; }}
      .pill-pulse {{ animation: borderBreath 4.2s ease-in-out infinite; }}
      .border-shimmer {{ animation: shimmerRun 9s linear infinite; }}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.25; }}
        50% {{ opacity: 0.95; }}
      }}
      @keyframes softFloat {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-2.5px); }}
      }}
      @keyframes borderBreath {{
        0%, 100% {{ opacity: 0.88; }}
        50% {{ opacity: 1; }}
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

    <filter id="auroraBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="68"/>
    </filter>

    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_VOID}"/>
      <stop offset="55%" stop-color="{C_CARD}"/>
      <stop offset="100%" stop-color="#061e24"/>
    </linearGradient>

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

    <pattern id="heroDots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{C_PINE}" opacity="0.35"/>
    </pattern>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="{w}" height="{h}" fill="url(#heroBg)"/>
    <rect width="{w}" height="{h}" fill="url(#heroDots)"/>

    <!-- Orbes Aurora animados -->
    <ellipse cx="220" cy="80" rx="260" ry="150" fill="{C_TEAL}" opacity="0.42" filter="url(#auroraBlur)">
      <animate attributeName="cx" values="220;310;220" dur="11s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="80;120;80" dur="9s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="960" cy="95" rx="280" ry="160" fill="{C_CYAN}" opacity="0.28" filter="url(#auroraBlur)">
      <animate attributeName="cx" values="960;860;960" dur="12s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="95;150;95" dur="10s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="600" cy="310" rx="340" ry="120" fill="{C_PINE}" opacity="0.34" filter="url(#auroraBlur)">
      <animate attributeName="rx" values="340;410;340" dur="9s" repeatCount="indefinite"/>
    </ellipse>

    <!-- Olas suaves en base -->
    <path d="M 0 305 Q 300 278 600 305 T 1200 300 L 1200 355 L 0 355 Z" fill="{C_TEAL}" opacity="0.18">
      <animate attributeName="d" dur="10s" repeatCount="indefinite"
        values="M 0 305 Q 300 278 600 305 T 1200 300 L 1200 355 L 0 355 Z;
                M 0 296 Q 300 322 600 296 T 1200 308 L 1200 355 L 0 355 Z;
                M 0 305 Q 300 278 600 305 T 1200 300 L 1200 355 L 0 355 Z"/>
    </path>

    {stars_svg}
  </g>

  <!-- Marco interior + borde animado -->
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="none" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect class="border-shimmer" x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#tealFlow)" stroke-width="1.8" stroke-dasharray="220 680"/>

  <!-- Contenido central (estilo Pag. 3) -->
  <text x="530" y="64" font-family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace" font-size="14" font-weight="600" fill="{C_AQUA}">&gt; hello_world();</text>
  <rect x="668" y="51" width="7" height="15" rx="2" fill="{C_AQUA}">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>

  <rect x="295" y="88" width="5" height="52" rx="2.5" fill="url(#tealFlow)"/>
  <text x="610" y="128" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="44" font-weight="800" letter-spacing="1.2" fill="{C_TEXT}">JAIRO MOLANO SALGADO</text>

  <text x="600" y="168" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, Ubuntu Mono, monospace" font-size="14" font-weight="600" letter-spacing="2.4" fill="{C_MUTED}">SOFTWARE DEVELOPER  ·  FULL-STACK &amp; AI-NATIVE</text>

  <line x1="350" y1="190" x2="850" y2="190" stroke="url(#tealFlow)" stroke-opacity="0.45" stroke-width="1.2"/>

  {''.join(spec_svg)}
  {''.join(tech_svg)}
</svg>
'''


def build_about_planet() -> str:
    """Ilustracion orbital animada con fondo 100% transparente (estilo planeta Pag. 6)."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="220" viewBox="0 0 220 220" role="img" aria-label="Animated Teal Orbital Planet">
  <defs>
    <style>
      .planet-bob {{
        animation: bobbing 5s ease-in-out infinite;
      }}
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
    <!-- Halo exterior -->
    <circle cx="110" cy="110" r="64" fill="{C_CYAN}" opacity="0.16" filter="url(#planetGlow)"/>

    <!-- Mitad trasera del anillo -->
    <g transform="rotate(-24 110 110)">
      <ellipse cx="110" cy="110" rx="88" ry="26" fill="none" stroke="url(#ringGrad)" stroke-width="5" stroke-opacity="0.45"/>
      <ellipse cx="110" cy="110" rx="74" ry="20" fill="none" stroke="{C_AQUA}" stroke-width="1.5" stroke-opacity="0.4" stroke-dasharray="8 6"/>
    </g>

    <!-- Esfera principal -->
    <circle cx="110" cy="110" r="46" fill="url(#sphereGrad)" filter="url(#planetGlow)"/>
    <!-- Bandas sutiles del planeta -->
    <path d="M 70 96 Q 110 108 150 96" fill="none" stroke="{C_AQUA}" stroke-opacity="0.32" stroke-width="2.5"/>
    <path d="M 67 118 Q 110 132 153 118" fill="none" stroke="{C_VOID}" stroke-opacity="0.24" stroke-width="4"/>

    <!-- Mitad delantera del anillo sobre la esfera -->
    <g transform="rotate(-24 110 110)" clip-path="url(#frontRingClip)">
      <ellipse cx="110" cy="110" rx="88" ry="26" fill="none" stroke="url(#ringGrad)" stroke-width="6"/>
      <ellipse cx="110" cy="110" rx="74" ry="20" fill="none" stroke="{C_AQUA}" stroke-width="1.8" stroke-opacity="0.8"/>
    </g>

    <!-- Satelite orbital animado -->
    <g transform="rotate(-24 110 110)">
      <circle cx="198" cy="110" r="4.5" fill="{C_AQUA}">
        <animate attributeName="cx" values="198;110;22;110;198" dur="7s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="110;136;110;84;110" dur="7s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="1;1;0.35;0.25;1" dur="7s" repeatCount="indefinite"/>
      </circle>
    </g>

    <!-- Destellos -->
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


def build_social_pill(label: str, icon_paths: List[str], width: int, delay: str) -> str:
    h = 44
    r = 22
    safe = html.escape(label, quote=True)
    icons = "\n    ".join(icon_paths)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}" role="img" aria-label="{safe}">
  <defs>
    <style>
      .pill-border {{ animation: pillShimmer 5s ease-in-out infinite; animation-delay: {delay}; }}
      @keyframes pillShimmer {{
        0%, 100% {{ stroke-opacity: 0.45; }}
        50% {{ stroke-opacity: 0.95; }}
      }}
    </style>
    <radialGradient id="pillGlow" cx="18%" cy="50%" r="65%">
      <stop offset="0%" stop-color="{C_CYAN}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{C_TEAL}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pillStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C_TEAL}"/>
      <stop offset="50%" stop-color="{C_CYAN}"/>
      <stop offset="100%" stop-color="{C_AQUA}"/>
    </linearGradient>
  </defs>

  <rect x="1.5" y="1.5" width="{width - 3}" height="{h - 3}" rx="{r}" fill="{C_CARD}"/>
  <rect x="1.5" y="1.5" width="{width - 3}" height="{h - 3}" rx="{r}" fill="url(#pillGlow)"/>
  <rect class="pill-border" x="1.5" y="1.5" width="{width - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#pillStroke)" stroke-width="1.6"/>

  <g transform="translate(17, 12) scale(0.82)" fill="none" stroke="{C_AQUA}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    {icons}
  </g>
  <text x="{38 + (width - 46) / 2:.1f}" y="27" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="14" font-weight="600" fill="{C_TEXT}">{safe}</text>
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
    w, h, r = 580, 420, 22
    if not preview_file.exists():
        raise FileNotFoundError(f"Preview requerida no encontrada: {preview_file}")
    b64 = base64.b64encode(preview_file.read_bytes()).decode("ascii")
    data_uri = f"data:image/jpeg;base64,{b64}"

    px, py, pw, ph, pr = 22, 56, 536, 206, 16
    safe_idx = html.escape(idx_label, quote=True)
    safe_role = html.escape(role_badge, quote=True)
    safe_title = html.escape(title, quote=True)
    safe_sub = html.escape(subtitle, quote=True)

    # Pills de tecnologia (rx=999)
    tag_x = 24
    tag_y = 322
    tags_svg: List[str] = []
    for t in tags:
        tw = est_w(t, 6.9) + 20
        if tag_x + tw > w - 24:
            break
        tags_svg.append(
            f'<g transform="translate({tag_x}, {tag_y})">'
            f'<rect width="{tw}" height="24" rx="12" fill="{C_PILL}" stroke="{C_TEAL}" stroke-width="1"/>'
            f'<text x="{tw / 2:.1f}" y="16" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, monospace" font-size="10.5" font-weight="600" fill="{C_AQUA}">{html.escape(t, quote=True)}</text>'
            f'</g>'
        )
        tag_x += tw + 8

    rw = est_w(role_badge, 6.8) + 26
    rx_pos = w - 22 - rw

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

    <clipPath id="previewClip">
      <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="{pr}" ry="{pr}"/>
    </clipPath>

    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{C_CARD}"/>
      <stop offset="100%" stop-color="#06191e"/>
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
      <stop offset="50%" stop-color="{C_AQUA}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{C_AQUA}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" fill="url(#cardBg)" stroke="{C_BORDER}" stroke-width="1.5"/>
  <rect class="card-rim" x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{r}" fill="none" stroke="url(#rimGrad)" stroke-width="1.6" stroke-dasharray="180 440"/>

  <!-- Top Header Row -->
  <rect x="22" y="18" width="112" height="24" rx="12" fill="{C_PILL}" stroke="{C_TEAL}" stroke-width="1"/>
  <text x="78" y="34" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, monospace" font-size="10.5" font-weight="600" fill="{C_MUTED}">{safe_idx}</text>

  <rect x="{rx_pos}" y="18" width="{rw}" height="24" rx="12" fill="{C_PILL}" stroke="{C_CYAN}" stroke-opacity="0.65" stroke-width="1"/>
  <circle class="dot-live" cx="{rx_pos + 13}" cy="30" r="3.2" fill="{C_AQUA}"/>
  <text x="{rx_pos + 21 + (rw - 25) / 2:.1f}" y="34" text-anchor="middle" font-family="ui-monospace, JetBrains Mono, monospace" font-size="10" font-weight="600" fill="{C_AQUA}">{safe_role}</text>

  <!-- Rounded Preview Image + Animated Shimmer Sweep -->
  <g clip-path="url(#previewClip)">
    <image href="{data_uri}" x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice"/>
    <rect x="-180" y="{py}" width="160" height="{ph}" fill="url(#sweepGrad)">
      <animate attributeName="x" values="-180;{w + 40};-180" dur="8s" repeatCount="indefinite"/>
    </rect>
  </g>
  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="{pr}" fill="none" stroke="{C_CYAN}" stroke-opacity="0.45" stroke-width="1.2"/>

  <!-- Title & Subtitle -->
  <text x="24" y="290" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="20" font-weight="800" fill="{C_TEXT}">{safe_title}</text>
  <text x="24" y="311" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="500" fill="{C_MUTED}">{safe_sub}</text>

  <!-- Tech Pills -->
  {''.join(tags_svg)}

  <!-- Bottom Action Button Pill (estilo Pag. 3) -->
  <rect x="24" y="362" width="168" height="34" rx="17" fill="url(#btnGrad)"/>
  <text x="108" y="384" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="700" fill="{C_VOID}">View Repository  ↗</text>

  <circle cx="504" cy="379" r="15" fill="{C_PILL}" stroke="{C_BORDER}" stroke-width="1"/>
  <text x="504" y="383" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" font-weight="700" fill="{C_MUTED}">&lt;/&gt;</text>
  <circle cx="540" cy="379" r="15" fill="{C_PILL}" stroke="{C_CYAN}" stroke-opacity="0.6" stroke-width="1"/>
  <text x="540" y="383" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{C_AQUA}">↗</text>
</svg>
'''


def build_stack_showcase() -> str:
    """Replica fiel de la tarjeta STACK estilo collectioneur con aurora animada."""
    w, h, r = 1200, 236, 24
    row1 = ["Java 21", "Spring Boot 3", "Spring Security", "React 19", "Node.js", "PostgreSQL"]
    row2 = ["MySQL", "MongoDB", "Docker", "Tailwind CSS", "AI Agents & MCP"]

    def render_row(items: List[str], y: int, base_delay: float) -> str:
        sized = [(lbl, est_w(lbl, 7.6) + 34) for lbl in items]
        gap = 12
        tot = sum(x[1] for x in sized) + gap * (len(sized) - 1)
        cx = (w - tot) / 2.0
        out: List[str] = []
        for idx, (lbl, pw) in enumerate(sized):
            d = f"{base_delay + idx * 0.2:.2f}s"
            out.append(
                f'<g class="glass-pill" style="animation-delay:{d}" transform="translate({cx:.1f}, {y})">'
                f'<rect width="{pw}" height="38" rx="19" fill="{C_CARD}" fill-opacity="0.72" stroke="{C_CYAN}" stroke-opacity="0.48" stroke-width="1.1"/>'
                f'<text x="{pw / 2:.1f}" y="24" text-anchor="middle" '
                f'font-family="-apple-system, BlinkMacSystemFont, Inter, Ubuntu, sans-serif" font-size="13.5" font-weight="600" fill="{C_TEXT}">{html.escape(lbl, quote=True)}</text>'
                f'</g>'
            )
            cx += pw + gap
        return "\n  ".join(out)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Main Tech Stack">
  <defs>
    <style>
      .glass-pill {{ animation: pillGlow 4.8s ease-in-out infinite; }}
      .stack-rim {{ animation: stackRim 9s linear infinite; }}
      @keyframes pillGlow {{
        0%, 100% {{ opacity: 0.88; }}
        50% {{ opacity: 1; }}
      }}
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

  {render_row(row1, 84, 0.0)}
  {render_row(row2, 138, 0.4)}
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    (ASSETS / "hero-main.svg").write_text(build_hero_main(), encoding="utf-8")
    (ASSETS / "about-planet.svg").write_text(build_about_planet(), encoding="utf-8")
    (ASSETS / "stack-showcase.svg").write_text(build_stack_showcase(), encoding="utf-8")

    # 4 social pills
    pills_spec = [
        (
            "pill-linkedin.svg",
            "LinkedIn",
            152,
            "0s",
            [
                '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/>',
                '<rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
            ],
        ),
        (
            "pill-email.svg",
            "Email",
            134,
            "0.4s",
            [
                '<rect x="2" y="4" width="20" height="16" rx="3"/>',
                '<path d="m22 7-10 6L2 7"/>',
            ],
        ),
        (
            "pill-credly.svg",
            "GitHub Cert",
            168,
            "0.8s",
            [
                '<circle cx="12" cy="8" r="6"/>',
                '<path d="M15.5 13.5 17 22l-5-3-5 3 1.5-8.5"/>',
            ],
        ),
        (
            "pill-repos.svg",
            "Repositories",
            170,
            "1.2s",
            [
                '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/>',
            ],
        ),
    ]
    for fname, lbl, pw, d, paths in pills_spec:
        (ASSETS / fname).write_text(build_social_pill(lbl, paths, pw, d), encoding="utf-8")

    # 4 tarjetas de proyecto con preview embebida
    cards_spec = [
        (
            "project-tienda.svg",
            "PROJECT / 01",
            "FREELANCE",
            "Tienda La Doña",
            "E-Commerce para cliente real · Variantes, Carrito, Admin & OTP SMTP",
            ["Java 21", "Spring Boot 3.5", "MySQL", "Thymeleaf"],
            PREVIEWS / "tienda.jpg",
            "0s",
        ),
        (
            "project-misalud.svg",
            "PROJECT / 02",
            "OWN CODE",
            "Mi Salud Platform",
            "4 Portales RBAC · Spring Security Custom Auth · JasperReports · i18n",
            ["Java 17", "Spring Security 6", "MySQL", "ES/EN/PT"],
            PREVIEWS / "misalud.jpg",
            "1.2s",
        ),
        (
            "project-flore.svg",
            "PROJECT / 03",
            "FULL-STACK",
            "Flore Restaurant",
            "Web bilingüe ES/EN · Menú dinámico, Domicilios, Reservas & API REST",
            ["React 19", "Node.js", "MongoDB", "Zod + JWT"],
            PREVIEWS / "flore.jpg",
            "2.4s",
        ),
        (
            "project-misalud-v2.svg",
            "PROJECT / 04",
            "AI-NATIVE ARCH",
            "Mi Salud v2 — Docker",
            "Evolución desacoplada SPA + API REST + PostgreSQL 16 (Dirección IA)",
            ["React + Nginx", "Spring Boot", "PostgreSQL 16", "Docker"],
            PREVIEWS / "misalud_v2.jpg",
            "3.6s",
        ),
    ]
    for fname, idx_l, rb, ttl, sub, tags, prev, d in cards_spec:
        (ASSETS / fname).write_text(
            build_project_card(idx_l, rb, ttl, sub, tags, prev, d),
            encoding="utf-8",
        )

    print("Generated 11 animated SVG assets in", ASSETS)


if __name__ == "__main__":
    main()
