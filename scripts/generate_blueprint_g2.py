#!/usr/bin/env python3
"""
G2 — Animated Engineering Blueprint SVG Generator (Dark & Light Themes)
Generates GitHub-compatible animated SVGs using CSS @keyframes with
@media (prefers-reduced-motion: reduce) fallback and validates well-formed XML.
"""
from __future__ import annotations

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
        "bg": "#0E1217",
        "bg_card": "#151A22",
        "bg_chip": "#12161D",
        "bg_hi": "#1C1712",
        "grid": "#191F27",
        "border": "#2D333B",
        "border_in": "#222832",
        "border_chip": "#30363D",
        "text": "#F0F6FC",
        "text_sub": "#D0D7DE",
        "text_muted": "#9BA3AE",
        "text_dim": "#8B949E",
        "text_foot": "#6E7681",
        "accent": "#FF7900",
    },
    "light": {
        "bg": "#FFFFFF",
        "bg_card": "#F6F8FA",
        "bg_chip": "#FFFFFF",
        "bg_hi": "#FFF5EB",
        "grid": "#EAECEF",
        "border": "#D0D7DE",
        "border_in": "#E1E4E8",
        "border_chip": "#D0D7DE",
        "text": "#1F2328",
        "text_sub": "#24292F",
        "text_muted": "#57606A",
        "text_dim": "#656D76",
        "text_foot": "#6E7781",
        "accent": "#E86B00",
    },
}


def save_svg(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.fromstring(content.encode("utf-8"))
    path.write_text(content, encoding="utf-8")


def build_hero_g2(t: dict[str, str], tid: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 228" width="900" height="228">
  <style>
    @keyframes flowLine {{ from {{ stroke-dashoffset: 40; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes nodeGlow {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    .wire {{ stroke-dasharray: 5 5; animation: flowLine 2.4s linear infinite; }}
    .wire-rev {{ stroke-dasharray: 5 5; animation: flowLine 3.0s linear infinite reverse; }}
    .n1 {{ animation: nodeGlow 3.2s ease-in-out infinite 0s; }}
    .n2 {{ animation: nodeGlow 3.2s ease-in-out infinite 1.0s; }}
    .n3 {{ animation: nodeGlow 3.2s ease-in-out infinite 2.0s; }}
    {REDUCED_MOTION_CSS}
  </style>
  <defs>
    <pattern id="g2Grid_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="0.7"/></pattern>
  </defs>
  <rect width="900" height="228" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="900" height="228" rx="10" fill="url(#g2Grid_{tid})"/>
  <rect x="12" y="12" width="876" height="204" rx="5" fill="none" stroke="{t['border_in']}" stroke-width="0.9"/>
  <g stroke="{t['accent']}" stroke-width="1.2">
    <path d="M 12 28 V 12 H 28"/><path d="M 872 12 H 888 V 28"/>
    <path d="M 12 200 V 216 H 28"/><path d="M 872 216 H 888 V 200"/>
  </g>
  <line x1="12" y1="38" x2="888" y2="38" stroke="{t['border_in']}"/>
  <circle cx="28" cy="25" r="3.2" fill="{t['accent']}" class="n1"/>
  <text x="40" y="29" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.6">ENGINEERING BLUEPRINT // ANIMATED SYSTEMS</text>
  <text x="872" y="29" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">COORD 23.52°S 46.18°W · REV 3.0</text>

  <text x="32" y="94" fill="{t['text']}" font-family="{FONT_SANS}" font-size="36" font-weight="800" letter-spacing="-0.6">GUSTAVO MORAIS</text>
  <line x1="32" y1="108" x2="520" y2="108" stroke="{t['border_in']}"/>
  <line x1="32" y1="108" x2="180" y2="108" stroke="{t['accent']}" stroke-width="2"/>
  <text x="32" y="130" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="0.8">SOFTWARE ENGINEERING · AUTOMATION · AI &amp; INTEGRATION</text>
  <text x="32" y="156" fill="{t['text_muted']}" font-family="{FONT_SANS}" font-size="13">Building governed AI runtimes, industrial SAP/Python pipelines,</text>
  <text x="32" y="174" fill="{t['text_muted']}" font-family="{FONT_SANS}" font-size="13">and modular software architectures with verifiable operational impact.</text>

  <g transform="translate(556, 52)">
    <path d="M 76 34 H 134 V 74 H 164" fill="none" stroke="{t['accent']}" stroke-width="1.5" class="wire"/>
    <path d="M 76 116 H 134 V 74 H 164" fill="none" stroke="{t['accent']}" stroke-width="1.5" class="wire-rev"/>
    <line x1="256" y1="74" x2="294" y2="74" stroke="{t['accent']}" stroke-width="1.5" class="wire"/>
    <rect x="0" y="12" width="110" height="44" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
    <circle cx="12" cy="26" r="3" fill="{t['accent']}" class="n1"/>
    <text x="22" y="29" fill="{t['text']}" font-family="{FONT_MONO}" font-size="9" font-weight="700">AI RUNTIME</text>
    <text x="12" y="45" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="8">SYNAPSE · MCP</text>
    <rect x="0" y="94" width="110" height="44" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
    <circle cx="12" cy="108" r="3" fill="{t['accent']}" class="n2"/>
    <text x="22" y="111" fill="{t['text']}" font-family="{FONT_MONO}" font-size="9" font-weight="700">AUTOMATION</text>
    <text x="12" y="127" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="8">SAP · Python</text>
    <rect x="164" y="46" width="92" height="56" rx="6" fill="{t['bg_hi']}" stroke="{t['accent']}" stroke-width="1.3"/>
    <circle cx="210" cy="60" r="3.5" fill="{t['accent']}" class="n3"/>
    <text x="210" y="77" text-anchor="middle" fill="{t['text']}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">SYSTEMS</text>
    <text x="210" y="91" text-anchor="middle" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="8">Py · TS · SQL</text>
    <rect x="284" y="48" width="32" height="52" rx="4" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
    <text x="300" y="70" text-anchor="middle" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">IO</text>
    <circle cx="300" cy="84" r="3" fill="{t['accent']}" class="n1"/>
  </g>

  <line x1="12" y1="190" x2="888" y2="190" stroke="{t['border_in']}"/>
  <text x="28" y="207" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">GITHUB: <tspan fill="{t['text']}">@SirGusttavo</tspan>   ·   EXP: <tspan fill="{t['text']}">Suzano S.A. (2025–2026)</tspan>   ·   DEGREE: <tspan fill="{t['text']}">Data Science (2026–2028)</tspan></text>
</svg>'''


def build_stack_g2(t: dict[str, str], tid: str) -> str:
    def tech_chip(x, y, w, icon_svg, label, highlight=False):
        stroke = t["accent"] if highlight else t["border_chip"]
        stroke_op = "0.75" if highlight else "1"
        bg = t["bg_hi"] if highlight else t["bg_chip"]
        txt = t["text"] if highlight else t["text_sub"]
        return f'''<g transform="translate({x},{y})">
      <rect width="{w}" height="26" rx="4" fill="{bg}" stroke="{stroke}" stroke-opacity="{stroke_op}"/>
      <g transform="translate(8, 6)">{icon_svg}</g>
      <text x="26" y="17" fill="{txt}" font-family="{FONT_MONO}" font-size="10">{label}</text>
    </g>'''

    acc = t["accent"]
    dim = t["text_dim"]
    ic_code = f'<path d="M4 3L1 7l3 4M10 3l3 4-3 4M8 2L6 12" stroke="{acc}" stroke-width="1.3" fill="none"/>'
    ic_cube = f'<polygon points="7,1 13,4.5 7,8 1,4.5" stroke="{acc}" stroke-width="1.1" fill="none"/><path d="M1 4.5v5L7 13l6-3.5v-5" stroke="{dim}" stroke-width="1" fill="none"/>'
    ic_node = f'<circle cx="7" cy="7" r="4.5" stroke="{acc}" stroke-width="1.2" fill="none"/><circle cx="7" cy="7" r="1.8" fill="{acc}"/>'
    ic_gear = f'<circle cx="7" cy="7" r="3" stroke="{acc}" stroke-width="1.2" fill="none"/><path d="M7 1v2M7 11v2M1 7h2M11 7h2" stroke="{dim}" stroke-width="1.2"/>'
    ic_db   = f'<ellipse cx="7" cy="3.5" rx="5" ry="2" stroke="{acc}" stroke-width="1.1" fill="none"/><path d="M2 3.5v6.5c0 1.1 2.2 2 5 2s5-.9 5-2V3.5" stroke="{dim}" stroke-width="1.1" fill="none"/>'
    ic_api  = f'<rect x="1.5" y="3" width="11" height="8" rx="1.5" stroke="{dim}" stroke-width="1.1" fill="none"/><line x1="4" y1="7" x2="10" y2="7" stroke="{acc}" stroke-width="1.3"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 326" width="900" height="326">
  <style>
    @keyframes busFlow {{ from {{ stroke-dashoffset: 48; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes layerSeq {{ 0%, 100% {{ opacity: 0.45; }} 25% {{ opacity: 1; }} 50% {{ opacity: 0.45; }} }}
    .bus-flow {{ stroke-dasharray: 6 6; animation: busFlow 2.4s linear infinite; }}
    .l4-ind {{ animation: layerSeq 8s ease-in-out infinite 0s; }}
    .l3-ind {{ animation: layerSeq 8s ease-in-out infinite 2s; }}
    .l2-ind {{ animation: layerSeq 8s ease-in-out infinite 4s; }}
    .l1-ind {{ animation: layerSeq 8s ease-in-out infinite 6s; }}
    {REDUCED_MOTION_CSS}
  </style>
  <defs>
    <pattern id="stGrid_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid']}" stroke-width="0.65"/></pattern>
  </defs>
  <rect width="900" height="326" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="900" height="326" rx="10" fill="url(#stGrid_{tid})"/>
  <text x="26" y="28" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.6">FIG 01 // ARCHITECTURE STACK — LAYERED SYSTEM INTEGRATION</text>
  <text x="874" y="28" text-anchor="end" fill="{dim}" font-family="{FONT_MONO}" font-size="9.5">VERIFIED ACROSS 5 PUBLIC REPOS</text>
  <line x1="26" y1="39" x2="874" y2="39" stroke="{t['border_in']}"/>

  <line x1="56" y1="68" x2="56" y2="294" stroke="{t['border']}" stroke-width="2"/>
  <line x1="56" y1="68" x2="56" y2="294" stroke="{acc}" stroke-width="1.6" class="bus-flow"/>
  <line x1="876" y1="78" x2="876" y2="286" stroke="{t['border_in']}" stroke-width="1.2"/>
  <line x1="876" y1="78" x2="876" y2="286" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.2" class="bus-flow"/>

  <g>
    <line x1="56" y1="80" x2="84" y2="80" stroke="{acc}" stroke-width="1.3"/>
    <line x1="56" y1="146" x2="84" y2="146" stroke="{acc}" stroke-width="1.3"/>
    <line x1="56" y1="212" x2="84" y2="212" stroke="{acc}" stroke-width="1.3"/>
    <line x1="56" y1="278" x2="84" y2="278" stroke="{acc}" stroke-width="1.3"/>
    <circle cx="56" cy="80" r="4.2" fill="{acc}" class="l4-ind"/>
    <circle cx="56" cy="146" r="4.2" fill="{acc}" class="l3-ind"/>
    <circle cx="56" cy="212" r="4.2" fill="{acc}" class="l2-ind"/>
    <circle cx="56" cy="278" r="4.2" fill="{acc}" class="l1-ind"/>
    <text x="42" y="84" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L4</text>
    <text x="42" y="150" text-anchor="end" fill="{acc}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L3</text>
    <text x="42" y="216" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L2</text>
    <text x="42" y="282" text-anchor="end" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="10" font-weight="700">L1</text>
  </g>

  <rect x="86" y="54" width="778" height="52" rx="6" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <rect x="86" y="54" width="3" height="52" rx="1.5" fill="{acc}" class="l4-ind"/>
  <text x="102" y="75" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11" font-weight="700">INTERFACE LAYER</text>
  <text x="102" y="92" fill="{dim}" font-family="{FONT_MONO}" font-size="9">Web · 3D · Desktop GUIs</text>
  {tech_chip(278, 67, 94, ic_cube, "Next.js")}
  {tech_chip(380, 67, 86, ic_cube, "React")}
  {tech_chip(474, 67, 134, ic_cube, "Three.js / R3F")}
  {tech_chip(616, 67, 126, ic_api, "Tailwind CSS")}
  {tech_chip(750, 67, 102, ic_api, "Tkinter")}

  <rect x="86" y="120" width="778" height="52" rx="6" fill="{t['bg_hi']}" stroke="{acc}" stroke-opacity="0.65"/>
  <rect x="86" y="120" width="3" height="52" rx="1.5" fill="{acc}" class="l3-ind"/>
  <text x="102" y="141" fill="{acc}" font-family="{FONT_MONO}" font-size="11" font-weight="700">AI &amp; AUTOMATION</text>
  <text x="102" y="158" fill="{t['text_muted']}" font-family="{FONT_MONO}" font-size="9">Agents · ERP · Pipelines</text>
  {tech_chip(278, 133, 114, ic_node, "Gemini API", True)}
  {tech_chip(400, 133, 118, ic_node, "MCP (STDIO)", True)}
  {tech_chip(526, 133, 104, ic_gear, "SAP GUI", True)}
  {tech_chip(638, 133, 102, ic_gear, "Selenium")}
  {tech_chip(748, 133, 104, ic_gear, "pywin32")}

  <rect x="86" y="186" width="778" height="52" rx="6" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <rect x="86" y="186" width="3" height="52" rx="1.5" fill="{acc}" class="l2-ind"/>
  <text x="102" y="207" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11" font-weight="700">BACK-END &amp; APIS</text>
  <text x="102" y="224" fill="{dim}" font-family="{FONT_MONO}" font-size="9">Core Runtime · Contracts</text>
  {tech_chip(278, 199, 96, ic_code, "Python", True)}
  {tech_chip(382, 199, 120, ic_code, "TypeScript", True)}
  {tech_chip(510, 199, 96, ic_api, "Node.js")}
  {tech_chip(614, 199, 104, ic_api, "REST APIs")}
  {tech_chip(726, 199, 64, ic_code, "Zod")}
  {tech_chip(796, 199, 56, ic_code, "SQL")}

  <rect x="86" y="252" width="778" height="52" rx="6" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <rect x="86" y="252" width="3" height="52" rx="1.5" fill="{acc}" class="l1-ind"/>
  <text x="102" y="273" fill="{t['text']}" font-family="{FONT_MONO}" font-size="11" font-weight="700">DATA &amp; ENG. OPS</text>
  <text x="102" y="290" fill="{dim}" font-family="{FONT_MONO}" font-size="9">Storage · ETL · CI/CD</text>
  {tech_chip(278, 265, 114, ic_db, "SQLite WAL")}
  {tech_chip(400, 265, 86, ic_db, "MySQL")}
  {tech_chip(494, 265, 92, ic_db, "pandas")}
  {tech_chip(594, 265, 108, ic_db, "openpyxl")}
  {tech_chip(710, 265, 142, ic_gear, "GitHub Actions")}
</svg>'''


def build_project_blueprints(t: dict[str, str], tid: str) -> dict[str, str]:
    acc = t["accent"]
    anim_css = f"""
  <style>
    @keyframes flowDash {{ from {{ stroke-dashoffset: 32; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes nodePulse {{ 0%, 100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
    .flow {{ stroke-dasharray: 5 5; animation: flowDash 2.6s linear infinite; }}
    .n1 {{ animation: nodePulse 3.6s ease-in-out infinite 0.0s; }}
    .n2 {{ animation: nodePulse 3.6s ease-in-out infinite 0.9s; }}
    .n3 {{ animation: nodePulse 3.6s ease-in-out infinite 1.8s; }}
    .n4 {{ animation: nodePulse 3.6s ease-in-out infinite 2.7s; }}
    {REDUCED_MOTION_CSS}
  </style>"""

    synapse = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 132" width="420" height="132">{anim_css}
  <defs><pattern id="gSyn_{tid}" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" stroke="{t['grid']}" stroke-width="0.6"/></pattern></defs>
  <rect width="420" height="132" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <rect width="420" height="132" rx="8" fill="url(#gSyn_{tid})"/>
  <text x="14" y="21" fill="{acc}" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.2">BP-01 // SYNAPSE · AI EXECUTION RUNTIME</text>
  <line x1="14" y1="28" x2="406" y2="28" stroke="{t['border_in']}"/>
  <line x1="88" y1="74" x2="122" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <line x1="206" y1="74" x2="238" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <line x1="318" y1="74" x2="342" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <rect x="14" y="48" width="74" height="52" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="24" cy="59" r="2.8" fill="{acc}" class="n1"/>
  <text x="32" y="62" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">AGENTS</text>
  <text x="20" y="77" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Gateway</text>
  <text x="20" y="90" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Planner</text>
  <rect x="122" y="44" width="84" height="60" rx="5" fill="{t['bg_hi']}" stroke="{acc}" stroke-opacity="0.8"/>
  <circle cx="132" cy="56" r="2.8" fill="{acc}" class="n2"/>
  <text x="140" y="59" fill="{acc}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">GOVERN</text>
  <text x="128" y="74" fill="{t['text']}" font-family="{FONT_MONO}" font-size="7.5">PolicyEngine</text>
  <text x="128" y="86" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">Default-Deny</text>
  <text x="128" y="97" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">RWLock FIFO</text>
  <rect x="238" y="48" width="80" height="52" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="248" cy="59" r="2.8" fill="{acc}" class="n3"/>
  <text x="256" y="62" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">TOOLS</text>
  <text x="244" y="77" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">21 Internal</text>
  <text x="244" y="90" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">17 MCP STDIO</text>
  <rect x="342" y="48" width="64" height="52" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="352" cy="59" r="2.8" fill="{acc}" class="n4"/>
  <text x="360" y="62" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">AUDIT</text>
  <text x="348" y="77" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">SQLite</text>
  <text x="348" y="90" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">WAL Log</text>
  <text x="14" y="121" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="7.8">8-LAYER ACYCLIC KERNEL · TYPESCRIPT · NODE.JS · ZOD · GEMINI API</text>
</svg>'''

    flow = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 132" width="420" height="132">{anim_css}
  <defs><pattern id="gFlow_{tid}" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" stroke="{t['grid']}" stroke-width="0.6"/></pattern></defs>
  <rect width="420" height="132" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <rect width="420" height="132" rx="8" fill="url(#gFlow_{tid})"/>
  <text x="14" y="21" fill="{acc}" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.2">BP-02 // FLOW · 6-MODULE AUTOMATION SUITE</text>
  <line x1="14" y1="28" x2="406" y2="28" stroke="{t['border_in']}"/>
  <line x1="94" y1="74" x2="128" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <line x1="216" y1="74" x2="248" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <line x1="322" y1="74" x2="344" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <rect x="14" y="46" width="80" height="56" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="24" cy="57" r="2.8" fill="{acc}" class="n1"/>
  <text x="32" y="60" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">INPUTS</text>
  <text x="20" y="75" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">SAP GUI</text>
  <text x="20" y="86" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">SSRS / Web</text>
  <text x="20" y="97" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Excel</text>
  <rect x="128" y="44" width="88" height="60" rx="5" fill="{t['bg_hi']}" stroke="{acc}" stroke-opacity="0.8"/>
  <circle cx="138" cy="56" r="2.8" fill="{acc}" class="n2"/>
  <text x="146" y="59" fill="{acc}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">4x WORKERS</text>
  <text x="134" y="74" fill="{t['text']}" font-family="{FONT_MONO}" font-size="7.5">Parallel SAP</text>
  <text x="134" y="86" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">Selenium Edge</text>
  <text x="134" y="97" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">pywin32 COM</text>
  <rect x="248" y="48" width="74" height="52" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="258" cy="59" r="2.8" fill="{acc}" class="n3"/>
  <text x="266" y="62" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">ETL</text>
  <text x="254" y="77" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">pandas</text>
  <text x="254" y="90" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">openpyxl</text>
  <rect x="344" y="48" width="62" height="52" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="354" cy="59" r="2.8" fill="{acc}" class="n4"/>
  <text x="362" y="62" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">OUT</text>
  <text x="350" y="77" fill="{acc}" font-family="{FONT_MONO}" font-size="8" font-weight="700">&gt;83%</text>
  <text x="350" y="90" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">180+/h</text>
  <text x="14" y="121" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="7.8">SAP BRIDGE · LOT MINER · TECHLYST · PGR · PROD FORGE (SUZANO S.A.)</text>
</svg>'''

    visconf = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 132" width="420" height="132">{anim_css}
  <defs><pattern id="gVis_{tid}" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" stroke="{t['grid']}" stroke-width="0.6"/></pattern></defs>
  <rect width="420" height="132" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <rect width="420" height="132" rx="8" fill="url(#gVis_{tid})"/>
  <text x="14" y="21" fill="{acc}" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.2">BP-03 // VISCONF · BOM &amp; MATERIAL ENGINE</text>
  <line x1="14" y1="28" x2="406" y2="28" stroke="{t['border_in']}"/>
  <line x1="94" y1="74" x2="126" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <line x1="216" y1="74" x2="246" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <line x1="322" y1="74" x2="342" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <rect x="14" y="46" width="80" height="56" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="24" cy="57" r="2.8" fill="{acc}" class="n1"/>
  <text x="32" y="60" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">DATA</text>
  <text x="20" y="75" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">SAP BOM</text>
  <text x="20" y="86" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Inventory</text>
  <text x="20" y="97" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Prod Plan</text>
  <rect x="126" y="44" width="90" height="60" rx="5" fill="{t['bg_hi']}" stroke="{acc}" stroke-opacity="0.8"/>
  <circle cx="136" cy="56" r="2.8" fill="{acc}" class="n2"/>
  <text x="144" y="59" fill="{acc}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">EXPLOSION</text>
  <text x="132" y="74" fill="{t['text']}" font-family="{FONT_MONO}" font-size="7.5">Cross-Check</text>
  <text x="132" y="86" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">Material Calc</text>
  <text x="132" y="97" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">Pallet Needs</text>
  <rect x="246" y="48" width="76" height="52" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="256" cy="59" r="2.8" fill="{acc}" class="n3"/>
  <text x="264" y="62" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">REPORT</text>
  <text x="252" y="77" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">xlwings</text>
  <text x="252" y="90" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Reserves</text>
  <rect x="342" y="48" width="64" height="52" rx="5" fill="{t['bg_card']}" stroke="{acc}" stroke-opacity="0.65"/>
  <circle cx="352" cy="59" r="2.8" fill="{acc}" class="n4"/>
  <text x="360" y="62" fill="{acc}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">-95%</text>
  <text x="348" y="77" fill="{t['text']}" font-family="{FONT_MONO}" font-size="7.8">~40m→2m</text>
  <text x="348" y="90" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.0">5th PRO+</text>
  <text x="14" y="121" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="7.8">5TH PLACE SUMMIT PRO+ · BUILT IN COLLABORATION WITH JOAO PEDRO GAMA</text>
</svg>'''

    cube = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 132" width="420" height="132">{anim_css}
  <defs><pattern id="gCube_{tid}" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" stroke="{t['grid']}" stroke-width="0.6"/></pattern></defs>
  <rect width="420" height="132" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <rect width="420" height="132" rx="8" fill="url(#gCube_{tid})"/>
  <text x="14" y="21" fill="{acc}" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.2">BP-04 // THE CUBE · MODULAR 3D WORKSPACE</text>
  <line x1="14" y1="28" x2="406" y2="28" stroke="{t['border_in']}"/>
  <line x1="102" y1="74" x2="136" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <line x1="258" y1="74" x2="292" y2="74" stroke="{acc}" stroke-width="1.4" class="flow"/>
  <g transform="translate(58, 74)" fill="none">
    <polygon points="0,-28 24,-14 0,0 -24,-14" stroke="{acc}" stroke-width="1.2"/>
    <polygon points="-24,-14 0,0 0,28 -24,14" stroke="{t['text_dim']}" stroke-width="1"/>
    <polygon points="24,-14 0,0 0,28 24,14" stroke="{t['text_dim']}" stroke-width="1"/>
    <polygon points="0,-16 8,-11 0,-6 -8,-11" fill="{acc}" class="n1"/>
    <text x="0" y="38" text-anchor="middle" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.2">56 BLOCKS</text>
  </g>
  <rect x="136" y="44" width="122" height="60" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="146" cy="56" r="2.8" fill="{acc}" class="n2"/>
  <text x="154" y="59" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">MODULES</text>
  <text x="144" y="74" fill="{t['text_sub']}" font-family="{FONT_MONO}" font-size="7.5">Project Explorer</text>
  <text x="144" y="86" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">CLI · Skill Map</text>
  <text x="144" y="97" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Recruiter Mode</text>
  <rect x="292" y="48" width="114" height="52" rx="5" fill="{t['bg_card']}" stroke="{t['border_chip']}"/>
  <circle cx="302" cy="59" r="2.8" fill="{acc}" class="n3"/>
  <text x="310" y="62" fill="{t['text']}" font-family="{FONT_MONO}" font-size="8.5" font-weight="700">DEPLOY</text>
  <text x="298" y="77" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="7.5">Next.js + R3F</text>
  <text x="298" y="90" fill="{acc}" font-family="{FONT_MONO}" font-size="7.5">Live on Vercel</text>
  <text x="14" y="121" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="7.8">THREE.JS · REACT · TYPESCRIPT · TAILWIND CSS · GITHUB SYNC</text>
</svg>'''

    return {
        "bp-synapse.svg": synapse,
        "bp-flow.svg": flow,
        "bp-visconf.svg": visconf,
        "bp-the-cube.svg": cube,
    }


def main() -> None:
    for theme_name, palette in THEMES.items():
        tdir = OUT_BASE / theme_name
        save_svg(tdir / "hero-g2.svg", build_hero_g2(palette, theme_name))
        save_svg(tdir / "stack-g2.svg", build_stack_g2(palette, theme_name))
        for fname, content in build_project_blueprints(palette, theme_name).items():
            save_svg(tdir / fname, content)
    print("Generated and XML-validated 12 G2 blueprint SVGs (6 dark + 6 light).")


if __name__ == "__main__":
    main()
