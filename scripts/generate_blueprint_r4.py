#!/usr/bin/env python3
"""
Round 4 (v3) — Engineering Blueprint HUD (Iron Man / Precision Telemetry Aesthetic)
Dark & Light GitHub-compatible animated SVGs (pure CSS @keyframes + prefers-reduced-motion):
  - Zero "GM" branding anywhere (uses SIRGUSTTAVO / ENGINEERING SYSTEMS)
  - AI & Agents updated to Antigravity · Codex · Claude · MCP
  - Animated interlocking mechanical gears, HUD concentric rings, animated isometric cube,
    and streaming data packets / live telemetry bars.
"""
from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_BASE = ROOT / "assets" / "blueprint"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

REDUCED_MOTION_CSS = """
    @media (prefers-reduced-motion: reduce) {
      * { animation: none !important; transition: none !important; }
    }
"""

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "bg_card": "#141921",
        "bg_chip": "#10141B",
        "bg_hi": "#1D1610",
        "grid": "#181E27",
        "grid_maj": "#222A36",
        "border": "#2D333B",
        "border_in": "#21262D",
        "border_chip": "#30363D",
        "text": "#F0F6FC",
        "text_sub": "#D0D7DE",
        "text_muted": "#9BA3AE",
        "text_dim": "#8B949E",
        "text_foot": "#6E7681",
        "accent": "#FF7900",
        "accent_bright": "#FFA64D",
    },
    "light": {
        "bg": "#FFFFFF",
        "bg_card": "#F6F8FA",
        "bg_chip": "#FFFFFF",
        "bg_hi": "#FFF5EB",
        "grid": "#ECEFF3",
        "grid_maj": "#DFE4EA",
        "border": "#D0D7DE",
        "border_in": "#E1E4E8",
        "border_chip": "#D0D7DE",
        "text": "#1F2328",
        "text_sub": "#24292F",
        "text_muted": "#57606A",
        "text_dim": "#656D76",
        "text_foot": "#6E7781",
        "accent": "#E86B00",
        "accent_bright": "#FF8F2B",
    },
}


def gear_path(teeth: int, r_outer: float, r_inner: float) -> str:
    """Generate a crisp precision mechanical gear SVG path centered at (0, 0)."""
    pts = []
    step = (2 * math.pi) / teeth
    for i in range(teeth):
        a0 = i * step
        a1 = a0 + step * 0.22
        a2 = a0 + step * 0.34
        a3 = a0 + step * 0.66
        a4 = a0 + step * 0.78
        for r, a in ((r_inner, a0), (r_inner, a1), (r_outer, a2), (r_outer, a3), (r_inner, a4)):
            pts.append(f"{r * math.cos(a):.2f},{r * math.sin(a):.2f}")
    return "M " + " L ".join(pts) + " Z"


def save_svg(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.fromstring(content.encode("utf-8"))
    path.write_text(content, encoding="utf-8")


# =============================================================================
# DWG-00 // HERO — STARK-INSPIRED ENGINEERING HUD (GEARS + CUBE + LIVE DATA)
# =============================================================================
def build_hero_r4(t: dict[str, str], tid: str) -> str:
    acc = t["accent"]
    acc_b = t["accent_bright"]
    gear_big = gear_path(16, 54, 47)
    gear_small = gear_path(10, 22, 17.5)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 256" width="900" height="256">
  <style>
    @keyframes rotCW   {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes rotCCW  {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    @keyframes scanX   {{ 0% {{ transform: translateX(0px); opacity: 0.04; }} 50% {{ opacity: 0.14; }} 100% {{ transform: translateX(840px); opacity: 0.04; }} }}
    @keyframes floatY  {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    @keyframes pulse   {{ 0%, 100% {{ opacity: 0.50; }} 50% {{ opacity: 1; }} }}
    @keyframes packet  {{ from {{ stroke-dashoffset: 180; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes barWave {{ 0%, 100% {{ transform: scaleY(0.38); }} 50% {{ transform: scaleY(1); }} }}
    .rot-cw   {{ transform-box: fill-box; transform-origin: center; animation: rotCW 24s linear infinite; }}
    .rot-ccw  {{ transform-box: fill-box; transform-origin: center; animation: rotCCW 14s linear infinite; }}
    .rot-fast {{ transform-box: fill-box; transform-origin: center; animation: rotCW 10s linear infinite; }}
    .scan     {{ animation: scanX 7s ease-in-out infinite alternate; }}
    .cube-flt {{ animation: floatY 3.6s ease-in-out infinite; }}
    .p1 {{ animation: pulse 3.0s ease-in-out infinite 0.0s; }}
    .p2 {{ animation: pulse 3.0s ease-in-out infinite 1.0s; }}
    .p3 {{ animation: pulse 3.0s ease-in-out infinite 2.0s; }}
    .sig-pkt {{ stroke-dasharray: 22 158; animation: packet 2.8s linear infinite; }}
    .w1 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.0s; }}
    .w2 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.25s; }}
    .w3 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.50s; }}
    .w4 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.75s; }}
    .w5 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 1.00s; }}
    {REDUCED_MOTION_CSS}
  </style>
  <defs>
    <pattern id="r4Grid_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="0.7"/></pattern>
    <pattern id="r4Maj_{tid}" width="96" height="96" patternUnits="userSpaceOnUse"><rect width="96" height="96" fill="url(#r4Grid_{tid})"/><path d="M96 0H0V96" fill="none" stroke="{t['grid_maj']}" stroke-width="0.9"/></pattern>
    <clipPath id="heroClip_{tid}"><rect x="12" y="42" width="876" height="170" rx="3"/></clipPath>
  </defs>
  <!-- Base Canvas -->
  <rect width="900" height="256" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.3"/>
  <rect width="900" height="256" rx="10" fill="url(#r4Maj_{tid})"/>
  <rect x="12" y="12" width="876" height="232" rx="5" fill="none" stroke="{t['border_in']}" stroke-width="1"/>

  <!-- Subtle HUD Scan Beam -->
  <g clip-path="url(#heroClip_{tid})">
    <rect x="12" y="42" width="32" height="170" fill="{acc}" opacity="0.11" class="scan"/>
  </g>

  <!-- Corner HUD Brackets -->
  <g stroke="{acc}" stroke-width="1.5">
    <path d="M 12 30 V 12 H 30"/><path d="M 870 12 H 888 V 30"/>
    <path d="M 12 226 V 244 H 30"/><path d="M 870 244 H 888 V 226"/>
  </g>

  <!-- Top Engineering HUD Rail (ZERO GM) -->
  <line x1="12" y1="42" x2="888" y2="42" stroke="{t['border_in']}"/>
  <circle cx="28" cy="27" r="3.6" fill="{acc}" class="p1"/>
  <text x="42" y="31" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.8">SYS.HUD // ENGINEERING SYSTEMS</text>
  <!-- Animated Live Data Equalizer -->
  <g transform="translate(718, 20)" fill="{acc}">
    <rect x="0"  y="2" width="3" height="13" rx="1" class="w1"/>
    <rect x="5"  y="2" width="3" height="13" rx="1" class="w2"/>
    <rect x="10" y="2" width="3" height="13" rx="1" class="w3"/>
    <rect x="15" y="2" width="3" height="13" rx="1" class="w4"/>
    <rect x="20" y="2" width="3" height="13" rx="1" class="w5"/>
  </g>
  <text x="872" y="31" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="10">SIRGUSTTAVO // REV 4.5</text>

  <!-- Main Display Identity (Left) -->
  <text x="34" y="104" fill="{t['text']}" font-family="{FONT_SANS}" font-size="40" font-weight="800" letter-spacing="-0.8">GUSTAVO MORAIS<tspan fill="{acc}">.</tspan></text>
  <!-- Animated Data Stream Underline -->
  <line x1="34" y1="120" x2="544" y2="120" stroke="{t['border_in']}" stroke-width="1.5"/>
  <line x1="34" y1="120" x2="544" y2="120" stroke="{acc_b}" stroke-width="2.4" stroke-linecap="round" class="sig-pkt"/>
  <rect x="34" y="118.5" width="76" height="3" rx="1.5" fill="{acc}"/>

  <text x="34" y="145" fill="{acc}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.1">SOFTWARE · AUTOMATION · AI &amp; SYSTEMS INTEGRATION</text>
  <text x="34" y="173" fill="{t['text_muted']}" font-family="{FONT_SANS}" font-size="13.5">Architecting back-end systems, industrial automation pipelines,</text>
  <text x="34" y="192" fill="{t['text_muted']}" font-family="{FONT_SANS}" font-size="13.5">and applied AI solutions engineered for precision and real impact.</text>

  <!-- Right Iron-Man HUD Core: Animated Interlocking Gears + Concentric Arcs + Floating Isometric Cube -->
  <g transform="translate(744, 127)">
    <!-- HUD Target Axes -->
    <line x1="-116" y1="0" x2="116" y2="0" stroke="{t['border_in']}" stroke-width="0.9"/>
    <line x1="0" y1="-74" x2="0" y2="74" stroke="{t['border_in']}" stroke-width="0.9"/>

    <!-- Secondary Meshed Mechanical Gear (Bottom-Left) -->
    <g transform="translate(-74, 34)">
      <g class="rot-fast">
        <path d="{gear_small}" fill="none" stroke="{acc}" stroke-opacity="0.7" stroke-width="1.3"/>
        <circle cx="0" cy="0" r="8" fill="none" stroke="{t['border']}" stroke-width="1.2"/>
        <circle cx="0" cy="0" r="3" fill="{acc}"/>
      </g>
    </g>

    <!-- Secondary Meshed Mechanical Gear (Top-Right) -->
    <g transform="translate(74, -36)">
      <g class="rot-ccw">
        <path d="{gear_small}" fill="none" stroke="{t['text_dim']}" stroke-opacity="0.7" stroke-width="1.2"/>
        <circle cx="0" cy="0" r="8" fill="none" stroke="{acc}" stroke-opacity="0.7" stroke-width="1.1"/>
        <circle cx="0" cy="0" r="2.8" fill="{acc}"/>
      </g>
    </g>

    <!-- Outer HUD Segmented Arc Ring (CW) -->
    <g class="rot-cw">
      <circle cx="0" cy="0" r="68" fill="none" stroke="{t['border']}" stroke-width="1.2" stroke-dasharray="28 10 8 10"/>
      <circle cx="0" cy="0" r="61" fill="none" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="18 22 4 14"/>
      <circle cx="68" cy="0" r="3" fill="{acc}"/>
      <circle cx="-68" cy="0" r="2.5" fill="{acc_b}"/>
    </g>

    <!-- Main Precision Mechanical Gear (CCW) -->
    <g class="rot-ccw">
      <path d="{gear_big}" fill="none" stroke="{acc}" stroke-opacity="0.82" stroke-width="1.3"/>
      <circle cx="0" cy="0" r="40" fill="none" stroke="{t['border_chip']}" stroke-width="1"/>
    </g>

    <!-- Inner Animated Floating Isometric Cube -->
    <g class="cube-flt">
      <polygon points="0,-27 24,-13.5 0,0 -24,-13.5" fill="{t['bg_hi']}" stroke="{acc}" stroke-width="1.5"/>
      <polygon points="-24,-13.5 0,0 0,27 -24,13.5" fill="{t['bg_card']}" stroke="{acc}" stroke-opacity="0.7" stroke-width="1.2"/>
      <polygon points="24,-13.5 0,0 0,27 24,13.5" fill="{t['bg']}" stroke="{t['border_chip']}" stroke-width="1.2"/>
      <!-- Glowing Core Facets -->
      <polygon points="0,-16 9,-11 0,-6 -9,-11" fill="{acc}" class="p1"/>
      <polygon points="-15,-3 -6,2 -6,12 -15,7" fill="{acc}" opacity="0.85" class="p2"/>
      <polygon points="15,-3 6,2 6,12 15,7" fill="{acc_b}" opacity="0.8" class="p3"/>
    </g>

    <!-- HUD Telemetry Labels -->
    <text x="-112" y="-58" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="8">HUD.CORE</text>
    <text x="58" y="64" fill="{acc}" font-family="{FONT_MONO}" font-size="8" class="p2">SYNC:ON</text>
  </g>

  <!-- Bottom Coordinate Bar (No ETEC — Clean Industrial Automation) -->
  <line x1="12" y1="212" x2="888" y2="212" stroke="{t['border_in']}"/>
  <circle cx="28" cy="228" r="3" fill="{acc}" class="p1"/>
  <text x="40" y="232" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="10">HANDLE: <tspan fill="{t['text']}">@SirGusttavo</tspan>   ·   DATA SCIENCE: <tspan fill="{t['text']}">Cruzeiro do Sul (2026–2028)</tspan>   ·   <tspan fill="{t['text']}">INDUSTRIAL AUTOMATION</tspan></text>
</svg>'''


# =============================================================================
# CLICKABLE TECHNICAL ACTION BUTTONS (Portfolio, LinkedIn, Email)
# =============================================================================
def build_action_buttons(t: dict[str, str], tid: str) -> dict[str, str]:
    acc = t["accent"]
    def make_btn(label: str, sub: str, icon: str, highlight: bool = False, delay: str = "0s") -> str:
        st = acc if highlight else t["border_chip"]
        bg = t["bg_hi"] if highlight else t["bg_card"]
        lbl_col = acc if highlight else t["text"]
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 284 46" width="284" height="46">
  <style>
    @keyframes dotB {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    .dot {{ animation: dotB 2.8s ease-in-out infinite {delay}; }}
    {REDUCED_MOTION_CSS}
  </style>
  <rect x="1" y="1" width="282" height="44" rx="7" fill="{bg}" stroke="{st}" stroke-width="1.2"/>
  <path d="M 1 11 V 1 H 11" fill="none" stroke="{acc}" stroke-width="1.5"/>
  <path d="M 273 45 H 283 V 35" fill="none" stroke="{acc}" stroke-width="1.5"/>
  <g transform="translate(16, 15)">{icon}</g>
  <text x="42" y="21" fill="{lbl_col}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.1">{label}</text>
  <text x="42" y="36" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">{sub}</text>
  <circle cx="266" cy="23" r="3.2" fill="{acc}" class="dot"/>
</svg>'''

    ic_cube = f'<polygon points="8,0 15,4 8,8 1,4" fill="none" stroke="{acc}" stroke-width="1.3"/><path d="M1 4v7l7 4 7-4V4" fill="none" stroke="{t["text_dim"]}" stroke-width="1.1"/>'
    ic_in   = f'<rect x="1" y="1" width="14" height="14" rx="2.5" fill="none" stroke="{acc}" stroke-width="1.3"/><text x="8" y="11.5" text-anchor="middle" fill="{acc}" font-family="{FONT_MONO}" font-size="9.5" font-weight="800">in</text>'
    ic_mail = f'<rect x="1" y="2.5" width="15" height="11" rx="2" fill="none" stroke="{acc}" stroke-width="1.3"/><path d="M1.5 3.5 L8.5 9 L15.5 3.5" fill="none" stroke="{acc}" stroke-width="1.2"/>'

    return {
        "btn-portfolio.svg": make_btn("PORTFOLIO 3D", "the-cube-portfolio.vercel.app", ic_cube, True, "0.0s"),
        "btn-linkedin.svg": make_btn("LINKEDIN", "gustavo-morais", ic_in, False, "0.9s"),
        "btn-email.svg": make_btn("EMAIL DIRECT", "gmorais.net@outlook.com", ic_mail, False, "1.8s"),
    }


# =============================================================================
# ANIMATED TECHNICAL SECTION DIVIDER (900x22)
# =============================================================================
def build_divider_r4(t: dict[str, str]) -> str:
    acc = t["accent"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 22" width="900" height="22">
  <style>
    @keyframes travel {{ from {{ stroke-dashoffset: 320; }} to {{ stroke-dashoffset: 0; }} }}
    .pulse-line {{ stroke-dasharray: 28 292; animation: travel 3.4s linear infinite; }}
    {REDUCED_MOTION_CSS}
  </style>
  <line x1="0" y1="11" x2="900" y2="11" stroke="{t['border_in']}" stroke-width="1.2"/>
  <line x1="0" y1="11" x2="900" y2="11" stroke="{acc}" stroke-width="1.8" class="pulse-line"/>
  <rect x="444" y="5" width="12" height="12" rx="2" transform="rotate(45 450 11)" fill="{t['bg']}" stroke="{acc}" stroke-width="1.3"/>
  <circle cx="450" cy="11" r="2.2" fill="{acc}"/>
</svg>'''


# =============================================================================
# DWG-01 // ARCHITECTURE STACK — 6 CONNECTED DOMAINS + ANIMATED DATA & GEARS
# =============================================================================
def build_stack_r4(t: dict[str, str], tid: str) -> str:
    acc = t["accent"]
    acc_b = t["accent_bright"]
    mini_gear = gear_path(8, 9, 6.5)

    def domain_box(x, y, idx, title, line1, line2, active=False, cls="d1", extra=""):
        stroke = acc if active else t["border_chip"]
        stroke_op = "0.78" if active else "1"
        bg = t["bg_hi"] if active else t["bg_card"]
        return f'''<g transform="translate({x},{y})">
    <rect width="388" height="92" rx="7" fill="{bg}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="1.2"/>
    <rect width="3.5" height="92" rx="1.5" fill="{acc}" class="{cls}"/>
    <text x="18" y="25" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.2">{idx} // {title}</text>
    {extra}
    <line x1="18" y1="34" x2="370" y2="34" stroke="{t['border_in']}"/>
    <text x="18" y="57" fill="{t['text']}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">{line1}</text>
    <text x="18" y="77" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="11">{line2}</text>
  </g>'''

    gear_badge = f'<g transform="translate(362, 20)"><g class="spin-g"><path d="{mini_gear}" fill="none" stroke="{acc}" stroke-width="1.2"/><circle r="2.5" fill="{acc}"/></g></g>'
    data_bars = f'<g transform="translate(344, 14)" fill="{acc}"><rect x="0" y="3" width="2.5" height="10" rx="1" class="b1"/><rect x="5" y="1" width="2.5" height="12" rx="1" class="b2"/><rect x="10" y="4" width="2.5" height="9" rx="1" class="b3"/><rect x="15" y="2" width="2.5" height="11" rx="1" class="b1"/></g>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 392" width="900" height="392">
  <style>
    @keyframes busFlow {{ from {{ stroke-dashoffset: 60; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes pktShot {{ from {{ stroke-dashoffset: 160; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes domSeq  {{ 0%, 100% {{ opacity: 0.35; }} 25% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes spinG   {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes bWave   {{ 0%, 100% {{ transform: scaleY(0.4); }} 50% {{ transform: scaleY(1); }} }}
    .bus {{ stroke-dasharray: 6 6; animation: busFlow 2.4s linear infinite; }}
    .pkt {{ stroke-dasharray: 14 146; animation: pktShot 2.0s linear infinite; }}
    .spin-g {{ transform-box: fill-box; transform-origin: center; animation: spinG 8s linear infinite; }}
    .b1 {{ transform-box: fill-box; transform-origin: bottom; animation: bWave 1.8s ease-in-out infinite 0.0s; }}
    .b2 {{ transform-box: fill-box; transform-origin: bottom; animation: bWave 1.8s ease-in-out infinite 0.4s; }}
    .b3 {{ transform-box: fill-box; transform-origin: bottom; animation: bWave 1.8s ease-in-out infinite 0.8s; }}
    .d1 {{ animation: domSeq 9s ease-in-out infinite 0.0s; }}
    .d2 {{ animation: domSeq 9s ease-in-out infinite 1.5s; }}
    .d3 {{ animation: domSeq 9s ease-in-out infinite 3.0s; }}
    .d4 {{ animation: domSeq 9s ease-in-out infinite 4.5s; }}
    .d5 {{ animation: domSeq 9s ease-in-out infinite 6.0s; }}
    .d6 {{ animation: domSeq 9s ease-in-out infinite 7.5s; }}
    {REDUCED_MOTION_CSS}
  </style>
  <defs>
    <pattern id="stGridR4_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="0.65"/></pattern>
  </defs>
  <rect width="900" height="392" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="900" height="392" rx="10" fill="url(#stGridR4_{tid})"/>
  <text x="26" y="30" fill="{acc}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.5">DWG-01 // ARCHITECTURE STACK — 6 CONNECTED DOMAINS</text>
  <text x="874" y="30" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="10">CENTRAL DATA BUS · LIVE TELEMETRY</text>
  <line x1="26" y1="42" x2="874" y2="42" stroke="{t['border_in']}"/>

  <!-- Central Vertical System Integration Bus + Bright Streaming Data Packet -->
  <line x1="450" y1="68" x2="450" y2="352" stroke="{t['border']}" stroke-width="2.4"/>
  <line x1="450" y1="68" x2="450" y2="352" stroke="{acc}" stroke-width="1.6" class="bus"/>
  <line x1="450" y1="68" x2="450" y2="352" stroke="{acc_b}" stroke-width="3.2" stroke-linecap="round" class="pkt"/>
  <!-- Horizontal Branches -->
  <line x1="414" y1="106" x2="486" y2="106" stroke="{acc}" stroke-width="1.5" class="bus"/>
  <line x1="414" y1="214" x2="486" y2="214" stroke="{acc}" stroke-width="1.5" class="bus"/>
  <line x1="414" y1="322" x2="486" y2="322" stroke="{acc}" stroke-width="1.5" class="bus"/>
  <!-- Junction Nodes -->
  <circle cx="450" cy="106" r="5" fill="{acc}" class="d1"/>
  <circle cx="450" cy="214" r="5" fill="{acc}" class="d3"/>
  <circle cx="450" cy="322" r="5" fill="{acc}" class="d5"/>

  {domain_box(26, 60, "01", "LANGUAGES", "Python · TypeScript · SQL", "Core programming &amp; query languages", True, "d1")}
  {domain_box(486, 60, "02", "BACKEND &amp; RUNTIME", "Node.js · Next.js API · REST", "Zod validation · Pino structured logs", False, "d2")}
  {domain_box(26, 168, "03", "AI &amp; AGENTS", "Antigravity · Codex · Claude", "MCP (STDIO) · Agent orchestration", True, "d3", data_bars)}
  {domain_box(486, 168, "04", "AUTOMATION &amp; INTEGRATION", "SAP GUI Scripting · Selenium", "pywin32 / COM · xlwings · Multi-session", True, "d4", gear_badge)}
  {domain_box(26, 276, "05", "DATA &amp; STORAGE", "SQLite (WAL) · MySQL · pandas", "openpyxl · ETL &amp; append-only audit logs", False, "d5", data_bars)}
  {domain_box(486, 276, "06", "INTERFACE &amp; APPLICATIONS", "React · Next.js · Three.js / R3F", "Tailwind CSS · Tkinter · GitHub Actions", False, "d6")}
</svg>'''


# =============================================================================
# PROJECT BLUEPRINTS (Synapse, VISCONF with animated gear, The Cube with animated cube)
# =============================================================================
def build_project_blueprints_r4(t: dict[str, str], tid: str) -> dict[str, str]:
    acc = t["accent"]
    mini_gear = gear_path(8, 8.5, 6)
    anim_css = f"""
  <style>
    @keyframes flowDash {{ from {{ stroke-dashoffset: 36; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes nodeAct  {{ 0%, 100% {{ opacity: 0.48; }} 40% {{ opacity: 1; }} 80% {{ opacity: 0.48; }} }}
    @keyframes spinG    {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes fltCube  {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-3px); }} }}
    .flow   {{ stroke-dasharray: 6 5; animation: flowDash 2.2s linear infinite; }}
    .spin-g {{ transform-box: fill-box; transform-origin: center; animation: spinG 7s linear infinite; }}
    .flt-c  {{ animation: fltCube 3.2s ease-in-out infinite; }}
    .n1 {{ animation: nodeAct 4.0s ease-in-out infinite 0.0s; }}
    .n2 {{ animation: nodeAct 4.0s ease-in-out infinite 0.8s; }}
    .n3 {{ animation: nodeAct 4.0s ease-in-out infinite 1.6s; }}
    .n4 {{ animation: nodeAct 4.0s ease-in-out infinite 2.4s; }}
    .n5 {{ animation: nodeAct 4.0s ease-in-out infinite 3.2s; }}
    {REDUCED_MOTION_CSS}
  </style>"""

    def node(x, y, w, h, title, sub1, sub2, cls, hi=False, extra=""):
        bg = t["bg_hi"] if hi else t["bg_card"]
        st = acc if hi else t["border_chip"]
        tc = acc if hi else t["text"]
        return f'''<g transform="translate({x},{y})">
    <rect width="{w}" height="{h}" rx="6" fill="{bg}" stroke="{st}" stroke-width="1.2"/>
    <circle cx="14" cy="18" r="3.4" fill="{acc}" class="{cls}"/>
    <text x="24" y="22" fill="{tc}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{title}</text>
    {extra}
    <text x="14" y="42" fill="{t['text_sub']}" font-family="{FONT_MONO}" font-size="10">{sub1}</text>
    <text x="14" y="58" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">{sub2}</text>
  </g>'''

    def wire(x1, x2, y=82):
        return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{acc}" stroke-width="1.8" class="flow"/>'

    synapse = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 156" width="840" height="156">{anim_css}
  <defs><pattern id="pSyn_{tid}" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{t['grid']}" stroke-width="0.65"/></pattern></defs>
  <rect width="840" height="156" rx="9" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="840" height="156" rx="9" fill="url(#pSyn_{tid})"/>
  <text x="20" y="25" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">DWG-02A // Synapse — GOVERNED AI WORKSPACE ARCHITECTURE</text>
  <text x="820" y="25" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">MAIN: CORE &amp; SECURITY · DEV: GATEWAY &amp; MCP</text>
  <line x1="20" y1="35" x2="820" y2="35" stroke="{t['border_in']}"/>
  {wire(154, 184)}{wire(328, 358)}{wire(494, 524)}{wire(668, 696)}
  {node(20, 48, 134, 70, "REQUEST", "CLI / Runtime", "Zod config", "n1")}
  {node(184, 48, 144, 70, "SECURITY", "PolicyEngine", "Default-deny", "n2", True)}
  {node(358, 48, 136, 70, "CONCURRENCY", "WorkspaceLock", "RWLock FIFO", "n3")}
  {node(524, 48, 144, 70, "TYPED TOOLS", "7 File + 13 Git", "Hook guard", "n4")}
  {node(696, 48, 124, 70, "AUDIT", "node:sqlite", "Pino stderr", "n5")}
  <text x="20" y="142" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="9.5">ACTIVE DEV: Agent Gateway (Antigravity · Codex · Claude) · Planner DAG · MemoryStore · ContextBridge · 17 MCP Tools</text>
</svg>'''

    vis_gear = f'<g transform="translate(116, 18)"><g class="spin-g"><path d="{mini_gear}" fill="none" stroke="{acc}" stroke-width="1.1"/><circle r="2.2" fill="{acc}"/></g></g>'
    visconf = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 156" width="840" height="156">{anim_css}
  <defs><pattern id="pVis_{tid}" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{t['grid']}" stroke-width="0.65"/></pattern></defs>
  <rect width="840" height="156" rx="9" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="840" height="156" rx="9" fill="url(#pVis_{tid})"/>
  <text x="20" y="25" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">DWG-02B // VISCONF — BOM EXPLOSION &amp; MATERIAL PLANNING ENGINE</text>
  <text x="820" y="25" text-anchor="end" fill="{acc}" font-family="{FONT_MONO}" font-size="10" font-weight="700">~40m → ~2m (~95% REDUCTION)</text>
  <line x1="20" y1="35" x2="820" y2="35" stroke="{t['border_in']}"/>
  {wire(160, 190)}{wire(324, 354)}{wire(500, 530)}{wire(668, 696)}
  {node(20, 48, 140, 70, "SAP+SHEETS", "Stock &amp; Plan", "SAP Scripting", "n1")}
  {node(190, 48, 134, 70, "BOM ENGINE", "Explosion", "Product tree", "n2", True, vis_gear)}
  {node(354, 48, 146, 70, "NEEDS CALC", "Requirements", "Cross-check", "n3")}
  {node(530, 48, 138, 70, "MATERIALS", "Inputs &amp;", "Pallet calc", "n4")}
  {node(696, 48, 124, 70, "REPORT", "Excel output", "Reserves", "n5")}
  <text x="20" y="142" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="9.5">PYTHON · SAP GUI SCRIPTING · OPENPYXL · XLWINGS · TKINTER — BUILT IN COLLABORATION WITH PRODUCTION CONTROL</text>
</svg>'''

    cube = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 156" width="840" height="156">{anim_css}
  <defs><pattern id="pCube_{tid}" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{t['grid']}" stroke-width="0.65"/></pattern></defs>
  <rect width="840" height="156" rx="9" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="840" height="156" rx="9" fill="url(#pCube_{tid})"/>
  <text x="20" y="25" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">DWG-02C // THE CUBE — INTERACTIVE 3D PORTFOLIO ARCHITECTURE</text>
  <text x="820" y="25" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">LIVE: THE-CUBE-PORTFOLIO.VERCEL.APP</text>
  <line x1="20" y1="35" x2="820" y2="35" stroke="{t['border_in']}"/>
  {wire(194, 228)}{wire(402, 436)}{wire(608, 642)}
  <g transform="translate(20, 48)">
    <rect width="174" height="70" rx="6" fill="{t['bg_hi']}" stroke="{acc}" stroke-width="1.2"/>
    <g transform="translate(34, 36)">
      <circle r="26" fill="none" stroke="{acc}" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="8 6" class="spin-g"/>
      <g class="flt-c" fill="none">
        <polygon points="0,-20 17,-10 0,0 -17,-10" stroke="{acc}" stroke-width="1.3"/>
        <polygon points="-17,-10 0,0 0,20 -17,10" stroke="{t['text_dim']}" stroke-width="1"/>
        <polygon points="17,-10 0,0 0,20 17,10" stroke="{t['text_dim']}" stroke-width="1"/>
        <polygon points="0,-12 7,-8 0,-4 -7,-8" fill="{acc}" class="n1"/>
      </g>
    </g>
    <text x="68" y="27" fill="{acc}" font-family="{FONT_MONO}" font-size="11" font-weight="700">3D CORE</text>
    <text x="68" y="45" fill="{t['text_sub']}" font-family="{FONT_MONO}" font-size="10">56 Blocks</text>
    <text x="68" y="60" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">Three.js / R3F</text>
  </g>
  {node(228, 48, 174, 70, "EXPLORER", "Project demos", "Terminal CLI", "n2")}
  {node(436, 48, 172, 70, "NAVIGATION", "Skill Map", "Recruiter Mode", "n3")}
  {node(642, 48, 178, 70, "INTEGRATION", "GitHub Sync", "Next.js · Vercel", "n4")}
  <text x="20" y="142" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="9.5">NEXT.JS · REACT · TYPESCRIPT · THREE.JS / REACT THREE FIBER · TAILWIND CSS</text>
</svg>'''

    return {
        "bp-synapse.svg": synapse,
        "bp-visconf.svg": visconf,
        "bp-the-cube.svg": cube,
    }


# =============================================================================
# HUD INSTRUMENTATION FOOTER (ZERO GM, ANIMATED GEAR + DATA WAVE)
# =============================================================================
def build_footer_r4(t: dict[str, str], tid: str) -> str:
    acc = t["accent"]
    fg = gear_path(8, 9, 6.5)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 54" width="900" height="54">
  <style>
    @keyframes footSig {{ from {{ stroke-dashoffset: 240; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes footDot {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    @keyframes spinF   {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    .fsig  {{ stroke-dasharray: 26 214; animation: footSig 3.6s linear infinite; }}
    .fdot  {{ animation: footDot 2.6s ease-in-out infinite; }}
    .fspin {{ transform-box: fill-box; transform-origin: center; animation: spinF 9s linear infinite; }}
    {REDUCED_MOTION_CSS}
  </style>
  <rect width="900" height="54" rx="8" fill="{t['bg_card']}" stroke="{t['border']}" stroke-width="1.1"/>
  <line x1="16" y1="10" x2="884" y2="10" stroke="{t['border_in']}" stroke-width="1"/>
  <line x1="16" y1="10" x2="884" y2="10" stroke="{acc}" stroke-width="1.8" class="fsig"/>
  <g transform="translate(30, 31)">
    <g class="fspin">
      <path d="{fg}" fill="none" stroke="{acc}" stroke-width="1.2"/>
      <circle r="2.5" fill="{acc}"/>
    </g>
  </g>
  <text x="50" y="35" fill="{t['text']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">ENGINEERING SYSTEMS</text>
  <text x="450" y="35" text-anchor="middle" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">SOFTWARE · AUTOMATION · AI &amp; INTEGRATION</text>
  <circle cx="792" cy="31" r="3" fill="{acc}" class="fdot"/>
  <text x="802" y="35" fill="{acc}" font-family="{FONT_MONO}" font-size="10" font-weight="700">SIRGUSTTAVO</text>
</svg>'''


def main() -> None:
    for theme_name, palette in THEMES.items():
        tdir = OUT_BASE / theme_name
        save_svg(tdir / "hero-r4.svg", build_hero_r4(palette, theme_name))
        save_svg(tdir / "divider-r4.svg", build_divider_r4(palette))
        save_svg(tdir / "stack-r4.svg", build_stack_r4(palette, theme_name))
        save_svg(tdir / "footer-r4.svg", build_footer_r4(palette, theme_name))
        for fname, content in build_action_buttons(palette, theme_name).items():
            save_svg(tdir / fname, content)
        for fname, content in build_project_blueprints_r4(palette, theme_name).items():
            save_svg(tdir / fname, content)
    print("Generated and XML-validated all Round 4 v3 HUD SVGs (dark & light).")


if __name__ == "__main__":
    main()
