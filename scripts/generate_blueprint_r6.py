#!/usr/bin/env python3
"""
Round 6 — PT-BR Engineering Blueprint SVG Generator (Dark & Light)
- 100% Brazilian Portuguese labels & headings
- Recognizable vector technology icons + restrained microanimations
- Visually distinct secondary identities for Synapse (nodes/graph) & FLOW (operational pipeline)
- Verified Engineering Impact panel (VISCONF, SAP Bridge, Lot Miner, Techlyst — no PGR)
- Pure CSS @keyframes + @media (prefers-reduced-motion: reduce) static fallback + XML validated.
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
        "bar_bg": "#21262D",
        "text": "#F0F6FC",
        "text_sub": "#D0D7DE",
        "text_muted": "#9BA3AE",
        "text_dim": "#8B949E",
        "text_foot": "#6E7681",
        "accent": "#FF7900",
        "accent_bright": "#FFA64D",
        "status_ok": "#3FB950",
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
        "bar_bg": "#E1E4E8",
        "text": "#1F2328",
        "text_sub": "#24292F",
        "text_muted": "#57606A",
        "text_dim": "#656D76",
        "text_foot": "#6E7781",
        "accent": "#E86B00",
        "accent_bright": "#FF8F2B",
        "status_ok": "#1A7F37",
    },
}


def gear_path(teeth: int, r_outer: float, r_inner: float) -> str:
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
# 01 // HERO PT-BR — MAIOR PROTAGONISMO AO NOME, TEXTO ENXUTO
# =============================================================================
def build_hero_r6(t: dict[str, str], tid: str) -> str:
    acc = t["accent"]
    acc_b = t["accent_bright"]
    gear_big = gear_path(16, 54, 47)
    gear_small = gear_path(10, 22, 17.5)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 236" width="900" height="236">
  <style>
    @keyframes rotCW   {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes rotCCW  {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    @keyframes scanX   {{ 0% {{ transform: translateX(0px); opacity: 0.03; }} 50% {{ opacity: 0.11; }} 100% {{ transform: translateX(840px); opacity: 0.03; }} }}
    @keyframes floatY  {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    @keyframes pulse   {{ 0%, 100% {{ opacity: 0.50; }} 50% {{ opacity: 1; }} }}
    @keyframes packet  {{ from {{ stroke-dashoffset: 180; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes barWave {{ 0%, 100% {{ transform: scaleY(0.38); }} 50% {{ transform: scaleY(1); }} }}
    .rot-cw   {{ transform-box: fill-box; transform-origin: center; animation: rotCW 24s linear infinite; }}
    .rot-ccw  {{ transform-box: fill-box; transform-origin: center; animation: rotCCW 14s linear infinite; }}
    .rot-fast {{ transform-box: fill-box; transform-origin: center; animation: rotCW 10s linear infinite; }}
    .scan     {{ animation: scanX 7.5s ease-in-out infinite alternate; }}
    .cube-flt {{ animation: floatY 3.6s ease-in-out infinite; }}
    .p1 {{ animation: pulse 3.0s ease-in-out infinite 0.0s; }}
    .p2 {{ animation: pulse 3.0s ease-in-out infinite 1.0s; }}
    .p3 {{ animation: pulse 3.0s ease-in-out infinite 2.0s; }}
    .sig-pkt {{ stroke-dasharray: 22 158; animation: packet 2.8s linear infinite; }}
    .w1 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.0s; }}
    .w2 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.25s; }}
    .w3 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.50s; }}
    .w4 {{ transform-box: fill-box; transform-origin: bottom; animation: barWave 1.8s ease-in-out infinite 0.75s; }}
    {REDUCED_MOTION_CSS}
  </style>
  <defs>
    <pattern id="r6Grid_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="0.7"/></pattern>
    <pattern id="r6Maj_{tid}" width="96" height="96" patternUnits="userSpaceOnUse"><rect width="96" height="96" fill="url(#r6Grid_{tid})"/><path d="M96 0H0V96" fill="none" stroke="{t['grid_maj']}" stroke-width="0.9"/></pattern>
    <clipPath id="heroClip6_{tid}"><rect x="12" y="40" width="876" height="154" rx="3"/></clipPath>
  </defs>
  <rect width="900" height="236" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.3"/>
  <rect width="900" height="236" rx="10" fill="url(#r6Maj_{tid})"/>
  <rect x="12" y="12" width="876" height="212" rx="5" fill="none" stroke="{t['border_in']}" stroke-width="1"/>

  <g clip-path="url(#heroClip6_{tid})">
    <rect x="12" y="40" width="30" height="154" fill="{acc}" opacity="0.10" class="scan"/>
  </g>
  <g stroke="{acc}" stroke-width="1.5">
    <path d="M 12 28 V 12 H 28"/><path d="M 872 12 H 888 V 28"/>
    <path d="M 12 208 V 224 H 28"/><path d="M 872 224 H 888 V 208"/>
  </g>

  <!-- Barra Superior PT-BR -->
  <line x1="12" y1="40" x2="888" y2="40" stroke="{t['border_in']}"/>
  <circle cx="28" cy="26" r="3.5" fill="{acc}" class="p1"/>
  <text x="42" y="30" fill="{t['text']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.6">ENGENHARIA DE SISTEMAS // ENGINEERING BLUEPRINT</text>
  <g transform="translate(722, 19)" fill="{acc}">
    <rect x="0"  y="2" width="3" height="12" rx="1" class="w1"/>
    <rect x="5"  y="2" width="3" height="12" rx="1" class="w2"/>
    <rect x="10" y="2" width="3" height="12" rx="1" class="w3"/>
    <rect x="15" y="2" width="3" height="12" rx="1" class="w4"/>
  </g>
  <text x="872" y="30" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="10">@SirGusttavo</text>

  <!-- Nome em Destaque Máximo + Frase Única Objetiva -->
  <text x="34" y="108" fill="{t['text']}" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="-1">GUSTAVO MORAIS<tspan fill="{acc}">.</tspan></text>
  <line x1="34" y1="124" x2="544" y2="124" stroke="{t['border_in']}" stroke-width="1.5"/>
  <line x1="34" y1="124" x2="544" y2="124" stroke="{acc_b}" stroke-width="2.4" stroke-linecap="round" class="sig-pkt"/>
  <rect x="34" y="122.5" width="84" height="3" rx="1.5" fill="{acc}"/>

  <text x="34" y="154" fill="{t['text_sub']}" font-family="{FONT_SANS}" font-size="14.5" font-weight="500">Desenvolvimento de sistemas, automação e orquestração de inteligência artificial.</text>
  <text x="34" y="178" fill="{acc}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.1">BACK-END · AUTOMAÇÃO OPERACIONAL · AGENTES DE IA · INTEGRAÇÃO</text>

  <!-- Núcleo HUD à Direita -->
  <g transform="translate(744, 118)">
    <line x1="-112" y1="0" x2="112" y2="0" stroke="{t['border_in']}" stroke-width="0.9"/>
    <line x1="0" y1="-68" x2="0" y2="68" stroke="{t['border_in']}" stroke-width="0.9"/>
    <g transform="translate(-72, 32)">
      <g class="rot-fast"><path d="{gear_small}" fill="none" stroke="{acc}" stroke-opacity="0.7" stroke-width="1.3"/><circle r="8" fill="none" stroke="{t['border']}" stroke-width="1.2"/><circle r="3" fill="{acc}"/></g>
    </g>
    <g transform="translate(72, -34)">
      <g class="rot-ccw"><path d="{gear_small}" fill="none" stroke="{t['text_dim']}" stroke-opacity="0.7" stroke-width="1.2"/><circle r="8" fill="none" stroke="{acc}" stroke-opacity="0.7" stroke-width="1.1"/><circle r="2.8" fill="{acc}"/></g>
    </g>
    <g class="rot-cw">
      <circle r="64" fill="none" stroke="{t['border']}" stroke-width="1.2" stroke-dasharray="26 10 8 10"/>
      <circle r="57" fill="none" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="18 20 4 14"/>
      <circle cx="64" cy="0" r="3" fill="{acc}"/>
    </g>
    <g class="rot-ccw"><path d="{gear_big}" fill="none" stroke="{acc}" stroke-opacity="0.82" stroke-width="1.3"/></g>
    <g class="cube-flt">
      <polygon points="0,-25 22,-12.5 0,0 -22,-12.5" fill="{t['bg_hi']}" stroke="{acc}" stroke-width="1.5"/>
      <polygon points="-22,-12.5 0,0 0,25 -22,12.5" fill="{t['bg_card']}" stroke="{acc}" stroke-opacity="0.7" stroke-width="1.2"/>
      <polygon points="22,-12.5 0,0 0,25 22,12.5" fill="{t['bg']}" stroke="{t['border_chip']}" stroke-width="1.2"/>
      <polygon points="0,-15 8,-10 0,-5 -8,-10" fill="{acc}" class="p1"/>
      <polygon points="-14,-3 -5,2 -5,11 -14,6" fill="{acc}" opacity="0.85" class="p2"/>
      <polygon points="14,-3 5,2 5,11 14,6" fill="{acc_b}" opacity="0.8" class="p3"/>
    </g>
  </g>

  <line x1="12" y1="196" x2="888" y2="196" stroke="{t['border_in']}"/>
  <circle cx="28" cy="210" r="3" fill="{acc}" class="p1"/>
  <text x="40" y="214" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="10">SISTEMAS: <tspan fill="{t['text']}">Synapse · FLOW · The Cube</tspan>   ·   STACK: <tspan fill="{t['text']}">Python · TypeScript · SQL</tspan></text>
</svg>'''


# =============================================================================
# BOTÕES DE AÇÃO EM PT-BR
# =============================================================================
def build_buttons_pt(t: dict[str, str]) -> dict[str, str]:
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
        "btn-portfolio-pt.svg": make_btn("PORTFÓLIO 3D", "the-cube-portfolio.vercel.app", ic_cube, True, "0.0s"),
        "btn-linkedin-pt.svg": make_btn("LINKEDIN", "gustavo-morais", ic_in, False, "0.9s"),
        "btn-email-pt.svg": make_btn("CONTATO DIRETO", "gmorais.net@outlook.com", ic_mail, False, "1.8s"),
    }


# =============================================================================
# 02 // IMPACTO EM ENGENHARIA (VISCONF, SAP BRIDGE, LOT MINER, TECHLYST)
# =============================================================================
def build_impact_r6(t: dict[str, str], tid: str) -> str:
    acc = t["accent"]

    def card(x, name, big_val, badge, sub, fill_w, cls):
        return f'''<g transform="translate({x}, 46)">
    <rect width="204" height="96" rx="7" fill="{t['bg_card']}" stroke="{t['border_chip']}" stroke-width="1.1"/>
    <circle cx="15" cy="18" r="3" fill="{acc}" class="{cls}"/>
    <text x="26" y="21.5" fill="{acc}" font-family="{FONT_MONO}" font-size="10" font-weight="700">{name}</text>
    <text x="190" y="21.5" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9">{badge}</text>
    <text x="14" y="54" fill="{t['text']}" font-family="{FONT_MONO}" font-size="17" font-weight="800">{big_val}</text>
    <rect x="14" y="66" width="176" height="4.5" rx="2.2" fill="{t['bar_bg']}"/>
    <rect x="14" y="66" width="{fill_w}" height="4.5" rx="2.2" fill="{acc}"/>
    <text x="14" y="85" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9">{sub}</text>
  </g>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 168" width="900" height="168">
  <style>
    @keyframes pDot {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    .d1 {{ animation: pDot 3.2s ease-in-out infinite 0.0s; }}
    .d2 {{ animation: pDot 3.2s ease-in-out infinite 0.8s; }}
    .d3 {{ animation: pDot 3.2s ease-in-out infinite 1.6s; }}
    .d4 {{ animation: pDot 3.2s ease-in-out infinite 2.4s; }}
    {REDUCED_MOTION_CSS}
  </style>
  <defs><pattern id="impGrid6_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="0.65"/></pattern></defs>
  <rect width="900" height="168" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="900" height="168" rx="10" fill="url(#impGrid6_{tid})"/>
  <text x="22" y="28" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.5">DWG-01 // IMPACTO EM ENGENHARIA — RESULTADOS OBSERVADOS</text>
  <text x="878" y="28" text-anchor="end" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">SUÍTE FLOW · VALORES APROXIMADOS</text>
  <line x1="22" y1="37" x2="878" y2="37" stroke="{t['border_in']}"/>

  {card(22,  "VISCONF",    "~40m → ~2m",   "≈ -95%",  "Explosão BOM e insumos",   168, "d1")}
  {card(240, "SAP BRIDGE", "~90m → &lt;15m", "&gt;83%", "Extração SAP paralela",    148, "d2")}
  {card(458, "LOT MINER",  "~1h → &lt;10m",  "≈ -83%",  "Extração SSRS (~2s/lote)", 146, "d3")}
  {card(676, "TECHLYST",   "180+ / hora",  "4x SAP",  "Materiais processados/h",  154, "d4")}

  <text x="22" y="158" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="8.8">Métricas verificadas nos READMEs dos módulos em SirGusttavo/python_automation_process.</text>
</svg>'''


# =============================================================================
# 03 // PROJETOS DIFERENCIADOS: Synapse (Nós/Grafo) & FLOW (Pipeline/Fluxo)
# =============================================================================
def build_project_blueprints_r6(t: dict[str, str], tid: str) -> dict[str, str]:
    acc = t["accent"]
    ok = t["status_ok"]
    mini_gear = gear_path(8, 9, 6.4)
    anim_css = f"""
  <style>
    @keyframes flowDash {{ from {{ stroke-dashoffset: 36; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes nodeAct  {{ 0%, 100% {{ opacity: 0.48; }} 40% {{ opacity: 1; }} 80% {{ opacity: 0.48; }} }}
    @keyframes spinG    {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    .flow   {{ stroke-dasharray: 6 5; animation: flowDash 2.2s linear infinite; }}
    .spin-g {{ transform-box: fill-box; transform-origin: center; animation: spinG 7s linear infinite; }}
    .n1 {{ animation: nodeAct 4.0s ease-in-out infinite 0.0s; }}
    .n2 {{ animation: nodeAct 4.0s ease-in-out infinite 0.8s; }}
    .n3 {{ animation: nodeAct 4.0s ease-in-out infinite 1.6s; }}
    .n4 {{ animation: nodeAct 4.0s ease-in-out infinite 2.4s; }}
    .n5 {{ animation: nodeAct 4.0s ease-in-out infinite 3.2s; }}
    {REDUCED_MOTION_CSS}
  </style>"""

    # --- SYS-01: Synapse (Identidade secundária: NÓS E CONEXÕES DE AGENTES) ---
    def hex_node(cx, cy, title, sub, cls, hi=False):
        bg = t["bg_hi"] if hi else t["bg_card"]
        st = acc if hi else t["border_chip"]
        tc = acc if hi else t["text"]
        pts = f"{cx-56},{cy-24} {cx+56},{cy-24} {cx+68},{cy} {cx+56},{cy+24} {cx-56},{cy+24} {cx-68},{cy}"
        return f'''<g>
    <polygon points="{pts}" fill="{bg}" stroke="{st}" stroke-width="1.3"/>
    <circle cx="{cx-48}" cy="{cy}" r="3.2" fill="{acc}" class="{cls}"/>
    <text x="{cx+4}" y="{cy-3}" text-anchor="middle" fill="{tc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">{title}</text>
    <text x="{cx+4}" y="{cy+12}" text-anchor="middle" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="8.8">{sub}</text>
  </g>'''

    synapse = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 148" width="840" height="148">{anim_css}
  <defs><pattern id="pSyn6_{tid}" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="0.85" fill="{t['grid_maj']}"/></pattern></defs>
  <rect width="840" height="148" rx="9" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="840" height="148" rx="9" fill="url(#pSyn6_{tid})"/>
  <text x="20" y="25" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">SYS-01 // Synapse — ARQUITETURA DE EXECUÇÃO GOVERNADA</text>
  <circle cx="712" cy="21" r="3.4" fill="{acc}" class="n1"/>
  <text x="722" y="25" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">Em desenvolvimento</text>
  <line x1="20" y1="35" x2="820" y2="35" stroke="{t['border_in']}"/>
  <!-- Conexões de nós -->
  <line x1="156" y1="84" x2="184" y2="84" stroke="{acc}" stroke-width="1.8" class="flow"/>
  <line x1="320" y1="84" x2="352" y2="84" stroke="{acc}" stroke-width="1.8" class="flow"/>
  <line x1="488" y1="84" x2="520" y2="84" stroke="{acc}" stroke-width="1.8" class="flow"/>
  <line x1="656" y1="84" x2="684" y2="84" stroke="{acc}" stroke-width="1.8" class="flow"/>
  {hex_node(88,  84, "REQUISIÇÃO",  "CLI / Agente",   "n1")}
  {hex_node(252, 84, "POLÍTICA",    "Default-deny",   "n2", True)}
  {hex_node(420, 84, "EXECUÇÃO",    "WorkspaceLock",  "n3")}
  {hex_node(588, 84, "FERRAMENTAS", "Arquivos · Git", "n4")}
  {hex_node(752, 84, "AUDITORIA",   "SQLite · Pino",  "n5")}
  <text x="20" y="135" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="9">CONTROLE DE PERMISSÕES · ORQUESTRAÇÃO DE AGENTES · ISOLAMENTO · RASTREABILIDADE</text>
</svg>'''

    # --- SYS-02: FLOW (Identidade secundária: PIPELINE DE DADOS E AUTOMAÇÃO) ---
    def pipe_box(x, w, step, title, sub, cls, hi=False, extra=""):
        bg = t["bg_hi"] if hi else t["bg_card"]
        st = acc if hi else t["border_chip"]
        tc = acc if hi else t["text"]
        return f'''<g transform="translate({x}, 48)">
    <rect width="{w}" height="66" rx="6" fill="{bg}" stroke="{st}" stroke-width="1.2"/>
    <rect width="{w}" height="3" rx="1.5" fill="{acc if hi else t['border_in']}"/>
    <circle cx="14" cy="20" r="3" fill="{acc}" class="{cls}"/>
    <text x="24" y="23.5" fill="{tc}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{step} · {title}</text>
    {extra}
    <text x="14" y="47" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.8">{sub}</text>
  </g>'''

    fg = f'<g transform="translate(166, 20)"><g class="spin-g"><path d="{mini_gear}" fill="none" stroke="{acc}" stroke-width="1.15"/><circle r="2.2" fill="{acc}"/></g></g>'
    flow = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 148" width="840" height="148">{anim_css}
  <defs><pattern id="pFlw6_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="0.65"/></pattern></defs>
  <rect width="840" height="148" rx="9" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect width="840" height="148" rx="9" fill="url(#pFlw6_{tid})"/>
  <text x="20" y="25" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">SYS-02 // FLOW — SUÍTE DE AUTOMAÇÃO OPERACIONAL</text>
  <circle cx="758" cy="21" r="3.4" fill="{ok}"/>
  <text x="768" y="25" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">Funcional</text>
  <line x1="20" y1="35" x2="820" y2="35" stroke="{t['border_in']}"/>
  <line x1="194" y1="81" x2="224" y2="81" stroke="{acc}" stroke-width="1.8" class="flow"/>
  <line x1="408" y1="81" x2="438" y2="81" stroke="{acc}" stroke-width="1.8" class="flow"/>
  <line x1="616" y1="81" x2="646" y2="81" stroke="{acc}" stroke-width="1.8" class="flow"/>
  {pipe_box(20,  174, "01", "FONTES",        "SAP GUI · Web · Excel",  "n1")}
  {pipe_box(224, 184, "02", "AUTOMAÇÃO",     "Python · COM · Selenium","n2", True, fg)}
  {pipe_box(438, 178, "03", "PROCESSAMENTO", "Pandas · BOM · Validação","n3")}
  {pipe_box(646, 174, "04", "RESULTADOS",    "Relatórios padronizados","n4")}
  <text x="20" y="135" fill="{t['text_foot']}" font-family="{FONT_MONO}" font-size="9">MÓDULOS EM DESTAQUE: VISCONF · SAP Bridge · Lot Miner · Techlyst</text>
</svg>'''

    return {
        "bp-synapse-r6.svg": synapse,
        "bp-flow-r6.svg": flow,
    }


# =============================================================================
# 04 // STACKS E TECNOLOGIAS — APENAS OS 13 ÍCONES (SEM QUADRADOS, ANIMADOS 1 A 1)
# Python, TypeScript, JavaScript, SQL, Node, Next, MCP, Pandas, Selenium,
# React, Three.js, Tailwind CSS, OpenPyXL
# =============================================================================
def build_stack_r6(t: dict[str, str], tid: str) -> str:
    acc = t["accent"]
    txt = t["text"]
    dim = t["text_dim"]
    bg = t["bg"]

    # 13 crisp 40x40 borderless vector icons, each with its own dedicated microanimation
    ITEMS = [
        ("Python", "ic-py",
         '<g class="a-py"><path d="M20 4c-7.5 0-7 3.2-7 3.2v3.5h7.2v1.2H10.2S5 11.2 5 18.8s4.5 7.4 4.5 7.4h2.7v-3.6s-.2-4.5 4.5-4.5h7.4s4.2 0 4.2-4.2V8.2S29 4 20 4zm-4 2.4a1.4 1.4 0 1 1 0 2.8 1.4 1.4 0 0 1 0-2.8z" fill="#3776AB"/><path d="M20 36c7.5 0 7-3.2 7-3.2v-3.5h-7.2v-1.2h10s5.2.7 5.2-6.9-4.5-7.4-4.5-7.4h-2.7v3.6s.2 4.5-4.5 4.5h-7.4s-4.2 0-4.2 4.2v5.7S11 36 20 36zm4-2.4a1.4 1.4 0 1 1 0-2.8 1.4 1.4 0 0 1 0 2.8z" fill="#FFD43B"/></g>'),
        ("TypeScript", "ic-ts",
         '<g class="a-ts"><rect x="4" y="4" width="32" height="32" rx="6" fill="#3178C6"/><text x="23" y="29" text-anchor="middle" fill="#FFFFFF" font-family="sans-serif" font-size="16" font-weight="800">TS</text></g>'),
        ("JavaScript", "ic-js",
         '<g class="a-js"><rect x="4" y="4" width="32" height="32" rx="6" fill="#F7DF1E"/><text x="23" y="29" text-anchor="middle" fill="#111111" font-family="sans-serif" font-size="16" font-weight="800">JS</text></g>'),
        ("SQL", "ic-sql",
         f'<g class="a-sql"><ellipse cx="20" cy="10" rx="13" ry="5" fill="none" stroke="{acc}" stroke-width="2.4"/><path d="M7 10v20c0 2.8 5.8 5 13 5s13-2.2 13-5V10" fill="none" stroke="{acc}" stroke-width="2.4"/><path d="M7 17c0 2.8 5.8 5 13 5s13-2.2 13-5M7 24c0 2.8 5.8 5 13 5s13-2.2 13-5" fill="none" stroke="{acc}" stroke-opacity="0.7" stroke-width="1.8"/></g>'),
        ("Node", "ic-node",
         '<g class="a-node"><polygon points="20,3 35,11.5 35,28.5 20,37 5,28.5 5,11.5" fill="none" stroke="#5FA04E" stroke-width="2.6"/><text x="20" y="25" text-anchor="middle" fill="#5FA04E" font-family="monospace" font-size="13" font-weight="800">JS</text></g>'),
        ("Next", "ic-next",
         f'<g class="a-next"><circle cx="20" cy="20" r="16" fill="{txt}"/><path d="M13.5 28V12l15 18.5M26.5 12v10.5" stroke="{bg}" stroke-width="2.6" stroke-linecap="round" fill="none"/></g>'),
        ("MCP", "ic-mcp",
         f'<g class="a-mcp"><circle cx="9" cy="20" r="4.5" fill="none" stroke="{acc}" stroke-width="2.3"/><circle cx="31" cy="10" r="4.5" fill="none" stroke="{acc}" stroke-width="2.3"/><circle cx="31" cy="30" r="4.5" fill="none" stroke="{acc}" stroke-width="2.3"/><path d="M13.2 18.2L26.8 11.8M13.2 21.8L26.8 28.2" stroke="{txt}" stroke-width="2.2" class="mcp-wire"/></g>'),
        ("Pandas", "ic-pd",
         f'<g><rect x="11" y="5" width="4.5" height="12" rx="1" fill="{txt}" class="pd1"/><rect x="11" y="20" width="4.5" height="4.5" rx="1" fill="#E70488" class="pd2"/><rect x="11" y="27" width="4.5" height="8" rx="1" fill="{txt}" class="pd3"/><rect x="24" y="5" width="4.5" height="8" rx="1" fill="{txt}" class="pd3"/><rect x="24" y="16" width="4.5" height="4.5" rx="1" fill="#FFCA00" class="pd2"/><rect x="24" y="23" width="4.5" height="12" rx="1" fill="{txt}" class="pd1"/></g>'),
        ("Selenium", "ic-se",
         '<g class="a-se"><rect x="4" y="4" width="32" height="32" rx="7" fill="#43B02A"/><text x="15" y="26" text-anchor="middle" fill="#FFFFFF" font-family="sans-serif" font-size="14" font-weight="800">Se</text><path d="M23 21l4 4 7-8" fill="none" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>'),
        ("React", "ic-react",
         '<g class="a-react"><ellipse cx="20" cy="20" rx="16" ry="6.2" fill="none" stroke="#61DAFB" stroke-width="2"/><ellipse cx="20" cy="20" rx="16" ry="6.2" transform="rotate(60 20 20)" fill="none" stroke="#61DAFB" stroke-width="2"/><ellipse cx="20" cy="20" rx="16" ry="6.2" transform="rotate(120 20 20)" fill="none" stroke="#61DAFB" stroke-width="2"/></g><circle cx="20" cy="20" r="3.2" fill="#61DAFB"/>'),
        ("Three.js", "ic-three",
         f'<g class="a-three"><polygon points="20,4 35,34 5,34" fill="none" stroke="{txt}" stroke-width="2.2" stroke-linejoin="round"/><polygon points="20,15 27.5,30 12.5,30" fill="none" stroke="{acc}" stroke-width="1.8" stroke-linejoin="round"/><line x1="20" y1="4" x2="20" y2="34" stroke="{dim}" stroke-width="1.1"/></g>'),
        ("Tailwind CSS", "ic-tw",
         '<g class="a-tw"><path d="M20 10c-5 0-8 2.5-9 7.5 1.8-2.5 4-3.5 6.5-2.8 1.5.4 2.5 1.5 3.7 2.8 2 2 4.1 4.2 8.8 4.2 5 0 8-2.5 9-7.5-1.8 2.5-4 3.5-6.5 2.8-1.5-.4-2.5-1.5-3.7-2.8C26.8 12.2 24.7 10 20 10zM11 21c-5 0-8 2.5-9 7.5 1.8-2.5 4-3.5 6.5-2.8 1.5.4 2.5 1.5 3.7 2.8 2 2 4.1 4.2 8.8 4.2 5 0 8-2.5 9-7.5-1.8 2.5-4 3.5-6.5 2.8-1.5-.4-2.5-1.5-3.7-2.8C17.8 23.2 15.7 21 11 21z" fill="#38BDF8"/></g>'),
        ("OpenPyXL", "ic-xl",
         f'<g class="a-xl"><rect x="4" y="7" width="32" height="26" rx="4" fill="none" stroke="#217346" stroke-width="2.4"/><line x1="4" y1="15.5" x2="36" y2="15.5" stroke="#217346" stroke-width="1.8"/><line x1="4" y1="24" x2="36" y2="24" stroke="#217346" stroke-width="1.8"/><line x1="15" y1="7" x2="15" y2="33" stroke="#217346" stroke-width="1.8"/><rect x="16.5" y="17" width="17.5" height="5.5" rx="1" fill="{acc}" class="xl-hi"/></g>'),
    ]

    # Row 1: 7 icons (x = 75, 198, 321, 444, 567, 690, 813) | Row 2: 6 icons centered (x = 136, 260, 384, 508, 632, 756)
    coords = [
        (75, 76), (198, 76), (321, 76), (444, 76), (567, 76), (690, 76), (813, 76),
        (136, 174), (260, 174), (384, 174), (508, 174), (632, 174), (756, 174),
    ]

    rendered_icons = []
    for (label, _, svg_body), (cx, cy) in zip(ITEMS, coords):
        rendered_icons.append(f'''  <g transform="translate({cx - 20}, {cy})">
    {svg_body}
    <text x="20" y="58" text-anchor="middle" fill="{t['text_sub']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">{label}</text>
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 264" width="900" height="264">
  <style>
    @keyframes floatA   {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    @keyframes tiltA    {{ 0%, 100% {{ transform: rotate(-4deg); }} 50% {{ transform: rotate(4deg); }} }}
    @keyframes popA     {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(1.08); }} }}
    @keyframes orbitR   {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes swayX    {{ 0%, 100% {{ transform: translateX(-2.5px); }} 50% {{ transform: translateX(2.5px); }} }}
    @keyframes pulseOp  {{ 0%, 100% {{ opacity: 0.6; }} 50% {{ opacity: 1; }} }}
    @keyframes barGrow  {{ 0%, 100% {{ transform: scaleY(0.7); }} 50% {{ transform: scaleY(1.05); }} }}
    @keyframes mcpDash  {{ from {{ stroke-dashoffset: 18; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes railSig  {{ from {{ stroke-dashoffset: 240; }} to {{ stroke-dashoffset: 0; }} }}

    .a-py    {{ transform-box: fill-box; transform-origin: center; animation: tiltA 3.4s ease-in-out infinite 0.0s; }}
    .a-ts    {{ transform-box: fill-box; transform-origin: center; animation: popA 3.2s ease-in-out infinite 0.3s; }}
    .a-js    {{ transform-box: fill-box; transform-origin: center; animation: floatA 2.8s ease-in-out infinite 0.6s; }}
    .a-sql   {{ transform-box: fill-box; transform-origin: center; animation: pulseOp 3.0s ease-in-out infinite 0.9s; }}
    .a-node  {{ transform-box: fill-box; transform-origin: center; animation: popA 3.6s ease-in-out infinite 1.2s; }}
    .a-next  {{ transform-box: fill-box; transform-origin: center; animation: floatA 3.2s ease-in-out infinite 1.5s; }}
    .a-mcp   {{ transform-box: fill-box; transform-origin: center; animation: floatA 3.4s ease-in-out infinite 1.8s; }}
    .mcp-wire {{ stroke-dasharray: 4 3; animation: mcpDash 1.8s linear infinite; }}
    .pd1     {{ transform-box: fill-box; transform-origin: bottom; animation: barGrow 2.4s ease-in-out infinite 0.0s; }}
    .pd2     {{ transform-box: fill-box; transform-origin: center; animation: pulseOp 2.4s ease-in-out infinite 0.5s; }}
    .pd3     {{ transform-box: fill-box; transform-origin: bottom; animation: barGrow 2.4s ease-in-out infinite 1.0s; }}
    .a-se    {{ transform-box: fill-box; transform-origin: center; animation: popA 3.4s ease-in-out infinite 0.4s; }}
    .a-react {{ transform-box: fill-box; transform-origin: center; animation: orbitR 11s linear infinite; }}
    .a-three {{ transform-box: fill-box; transform-origin: center; animation: tiltA 4.0s ease-in-out infinite 0.8s; }}
    .a-tw    {{ transform-box: fill-box; transform-origin: center; animation: swayX 3.0s ease-in-out infinite 1.1s; }}
    .a-xl    {{ transform-box: fill-box; transform-origin: center; animation: floatA 3.3s ease-in-out infinite 1.4s; }}
    .xl-hi   {{ animation: pulseOp 2.2s ease-in-out infinite; }}
    .rail-s  {{ stroke-dasharray: 28 212; animation: railSig 3.6s linear infinite; }}
    {REDUCED_MOTION_CSS}
  </style>
  <defs><pattern id="stGrid6_{tid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="0.6"/></pattern></defs>
  <rect width="900" height="264" rx="10" fill="{bg}" stroke="{t['border']}" stroke-width="1.1"/>
  <rect width="900" height="264" rx="10" fill="url(#stGrid6_{tid})"/>
  <text x="24" y="29" fill="{acc}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.5">DWG-03 // STACKS E TECNOLOGIAS</text>
  <text x="876" y="29" text-anchor="end" fill="{dim}" font-family="{FONT_MONO}" font-size="9.5">13 TECNOLOGIAS PRINCIPAIS</text>
  <line x1="24" y1="40" x2="876" y2="40" stroke="{t['border_in']}"/>
  <line x1="24" y1="40" x2="876" y2="40" stroke="{acc}" stroke-width="1.6" class="rail-s"/>

{chr(10).join(rendered_icons)}
</svg>'''


# =============================================================================
# RODAPÉ EM PT-BR
# =============================================================================
def build_footer_r6(t: dict[str, str]) -> str:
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
  <g transform="translate(30, 31)"><g class="fspin"><path d="{fg}" fill="none" stroke="{acc}" stroke-width="1.2"/><circle r="2.5" fill="{acc}"/></g></g>
  <text x="50" y="35" fill="{t['text']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">ENGENHARIA DE SISTEMAS</text>
  <text x="450" y="35" text-anchor="middle" fill="{t['text_dim']}" font-family="{FONT_MONO}" font-size="9.5">SISTEMAS · AUTOMAÇÃO · INTELIGÊNCIA ARTIFICIAL</text>
  <circle cx="792" cy="31" r="3" fill="{acc}" class="fdot"/>
  <text x="802" y="35" fill="{acc}" font-family="{FONT_MONO}" font-size="10" font-weight="700">SIRGUSTTAVO</text>
</svg>'''


def main() -> None:
    for theme_name, palette in THEMES.items():
        tdir = OUT_BASE / theme_name
        save_svg(tdir / "hero-r6.svg", build_hero_r6(palette, theme_name))
        save_svg(tdir / "impact-r6.svg", build_impact_r6(palette, theme_name))
        save_svg(tdir / "stack-r6.svg", build_stack_r6(palette, theme_name))
        save_svg(tdir / "footer-r6.svg", build_footer_r6(palette))
        for fname, content in build_buttons_pt(palette).items():
            save_svg(tdir / fname, content)
        for fname, content in build_project_blueprints_r6(palette, theme_name).items():
            save_svg(tdir / fname, content)
    print("Generated and XML-validated 18 Round 6 PT-BR SVGs (9 dark + 9 light).")


if __name__ == "__main__":
    main()
