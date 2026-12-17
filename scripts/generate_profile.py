#!/usr/bin/env python3
"""
Animated GitHub Profile SVG Generator (Contribution-Square Terminal Aesthetic)
Generates both Dark and Light theme SVGs and fetches live metrics from
the GitHub GraphQL API when GITHUB_TOKEN is provided.
"""

import json
import math
import os
import random
import urllib.request
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

try:
    from PIL import Image, ImageOps, ImageEnhance
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "scripts" / "config.json"

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "surface": "#161B22",
        "tile_bg": "#161B22",
        "border": "#21262D",
        "border_subtle": "#30363D",
        "text": "#E6EDF3",
        "text_muted": "#8B949E",
        "text_dim": "#6E7681",
        "accent": "#FF7900",
        "accent_bright": "#FFA64D",
        "scale": ["#161B22", "#4D2500", "#8A4200", "#CC6100", "#FF7900"],
        "lang_colors": ["#FF7900", "#CC6100", "#994900", "#6E7681", "#30363D"],
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F6F8FA",
        "tile_bg": "#F6F8FA",
        "border": "#D0D7DE",
        "border_subtle": "#D8DEE4",
        "text": "#1F2328",
        "text_muted": "#57606A",
        "text_dim": "#6E7781",
        "accent": "#E86B00",
        "accent_bright": "#FF7900",
        "scale": ["#EBEDF0", "#FFD9B3", "#FFAF66", "#FF851B", "#E86B00"],
        "lang_colors": ["#E86B00", "#FF8F2B", "#FFB36B", "#8C959F", "#D0D7DE"],
    },
}

FONT_5X7 = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10111", "10001", "10001", "01110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    " ": ["000", "000", "000", "000", "000", "000", "000"],
}

FONT_STACK = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"


def stack_icon_svg(key: str, cx: float, cy: float) -> str:
    """Crisp self-contained inline vector icons centered at (cx, cy), fitting a 32x32 box."""
    x0, y0 = cx - 15, cy - 15
    if key == "python":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#1F2937"/>'
            f'<path d="M{cx-1:.1f},{cy-9:.1f} h4 a4,4 0 0 1 4,4 v3 h-7 a3,3 0 0 0 -3,3 v2 h-2 a3,3 0 0 1 -3,-3 v-4 a4,4 0 0 1 4,-5 z" fill="#3776AB"/>'
            f'<path d="M{cx+1:.1f},{cy+9:.1f} h-4 a4,4 0 0 1 -4,-4 v-3 h7 a3,3 0 0 0 3,-3 v-2 h2 a3,3 0 0 1 3,3 v4 a4,4 0 0 1 -4,5 z" fill="#FFD43B"/>'
            f'<circle cx="{cx-2.5:.1f}" cy="{cy-6:.1f}" r="1.2" fill="#FFFFFF"/>'
            f'<circle cx="{cx+2.5:.1f}" cy="{cy+6:.1f}" r="1.2" fill="#1F2937"/>'
        )
    if key == "typescript":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#3178C6"/>'
            f'<text x="{cx+2:.1f}" y="{cy+9:.1f}" fill="#FFFFFF" font-size="14" font-weight="800" text-anchor="middle">TS</text>'
        )
    if key == "javascript":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#F7DF1E"/>'
            f'<text x="{cx+2:.1f}" y="{cy+9:.1f}" fill="#0D1117" font-size="14" font-weight="800" text-anchor="middle">JS</text>'
        )
    if key == "nodejs":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#1B2E1E"/>'
            f'<polygon points="{cx:.1f},{cy-10:.1f} {cx+9:.1f},{cy-5:.1f} {cx+9:.1f},{cy+5:.1f} {cx:.1f},{cy+10:.1f} {cx-9:.1f},{cy+5:.1f} {cx-9:.1f},{cy-5:.1f}" fill="none" stroke="#539E43" stroke-width="2.2"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.2" fill="#539E43"/>'
        )
    if key == "java":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#2A1B12"/>'
            f'<path d="M{cx-6:.1f},{cy-1:.1f} h10 v6 a4,4 0 0 1 -4,4 h-2 a4,4 0 0 1 -4,-4 z" fill="none" stroke="#ED8B00" stroke-width="1.8"/>'
            f'<path d="M{cx+4:.1f},{cy+1:.1f} h2.5 a2,2 0 0 1 0,4 h-2.5" fill="none" stroke="#ED8B00" stroke-width="1.6"/>'
            f'<path d="M{cx-3:.1f},{cy-4:.1f} q2,-3 0,-5 M{cx+1:.1f},{cy-4:.1f} q2,-3 0,-5" fill="none" stroke="#5382A1" stroke-width="1.5" stroke-linecap="round"/>'
        )
    if key == "react":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#16222B"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="10" ry="4" fill="none" stroke="#61DAFB" stroke-width="1.4"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="10" ry="4" fill="none" stroke="#61DAFB" stroke-width="1.4" transform="rotate(60 {cx:.1f} {cy:.1f})"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="10" ry="4" fill="none" stroke="#61DAFB" stroke-width="1.4" transform="rotate(120 {cx:.1f} {cy:.1f})"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.2" fill="#61DAFB"/>'
        )
    if key == "nextjs":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#111111"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="10.5" fill="none" stroke="#FFFFFF" stroke-width="1.6"/>'
            f'<path d="M{cx-4:.1f},{cy+5:.1f} V{cy-5:.1f} L{cx+5:.1f},{cy+6:.1f} M{cx+4:.1f},{cy-5:.1f} V{cy+1:.1f}" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if key == "tailwind":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#0F2933"/>'
            f'<path d="M{cx-9:.1f},{cy-1:.1f} q3,-5 8,-2 t8,-2 M{cx-9:.1f},{cy+5:.1f} q3,-5 8,-2 t8,-2" fill="none" stroke="#38BDF8" stroke-width="2.4" stroke-linecap="round"/>'
        )
    if key == "mysql":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#182C3D"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy-5.5:.1f}" rx="7.5" ry="3" fill="none" stroke="#4499CC" stroke-width="1.7"/>'
            f'<path d="M{cx-7.5:.1f},{cy-5.5:.1f} v11 a7.5,3 0 0 0 15,0 v-11" fill="none" stroke="#4499CC" stroke-width="1.7"/>'
            f'<path d="M{cx-7.5:.1f},{cy:.1f} a7.5,3 0 0 0 15,0" fill="none" stroke="#F29111" stroke-width="1.4"/>'
        )
    if key == "sqlite":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#0D2738"/>'
            f'<rect x="{cx-7:.1f}" y="{cy-8:.1f}" width="14" height="16" rx="2.5" fill="none" stroke="#61DAFB" stroke-width="1.6"/>'
            f'<line x1="{cx-4:.1f}" y1="{cy-3:.1f}" x2="{cx+4:.1f}" y2="{cy-3:.1f}" stroke="#61DAFB" stroke-width="1.5"/>'
            f'<line x1="{cx-4:.1f}" y1="{cy+1:.1f}" x2="{cx+4:.1f}" y2="{cy+1:.1f}" stroke="#61DAFB" stroke-width="1.5"/>'
            f'<line x1="{cx-4:.1f}" y1="{cy+5:.1f}" x2="{cx+1:.1f}" y2="{cy+5:.1f}" stroke="#FF7900" stroke-width="1.5"/>'
        )
    if key == "pandas":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#150458"/>'
            f'<rect x="{cx-6.5:.1f}" y="{cy-8:.1f}" width="3.2" height="11" rx="1" fill="#FFFFFF"/>'
            f'<rect x="{cx-6.5:.1f}" y="{cy+5:.1f}" width="3.2" height="3.2" rx="1" fill="#FFCA00"/>'
            f'<rect x="{cx+3.3:.1f}" y="{cy-3:.1f}" width="3.2" height="11" rx="1" fill="#FFFFFF"/>'
            f'<rect x="{cx+3.3:.1f}" y="{cy-8:.1f}" width="3.2" height="3.2" rx="1" fill="#E70488"/>'
            f'<rect x="{cx-1.6:.1f}" y="{cy-5:.1f}" width="3.2" height="10" rx="1" fill="#A5B4FC"/>'
        )
    if key == "powerbi":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#2B240D"/>'
            f'<rect x="{cx-7.5:.1f}" y="{cy+1:.1f}" width="3.8" height="7.5" rx="1" fill="#E6AD10"/>'
            f'<rect x="{cx-1.9:.1f}" y="{cy-3.5:.1f}" width="3.8" height="12" rx="1" fill="#F2C811"/>'
            f'<rect x="{cx+3.7:.1f}" y="{cy-8:.1f}" width="3.8" height="16.5" rx="1" fill="#FFE066"/>'
        )
    if key == "selenium":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#163018"/>'
            f'<path d="M{cx-6:.1f},{cy+1:.1f} l4,4.5 l8.5,-9.5" fill="none" stroke="#43B02A" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if key == "sap":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#0B3C5D"/>'
            f'<polygon points="{cx-10:.1f},{cy-6:.1f} {cx+10:.1f},{cy-6:.1f} {cx+4:.1f},{cy+6:.1f} {cx-10:.1f},{cy+6:.1f}" fill="#0FAAFF"/>'
            f'<text x="{cx-2:.1f}" y="{cy+3.5:.1f}" fill="#FFFFFF" font-size="9.5" font-weight="800" text-anchor="middle">SAP</text>'
        )
    if key == "api":
        return (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#2E1A08"/>'
            f'<path d="M{cx-6:.1f},{cy-5:.1f} l-4,5 l4,5 M{cx+6:.1f},{cy-5:.1f} l4,5 l-4,5 M{cx+2:.1f},{cy-6:.1f} l-4,12" fill="none" stroke="#FF7900" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    # git
    return (
        f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="30" rx="6" fill="#2D1612"/>'
        f'<circle cx="{cx-5:.1f}" cy="{cy-5:.1f}" r="2.4" fill="none" stroke="#F05032" stroke-width="1.8"/>'
        f'<circle cx="{cx-5:.1f}" cy="{cy+6:.1f}" r="2.4" fill="none" stroke="#F05032" stroke-width="1.8"/>'
        f'<circle cx="{cx+5:.1f}" cy="{cy:.1f}" r="2.4" fill="none" stroke="#F05032" stroke-width="1.8"/>'
        f'<line x1="{cx-5:.1f}" y1="{cy-2.6:.1f}" x2="{cx-5:.1f}" y2="{cy+3.6:.1f}" stroke="#F05032" stroke-width="1.8"/>'
        f'<path d="M{cx-5:.1f},{cy-2:.1f} Q{cx-1:.1f},{cy:.1f} {cx+2.6:.1f},{cy:.1f}" fill="none" stroke="#F05032" stroke-width="1.8"/>'
    )


def fetch_github_data(username: str, token: str, fallback: dict) -> dict:
    """Fetch real GitHub stats, language breakdown, and contribution calendar via GraphQL."""
    if not token:
        return build_fallback_data(fallback)

    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          totalCommitContributions
          restrictedContributionsCount
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
        pullRequests(first: 1) { totalCount }
        issues(first: 1) { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, orderBy: {field: UPDATED_AT, direction: DESC}) {
          totalCount
          nodes {
            stargazerCount
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name }
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{username}-profile-generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        user = body["data"]["user"]
    except Exception as exc:
        print(f"[warn] GitHub API fetch failed ({exc}); using fallback metrics.")
        return build_fallback_data(fallback)

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-52:]

    days = []
    for w in weeks:
        for d in w["contributionDays"]:
            days.append((d["date"], d["contributionCount"]))

    longest = 0
    running = 0
    for _, cnt in days:
        if cnt > 0:
            running += 1
            longest = max(longest, running)
        else:
            running = 0

    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx][1] == 0:
        idx -= 1
    while idx >= 0 and days[idx][1] > 0:
        current += 1
        idx -= 1

    lang_sizes = {}
    stars = 0
    for repo in user["repositories"]["nodes"]:
        stars += repo["stargazerCount"]
        for edge in repo["languages"]["edges"]:
            lname = edge["node"]["name"]
            lang_sizes[lname] = lang_sizes.get(lname, 0) + edge["size"]

    total_bytes = sum(lang_sizes.values()) or 1
    top_langs = sorted(lang_sizes.items(), key=lambda kv: kv[1], reverse=True)[:5]
    languages = []
    assigned = 0
    for i, (lname, sz) in enumerate(top_langs):
        if i == len(top_langs) - 1:
            pct = max(1, 100 - assigned)
        else:
            pct = max(1, round(sz * 100 / total_bytes))
            assigned += pct
        languages.append({"name": lname, "pct": pct})

    if not languages:
        languages = fallback["languages"]

    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    date_range = f"{days[0][0][:7]} → {days[-1][0][:7]}" if days else "Last 12 months"

    return {
        "stats": {
            "commits": commits,
            "prs": user["pullRequests"]["totalCount"],
            "issues": user["issues"]["totalCount"],
            "stars": stars,
            "repos": user["repositories"]["totalCount"],
        },
        "languages": languages,
        "streak": {
            "total": cal["totalContributions"],
            "current": current,
            "longest": longest,
            "date_range": date_range,
        },
        "calendar_weeks": weeks,
    }


def build_fallback_data(fallback: dict) -> dict:
    rng = random.Random(20260328)
    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=52 * 7 - 1)
    weeks = []
    for w in range(52):
        wdays = []
        for d in range(7):
            day_date = start + timedelta(days=w * 7 + d)
            days_ago = (today - day_date).days
            if days_ago < fallback["streak"]["current"]:
                cnt = rng.randint(2, 9)
            else:
                roll = rng.random()
                if roll < 0.34:
                    cnt = 0
                elif roll < 0.62:
                    cnt = rng.randint(1, 2)
                elif roll < 0.84:
                    cnt = rng.randint(3, 5)
                elif roll < 0.95:
                    cnt = rng.randint(6, 9)
                else:
                    cnt = rng.randint(10, 14)
            wdays.append({"date": day_date.isoformat(), "contributionCount": cnt})
        weeks.append({"contributionDays": wdays})

    return {
        "stats": fallback["stats"],
        "languages": fallback["languages"],
        "streak": fallback["streak"],
        "calendar_weeks": weeks,
    }


def build_mosaic_matrix(avatar_file: Path, size: int = 22) -> list[list[int]]:
    """Convert avatar photo into a 22x22 luminance matrix (0..4), or render an isometric 3D Cube."""
    if HAS_PIL and avatar_file.exists():
        img = Image.open(avatar_file).convert("L")
        img = ImageOps.fit(img, (size, size), method=Image.Resampling.LANCZOS)
        img = ImageEnhance.Contrast(img).enhance(1.35)
        px = img.load()
        return [
            [0 if px[x, y] < 42 else (1 if px[x, y] < 95 else (2 if px[x, y] < 150 else (3 if px[x, y] < 205 else 4)))
             for x in range(size)]
            for y in range(size)
        ]

    # Sharp isometric 3D Cube ("The Cube") in contribution squares
    grid = [[0 for _ in range(size)] for _ in range(size)]
    cx, cy = (size - 1) / 2.0, (size - 1) / 2.0
    for y in range(size):
        for x in range(size):
            dx = (x - cx) / 9.2
            dy = (y - cy) / 9.2
            if abs(dx) <= 0.88 and (abs(dx) * 0.56 + abs(dy)) <= 1.04:
                if dy < -0.52 * abs(dx) + 0.02:
                    lvl = 4 if ((x + y) % 2 == 0 or abs(dx) > 0.7) else 3
                elif dx < 0:
                    lvl = 3 if (x % 2 == 0) else 2
                else:
                    lvl = 2 if (y % 2 == 0) else 1
                if abs(dx) < 0.11 and dy >= 0:
                    lvl = 4
                if abs(dy + 0.52 * abs(dx)) < 0.11:
                    lvl = 4
                grid[y][x] = lvl
            else:
                dist = math.hypot(dx, dy)
                if 1.08 < dist < 1.32 and ((x * 7 + y * 13) % 13 == 0):
                    grid[y][x] = 1
    return grid


def svg_wrap(width: int, height: int, body: str, styles: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" font-family="{FONT_STACK}">\n'
        f"  <style>\n"
        f"    text {{ font-family: {FONT_STACK}; }}\n"
        f"{styles}\n"
        f"  </style>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def render_hero(cfg: dict, t: dict, mosaic: list[list[int]]) -> str:
    w, h = 840, 256
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>'
    ]

    cell, gap = 8, 1.5
    ox, oy = 26, 24
    for r, row in enumerate(mosaic):
        for c, lvl in enumerate(row):
            x = ox + c * (cell + gap)
            y = oy + r * (cell + gap)
            fill = t["scale"][lvl]
            delay = ((r + c) * 0.045) % 2.4
            cls = "sq-alive" if lvl > 0 else "sq-bg"
            parts.append(
                f'  <rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" '
                f'rx="1.8" fill="{fill}" style="animation-delay:{delay:.2f}s"/>'
            )

    name = cfg["display_name"].upper()
    px_size, px_gap, char_gap = 10.5, 2.0, 12.0
    total_cols = sum(len(FONT_5X7.get(ch, FONT_5X7[" "])[0]) for ch in name)
    name_w = total_cols * (px_size + px_gap) + (len(name) - 1) * char_gap
    nx = 276.0
    if nx + name_w > w - 24:
        scale_down = (w - 24 - nx) / name_w
        px_size *= scale_down
        px_gap *= scale_down
        char_gap *= scale_down

    ny = 48.0
    cur_x = nx
    sq_idx = 0
    for ch in name:
        bitmap = FONT_5X7.get(ch, FONT_5X7[" "])
        cols = len(bitmap[0])
        for r, brow in enumerate(bitmap):
            for c, bit in enumerate(brow):
                x = cur_x + c * (px_size + px_gap)
                y = ny + r * (px_size + px_gap)
                if bit == "1":
                    delay = (sq_idx * 0.03) % 2.2
                    fill = t["accent"] if r < 5 else t["scale"][3]
                    parts.append(
                        f'  <rect class="name-px" x="{x:.1f}" y="{y:.1f}" '
                        f'width="{px_size:.1f}" height="{px_size:.1f}" rx="2" '
                        f'fill="{fill}" style="animation-delay:{delay:.2f}s"/>'
                    )
                    sq_idx += 1
                else:
                    parts.append(
                        f'  <rect x="{x:.1f}" y="{y:.1f}" '
                        f'width="{px_size:.1f}" height="{px_size:.1f}" rx="2" '
                        f'fill="{t["surface"]}" opacity="0.45"/>'
                    )
        cur_x += cols * (px_size + px_gap) + char_gap

    line_y = ny + 7 * (px_size + px_gap) + 12
    for i in range(44):
        bx = nx + i * 11.8
        if bx + 8 > w - 28:
            break
        parts.append(
            f'  <rect class="bar-px" x="{bx:.1f}" y="{line_y:.1f}" width="8" height="4" '
            f'rx="1" fill="{t["accent"]}" style="animation-delay:{i*0.06:.2f}s"/>'
        )

    parts.append(
        f'  <text x="{nx:.1f}" y="{line_y + 34:.1f}" fill="{t["text"]}" '
        f'font-size="13.5" font-weight="600">{escape(cfg["tagline"])}</text>'
    )
    parts.append(
        f'  <rect x="{nx:.1f}" y="{line_y + 47:.1f}" width="7" height="7" rx="1.5" fill="{t["accent"]}"/>'
    )
    parts.append(
        f'  <text x="{nx + 14:.1f}" y="{line_y + 54:.1f}" fill="{t["text_muted"]}" '
        f'font-size="11.5" letter-spacing="0.8">{escape(cfg["subline"])}</text>'
    )

    styles = """
    @keyframes buildSquare {
      0% { opacity: 0.14; transform: scale(0.76); }
      18%, 78% { opacity: 1; transform: scale(1); }
      92% { opacity: 0.25; transform: scale(0.85); }
      100% { opacity: 0.14; transform: scale(0.76); }
    }
    @keyframes namePulse {
      0%, 100% { opacity: 0.28; }
      15%, 75% { opacity: 1; }
      88% { opacity: 0.45; }
    }
    @keyframes scanBar {
      0%, 100% { opacity: 0.18; }
      50% { opacity: 1; }
    }
    .sq-alive { transform-box: fill-box; transform-origin: center; animation: buildSquare 8s ease-in-out infinite; }
    .sq-bg { opacity: 0.55; }
    .name-px { animation: namePulse 7s ease-in-out infinite; }
    .bar-px { animation: scanBar 3.6s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_about(cfg: dict, t: dict) -> str:
    w = 840
    entries = cfg["about"]
    row_h = 38
    h = 64 + len(entries) * row_h + 14
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="20" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="29" fill="{t["text"]}" font-size="13.5" font-weight="700">about</text>',
        f'  <text x="92" y="29" fill="{t["text_dim"]}" font-size="11.5">git log --graph</text>',
        f'  <line x1="22" y1="44" x2="{w-22}" y2="44" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    y_first = 74
    y_last = y_first + (len(entries) - 1) * row_h
    parts.append(
        f'  <line x1="34" y1="{y_first}" x2="34" y2="{y_last}" stroke="{t["accent"]}" '
        f'stroke-width="2" stroke-opacity="0.45"/>'
    )
    parts.append(
        f'  <rect class="rail-pulse" x="31" y="{y_first-3}" width="6" height="14" rx="3" fill="{t["accent_bright"]}"/>'
    )

    for i, item in enumerate(entries):
        y = y_first + i * row_h
        delay = i * 0.22
        is_head = bool(item.get("ref"))
        node_fill = t["accent"] if is_head else t["bg"]
        parts.append(f'  <g class="commit-row" style="animation-delay:{delay:.2f}s">')
        parts.append(
            f'    <circle cx="34" cy="{y}" r="4.5" fill="{node_fill}" stroke="{t["accent"]}" stroke-width="2"/>'
        )
        parts.append(
            f'    <text x="52" y="{y+4}" fill="{t["accent"]}" font-size="12" font-weight="600">{escape(item["hash"])}</text>'
        )
        msg_x = 114
        if is_head:
            ref_txt = escape(item["ref"])
            parts.append(
                f'    <text x="{msg_x}" y="{y+4}" fill="{t["accent_bright"]}" font-size="11.5" font-weight="700">{ref_txt}</text>'
            )
            msg_x += len(item["ref"]) * 7.2 + 8
        parts.append(
            f'    <text x="{msg_x:.1f}" y="{y+4}" fill="{t["text"]}" font-size="11.8">{escape(item["message"])}</text>'
        )
        parts.append(
            f'    <text x="{w-24}" y="{y+4}" fill="{t["text_dim"]}" font-size="11" text-anchor="end">{escape(item["date"])}</text>'
        )
        parts.append("  </g>")

    styles = f"""
    @keyframes fadeSlide {{
      0% {{ opacity: 0.28; transform: translateX(-4px); }}
      18%, 85% {{ opacity: 1; transform: translateX(0); }}
      100% {{ opacity: 0.28; transform: translateX(-4px); }}
    }}
    @keyframes railTravel {{
      0% {{ transform: translateY(0px); opacity: 0; }}
      15% {{ opacity: 0.9; }}
      85% {{ opacity: 0.9; }}
      100% {{ transform: translateY({y_last - y_first - 8}px); opacity: 0; }}
    }}
    .commit-row {{ animation: fadeSlide 9s ease-in-out infinite; }}
    .rail-pulse {{ animation: railTravel 4.5s ease-in-out infinite; }}
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_stack(cfg: dict, t: dict) -> str:
    items = cfg["stack"]
    cols = 8
    rows = math.ceil(len(items) / cols)
    w = 840
    h = 62 + rows * 78 + 12
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="20" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="29" fill="{t["text"]}" font-size="13.5" font-weight="700">stack</text>',
        f'  <text x="92" y="29" fill="{t["text_dim"]}" font-size="11.5">ls ~/stack | wc -l  {len(items)}</text>',
        f'  <line x1="22" y1="44" x2="{w-22}" y2="44" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    col_w = (w - 48) / cols
    for idx, item in enumerate(items):
        r = idx // cols
        c = idx % cols
        cx = 24 + c * col_w + col_w / 2
        ty = 64 + r * 78
        delay = (r * 0.35) + (c * 0.08)
        parts.append(f'  <g class="stack-tile" style="animation-delay:{delay:.2f}s">')
        parts.append(
            f'    <rect x="{cx-21:.1f}" y="{ty}" width="42" height="42" rx="9" '
            f'fill="{t["tile_bg"]}" stroke="{t["border_subtle"]}" stroke-width="1"/>'
        )
        parts.append("    " + stack_icon_svg(item["key"], cx, ty + 21))
        parts.append(
            f'    <text x="{cx:.1f}" y="{ty+58:.1f}" fill="{t["text_muted"]}" font-size="10.5" '
            f'text-anchor="middle">{escape(item["name"])}</text>'
        )
        parts.append("  </g>")

    styles = """
    @keyframes tilePop {
      0%, 100% { opacity: 0.45; transform: translateY(3px); }
      18%, 78% { opacity: 1; transform: translateY(0); }
      90% { opacity: 0.6; }
    }
    .stack-tile { animation: tilePop 8s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_stats(metrics: dict, t: dict) -> str:
    w, h = 414, 232
    st = metrics["stats"]
    bars = [
        ("commits", st["commits"]),
        ("PRs", st["prs"]),
        ("issues", st["issues"]),
        ("stars", st["stars"]),
        ("repos", st["repos"]),
    ]
    max_val = max(v for _, v in bars) or 1
    max_rows = 10

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="20" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="37" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">stats</text>',
        f'  <line x1="20" y1="42" x2="{w-20}" y2="42" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    col_w = (w - 44) / len(bars)
    sq = 8.5
    gap = 2.5
    base_y = 194

    for b_idx, (label, val) in enumerate(bars):
        cx = 22 + b_idx * col_w + col_w / 2
        if val <= 0:
            filled_rows = 1
        else:
            ratio = math.log10(val + 1) / math.log10(max_val + 1)
            filled_rows = max(2, min(max_rows, round(ratio * max_rows)))

        bar_x0 = cx - (4 * sq + 3 * gap) / 2
        for r in range(max_rows):
            ry = base_y - (r + 1) * (sq + gap)
            is_active = r < filled_rows
            for c in range(4):
                rx = bar_x0 + c * (sq + gap)
                if is_active:
                    lvl = 4 if r >= filled_rows - 2 else (3 if r >= filled_rows // 2 else 2)
                    fill = t["scale"][lvl]
                    delay = b_idx * 0.22 + r * 0.08
                    parts.append(
                        f'  <rect class="bar-sq" x="{rx:.1f}" y="{ry:.1f}" width="{sq}" height="{sq}" '
                        f'rx="1.8" fill="{fill}" style="animation-delay:{delay:.2f}s"/>'
                    )
                else:
                    parts.append(
                        f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{sq}" height="{sq}" '
                        f'rx="1.8" fill="{t["surface"]}" opacity="0.45"/>'
                    )

        val_y = base_y - filled_rows * (sq + gap) - 8
        parts.append(
            f'  <text class="bar-val" x="{cx:.1f}" y="{val_y:.1f}" fill="{t["text"]}" '
            f'font-size="11.5" font-weight="700" text-anchor="middle" '
            f'style="animation-delay:{b_idx * 0.22 + 0.4:.2f}s">{val:,}</text>'
        )
        parts.append(
            f'  <text x="{cx:.1f}" y="213" fill="{t["text_muted"]}" font-size="10.5" '
            f'text-anchor="middle">{label}</text>'
        )

    styles = """
    @keyframes riseSq {
      0% { opacity: 0.14; }
      16%, 80% { opacity: 1; }
      94%, 100% { opacity: 0.14; }
    }
    .bar-sq { animation: riseSq 7.5s ease-in-out infinite; }
    .bar-val { animation: riseSq 7.5s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_languages(metrics: dict, t: dict) -> str:
    w, h = 414, 232
    langs = metrics["languages"][:5]
    colors = t["lang_colors"]

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="20" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="37" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">languages</text>',
        f'  <line x1="20" y1="42" x2="{w-20}" y2="42" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    cells = []
    for idx, lg in enumerate(langs):
        cells.extend([colors[idx % len(colors)]] * int(lg["pct"]))
    while len(cells) < 100:
        cells.append(colors[-1])
    cells = cells[:100]

    sq, gap = 11.5, 3.0
    ox, oy = 24, 62
    for i, fill in enumerate(cells):
        r = i // 10
        c = i % 10
        x = ox + c * (sq + gap)
        y = oy + r * (sq + gap)
        delay = (r + c) * 0.06
        parts.append(
            f'  <rect class="wf-sq" x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" '
            f'rx="2" fill="{fill}" style="animation-delay:{delay:.2f}s"/>'
        )

    lx, ly = 194, 78
    for idx, lg in enumerate(langs):
        y = ly + idx * 28
        col = colors[idx % len(colors)]
        parts.append(f'  <rect x="{lx}" y="{y-9}" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'  <text x="{lx+17}" y="{y}" fill="{t["text"]}" font-size="12" font-weight="600">{escape(lg["name"])}</text>')
        parts.append(f'  <text x="{w-24}" y="{y}" fill="{t["text_muted"]}" font-size="11.5" text-anchor="end">{lg["pct"]}%</text>')

    styles = """
    @keyframes wfWave {
      0% { opacity: 0.2; transform: scale(0.85); }
      20%, 82% { opacity: 1; transform: scale(1); }
      100% { opacity: 0.2; transform: scale(0.85); }
    }
    .wf-sq { transform-box: fill-box; transform-origin: center; animation: wfWave 8s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_streak(metrics: dict, t: dict) -> str:
    w, h = 840, 198
    st = metrics["streak"]
    weeks = metrics["calendar_weeks"][-52:]

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">streak</text>',
        f'  <line x1="22" y1="42" x2="{w-22}" y2="42" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    ox, oy = 46, 74
    sq, gap = 8.5, 2.3
    step = sq + gap

    seen_month = None
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for wi, wk in enumerate(weeks):
        if wk["contributionDays"]:
            dt_str = wk["contributionDays"][0]["date"]
            m_idx = int(dt_str.split("-")[1]) - 1
            if m_idx != seen_month:
                seen_month = m_idx
                mx = ox + wi * step
                if wi == 0 or mx < ox + 50 * step:
                    parts.append(f'  <text x="{mx:.1f}" y="64" fill="{t["text_dim"]}" font-size="9.5">{month_names[m_idx]}</text>')

    for d_idx, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        dy = oy + d_idx * step + 7
        parts.append(f'  <text x="22" y="{dy:.1f}" fill="{t["text_dim"]}" font-size="9.5">{lbl}</text>')

    for wi, wk in enumerate(weeks):
        for di, day in enumerate(wk["contributionDays"][:7]):
            cnt = day["contributionCount"]
            lvl = 0 if cnt == 0 else (1 if cnt <= 2 else (2 if cnt <= 5 else (3 if cnt <= 8 else 4)))
            x = ox + wi * step
            y = oy + di * step
            cls = "hm-sq" if lvl > 0 else "hm-zero"
            parts.append(
                f'  <rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" '
                f'rx="1.8" fill="{t["scale"][lvl]}" style="animation-delay:{wi*0.08:.2f}s"/>'
            )

    grid_w = len(weeks) * step
    grid_h = 7 * step - gap
    parts.append(
        f'  <rect class="scanner" x="{ox}" y="{oy-2}" width="{step*3:.1f}" height="{grid_h+4:.1f}" '
        f'rx="4" fill="{t["accent_bright"]}" fill-opacity="0.16" stroke="{t["accent"]}" stroke-opacity="0.55" stroke-width="1"/>'
    )

    dx = 632
    parts.append(f'  <line x1="{dx}" y1="54" x2="{dx}" y2="{h-18}" stroke="{t["border"]}" stroke-width="1"/>')

    rx = dx + 20
    parts.append(f'  <text x="{rx}" y="78" fill="{t["accent"]}" font-size="18" font-weight="800">{st["total"]:,}</text>')
    parts.append(f'  <text x="{rx}" y="93" fill="{t["text_muted"]}" font-size="10.2">contributions · {escape(st["date_range"])}</text>')
    parts.append(f'  <text x="{rx}" y="126" fill="{t["text"]}" font-size="16" font-weight="800">{st["current"]} days</text>')
    parts.append(f'  <text x="{rx}" y="140" fill="{t["text_muted"]}" font-size="10.5">current streak</text>')
    parts.append(f'  <text x="{rx}" y="168" fill="{t["text"]}" font-size="16" font-weight="800">{st["longest"]} days</text>')
    parts.append(f'  <text x="{rx}" y="182" fill="{t["text_muted"]}" font-size="10.5">longest streak</text>')

    travel = max(10, grid_w - step * 3)
    styles = f"""
    @keyframes hmGlow {{
      0%, 100% {{ opacity: 0.72; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes sweepScan {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      10% {{ opacity: 1; }}
      90% {{ opacity: 1; }}
      100% {{ transform: translateX({travel:.1f}px); opacity: 0; }}
    }}
    .hm-sq {{ animation: hmGlow 4.5s ease-in-out infinite; }}
    .hm-zero {{ opacity: 0.85; }}
    .scanner {{ animation: sweepScan 6.5s linear infinite; }}
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_projects_header(t: dict) -> str:
    w, h = 840, 44
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="17.5" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="26.5" fill="{t["text"]}" font-size="13.5" font-weight="700">projects</text>',
        f'  <text x="116" y="26.5" fill="{t["text_dim"]}" font-size="11.5">gh repo list --pinned</text>',
    ]
    return svg_wrap(w, h, "\n".join(parts))


def render_project_card(proj: dict, idx: int, t: dict) -> str:
    w, h = 414, 134
    delay = idx * 0.35
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="20" y="21" width="11" height="13" rx="2" fill="none" stroke="{t["text_muted"]}" stroke-width="1.4"/>',
        f'  <line x1="23" y1="25" x2="28" y2="25" stroke="{t["text_muted"]}" stroke-width="1.2"/>',
        f'  <line x1="23" y1="29" x2="28" y2="29" stroke="{t["text_muted"]}" stroke-width="1.2"/>',
        f'  <text x="40" y="32" fill="{t["accent"]}" font-size="13" font-weight="700">{escape(proj["name"])}</text>',
    ]

    badge_x = min(w - 86, 40 + len(proj["name"]) * 8.1 + 10)
    parts.append(
        f'  <rect x="{badge_x:.1f}" y="19" width="48" height="17" rx="8.5" '
        f'fill="{t["surface"]}" stroke="{t["border_subtle"]}"/>'
    )
    parts.append(
        f'  <text x="{badge_x+24:.1f}" y="30.5" fill="{t["text_muted"]}" font-size="9.5" '
        f'text-anchor="middle">{escape(proj["badge"])}</text>'
    )
    parts.append(
        f'  <rect class="proj-dot" x="{w-24}" y="23" width="6" height="6" rx="1.5" '
        f'fill="{t["accent"]}" style="animation-delay:{delay:.2f}s"/>'
    )

    parts.append(f'  <text x="20" y="61" fill="{t["text_muted"]}" font-size="11.2">{escape(proj["desc_line1"])}</text>')
    parts.append(f'  <text x="20" y="79" fill="{t["text_muted"]}" font-size="11.2">{escape(proj["desc_line2"])}</text>')

    parts.append(f'  <circle cx="25" cy="110" r="4" fill="{t["accent"]}"/>')
    parts.append(f'  <text x="35" y="114" fill="{t["text"]}" font-size="11" font-weight="600">{escape(proj["lang"])}</text>')

    tx = 35 + len(proj["lang"]) * 7.0 + 14
    for tag in proj["tags"]:
        tw = len(tag) * 6.4 + 14
        if tx + tw > w - 16:
            break
        parts.append(
            f'  <rect x="{tx:.1f}" y="100" width="{tw:.1f}" height="19" rx="4" '
            f'fill="{t["surface"]}" stroke="{t["border"]}"/>'
        )
        parts.append(
            f'  <text x="{tx + tw/2:.1f}" y="113" fill="{t["text_muted"]}" font-size="9.8" '
            f'text-anchor="middle">{escape(tag)}</text>'
        )
        tx += tw + 7

    styles = """
    @keyframes blinkDot {
      0%, 100% { opacity: 0.25; }
      50% { opacity: 1; }
    }
    .proj-dot { animation: blinkDot 3.2s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_social_button(soc: dict, t: dict) -> str:
    w, h = 201, 48
    icon_type = soc["icon"]
    if icon_type == "cube":
        icon = (
            f'  <polygon points="34,15 42,19.5 42,28.5 34,33 26,28.5 26,19.5" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>'
            f'  <polyline points="26,19.5 34,24 42,19.5" fill="none" stroke="{t["accent"]}" stroke-width="1.4"/>'
            f'  <line x1="34" y1="24" x2="34" y2="33" stroke="{t["accent"]}" stroke-width="1.4"/>'
        )
    elif icon_type == "github":
        # Official-style clean Octocat silhouette scaled to 18x18 at (25, 15)
        icon = (
            f'  <g transform="translate(25,15) scale(0.75)">'
            f'<path fill="{t["accent"]}" d="M12 0.3C5.37 0.3 0 5.67 0 12.3c0 5.3 3.44 9.8 8.21 11.39.6.11.82-.26.82-.58 0-.29-.01-1.05-.02-2.06-3.34.73-4.04-1.61-4.04-1.61-.55-1.39-1.34-1.76-1.34-1.76-1.09-.75.08-.73.08-.73 1.21.08 1.85 1.24 1.85 1.24 1.07 1.84 2.81 1.31 3.5 1 .11-.78.42-1.31.76-1.61-2.67-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.12-.3-.54-1.52.12-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6.01 0c2.29-1.55 3.3-1.23 3.3-1.23.66 1.66.24 2.88.12 3.18.77.84 1.24 1.91 1.24 3.22 0 4.61-2.81 5.63-5.48 5.92.43.37.81 1.1.81 2.22 0 1.61-.01 2.9-.01 3.29 0 .32.22.7.82.58C20.57 22.1 24 17.6 24 12.3 24 5.67 18.63.3 12 .3z"/>'
            f'</g>'
        )
    elif icon_type == "linkedin":
        icon = (
            f'  <rect x="26" y="16" width="16" height="16" rx="3" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>'
            f'  <circle cx="30" cy="20.5" r="1.1" fill="{t["accent"]}"/>'
            f'  <line x1="30" y1="23" x2="30" y2="28.5" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round"/>'
            f'  <path d="M33.5 28.5 V23 M33.5 24.8 C33.5 23 38 23 38 25.2 V28.5" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round"/>'
        )
    else:
        icon = (
            f'  <rect x="25" y="17" width="18" height="14" rx="2.5" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>'
            f'  <polyline points="26,18.5 34,25 42,18.5" fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>'
        )

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="9" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        icon,
        f'  <text x="54" y="28" fill="{t["text"]}" font-size="12.5" font-weight="600">{escape(soc["label"])}</text>',
        f'  <text x="{w-18}" y="28" fill="{t["text_dim"]}" font-size="12" text-anchor="end">↗</text>',
    ]
    return svg_wrap(w, h, "\n".join(parts))


def render_footer(cfg: dict, t: dict) -> str:
    w, h = 840, 74
    ft = cfg["footer"]
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="17" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="26" fill="{t["text"]}" font-size="12.5" font-weight="700">{escape(ft["command"])}</text>',
    ]

    bar_x = 240
    for i in range(28):
        bx = bar_x + i * 11
        parts.append(
            f'  <rect class="push-sq" x="{bx}" y="18" width="7.5" height="7.5" rx="1.5" '
            f'fill="{t["accent"]}" style="animation-delay:{i*0.12:.2f}s"/>'
        )

    parts.append(f'  <text x="22" y="54" fill="{t["text_muted"]}" font-size="11">{escape(ft["status"])}</text>')
    parts.append(
        f'  <text x="{w-22}" y="54" fill="{t["accent"]}" font-size="11" font-weight="600" '
        f'text-anchor="end">{escape(ft["motto"])}</text>'
    )

    styles = """
    @keyframes pushFill {
      0% { opacity: 0.14; }
      18%, 76% { opacity: 1; }
      92%, 100% { opacity: 0.14; }
    }
    .push-sq { animation: pushFill 5.5s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def main() -> None:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    metrics = fetch_github_data(cfg["username"], token, cfg["fallback_metrics"])
    mosaic = build_mosaic_matrix(ROOT / cfg["avatar_path"], size=22)

    for theme_name, palette in THEMES.items():
        if theme_name in cfg.get("accent", {}):
            palette = dict(palette)
            palette["accent"] = cfg["accent"][theme_name]

        out_dir = ROOT / "assets" / theme_name
        out_dir.mkdir(parents=True, exist_ok=True)

        files = {
            "hero.svg": render_hero(cfg, palette, mosaic),
            "about.svg": render_about(cfg, palette),
            "stack.svg": render_stack(cfg, palette),
            "stats.svg": render_stats(metrics, palette),
            "languages.svg": render_languages(metrics, palette),
            "streak.svg": render_streak(metrics, palette),
            "projects-header.svg": render_projects_header(palette),
            "footer.svg": render_footer(cfg, palette),
        }
        for idx, proj in enumerate(cfg["projects"]):
            files[f'{proj["id"]}.svg'] = render_project_card(proj, idx, palette)
        for soc in cfg["socials"]:
            files[f'{soc["id"]}.svg'] = render_social_button(soc, palette)

        for fname, content in files.items():
            (out_dir / fname).write_text(content, encoding="utf-8")

    print("Generated all dark and light SVGs successfully.")


if __name__ == "__main__":
    main()
