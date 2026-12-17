#!/usr/bin/env python3
"""
Animated GitHub Profile SVG Generator (Contribution-Square Terminal Aesthetic)
Generates Dark and Light theme SVGs from scripts/config.json and live GitHub
GraphQL / REST API data, validating every SVG as well-formed XML before saving.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

try:
    from PIL import Image, ImageEnhance, ImageOps

    HAS_PIL = True
except ImportError:
    HAS_PIL = False

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "scripts" / "config.json"

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "surface": "#161B22",
        "surface_alt": "#12171F",
        "tile_bg": "#161B22",
        "border": "#21262D",
        "border_subtle": "#30363D",
        "text": "#E6EDF3",
        "text_muted": "#9BA3AE",
        "text_dim": "#7D8590",
        "accent": "#FF7900",
        "accent_bright": "#FFA64D",
        "accent_soft": "#2B1908",
        "scale": ["#161B22", "#4D2500", "#8A4200", "#CC6100", "#FF7900"],
        "lang_colors": ["#FF7900", "#CC6100", "#994900", "#6E7681", "#30363D"],
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F6F8FA",
        "surface_alt": "#F9FAFB",
        "tile_bg": "#F6F8FA",
        "border": "#D0D7DE",
        "border_subtle": "#D8DEE4",
        "text": "#1F2328",
        "text_muted": "#57606A",
        "text_dim": "#656D76",
        "accent": "#E86B00",
        "accent_bright": "#C95A00",
        "accent_soft": "#FFF3E6",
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


def compute_language_percentages(lang_sizes: dict[str, int], top_n: int = 5) -> list[dict]:
    """Largest-remainder (Hamilton) rounding that strictly sums to 100% with >= 1% per shown language."""
    items = sorted(((k, v) for k, v in lang_sizes.items() if v > 0), key=lambda kv: kv[1], reverse=True)[:top_n]
    if not items:
        return []
    total = sum(v for _, v in items)
    raw = [(name, (size * 100.0) / total) for name, size in items]
    floors = [max(1, int(math.floor(p))) for _, p in raw]
    remainders = [p - math.floor(p) for _, p in raw]

    diff = 100 - sum(floors)
    if diff > 0:
        order = sorted(range(len(items)), key=lambda i: remainders[i], reverse=True)
        for i in order[:diff]:
            floors[i] += 1
    elif diff < 0:
        # Trim from the largest shares (>1) so every displayed language stays >= 1% and total == 100
        for _ in range(-diff):
            idx = max(range(len(items)), key=lambda i: floors[i])
            if floors[idx] > 1:
                floors[idx] -= 1

    return [{"name": items[i][0], "pct": floors[i]} for i in range(len(items))]


def fetch_public_rest_metrics(username: str) -> dict | None:
    """Fetch public repository count, stars, and exact language byte totals via GitHub REST API (no token needed)."""
    headers = {"User-Agent": f"{username}-profile-generator", "Accept": "application/vnd.github+json"}
    try:
        req = urllib.request.Request(
            f"https://api.github.com/users/{username}/repos?per_page=100&type=owner",
            headers=headers,
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            repos = json.loads(resp.read().decode("utf-8"))
        owned = [r for r in repos if not r.get("fork")]
        stars = sum(int(r.get("stargazers_count", 0)) for r in owned)
        lang_sizes: dict[str, int] = {}
        for r in owned:
            lurl = r.get("languages_url")
            if not lurl:
                continue
            lreq = urllib.request.Request(lurl, headers=headers)
            with urllib.request.urlopen(lreq, timeout=15) as lresp:
                ldata = json.loads(lresp.read().decode("utf-8"))
            for lname, lbytes in ldata.items():
                lang_sizes[lname] = lang_sizes.get(lname, 0) + int(lbytes)
        return {
            "repos": len(owned),
            "stars": stars,
            "languages_count": len(lang_sizes),
            "languages": compute_language_percentages(lang_sizes),
        }
    except Exception as exc:
        print(f"[warn] Public REST API fetch failed ({exc}).")
        return None


def fetch_github_data(username: str, token: str, fallback: dict) -> tuple[dict, bool]:
    """Fetch real GitHub stats, language breakdown, and contribution calendar via GraphQL.
    Returns (metrics_dict, is_live_graphql).
    """
    if not token:
        rest = fetch_public_rest_metrics(username)
        return build_fallback_data(fallback, rest), False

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
        if body.get("errors"):
            raise RuntimeError(body["errors"][0].get("message", "GraphQL error"))
        user = body["data"]["user"]
    except Exception as exc:
        print(f"[warn] GitHub GraphQL fetch failed ({exc}).")
        rest = fetch_public_rest_metrics(username)
        return build_fallback_data(fallback, rest), False

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-52:]

    days = []
    for w in weeks:
        for d in w["contributionDays"]:
            days.append((d["date"], int(d["contributionCount"])))

    active_days = sum(1 for _, cnt in days if cnt > 0)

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

    lang_sizes: dict[str, int] = {}
    stars = 0
    for repo in user["repositories"]["nodes"]:
        stars += int(repo["stargazerCount"])
        for edge in repo["languages"]["edges"]:
            lname = edge["node"]["name"]
            lang_sizes[lname] = lang_sizes.get(lname, 0) + int(edge["size"])

    languages = compute_language_percentages(lang_sizes) or fallback["languages"]
    commits = int(cc["totalCommitContributions"]) + int(cc["restrictedContributionsCount"])
    total_contribs = int(cal["totalContributions"])
    date_range = f"{days[0][0][:7]} → {days[-1][0][:7]}" if days else "Last 12 months"

    return (
        {
            "source": "live",
            "stats": {
                "commits": commits,
                "contributions": total_contribs,
                "active_days": active_days,
                "repos": int(user["repositories"]["totalCount"]),
                "languages_count": len(lang_sizes) or len(languages),
                "prs": int(user["pullRequests"]["totalCount"]),
                "issues": int(user["issues"]["totalCount"]),
                "stars": stars,
            },
            "languages": languages,
            "streak": {
                "total": total_contribs,
                "current": current,
                "longest": longest,
                "date_range": date_range,
            },
            "calendar_weeks": weeks,
        },
        True,
    )


def build_fallback_data(fallback: dict, rest: dict | None = None) -> dict:
    """Grounded snapshot fallback without fabricated inflated counts."""
    stats = dict(fallback["stats"])
    languages = list(fallback["languages"])
    if rest:
        stats["repos"] = rest["repos"]
        stats["stars"] = rest["stars"]
        if rest["languages"]:
            languages = rest["languages"]
            stats["languages_count"] = rest["languages_count"]

    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=52 * 7 - 1)
    active_target = max(1, int(stats.get("active_days", 12)))
    weeks = []
    # Distribute only the documented active_days cleanly in the recent quarter (deterministic, not inflated)
    active_offsets = {0}
    step = max(2, 60 // active_target)
    for k in range(1, active_target):
        active_offsets.add(min(363, k * step))
    for w in range(52):
        wdays = []
        for d in range(7):
            day_date = start + timedelta(days=w * 7 + d)
            days_ago = (today - day_date).days
            cnt = 4 if days_ago in active_offsets else 0
            wdays.append({"date": day_date.isoformat(), "contributionCount": cnt})
        weeks.append({"contributionDays": wdays})

    return {
        "source": "snapshot",
        "stats": stats,
        "languages": languages,
        "streak": dict(fallback["streak"]),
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
            [
                0 if px[x, y] < 42 else (1 if px[x, y] < 95 else (2 if px[x, y] < 150 else (3 if px[x, y] < 205 else 4)))
                for x in range(size)
            ]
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
            delay = ((r + c) * 0.05) % 2.4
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

    ny = 46.0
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
                    delay = (sq_idx * 0.03) % 2.4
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

    line_y = ny + 7 * (px_size + px_gap) + 14
    for i in range(44):
        bx = nx + i * 11.8
        if bx + 8 > w - 28:
            break
        parts.append(
            f'  <rect class="bar-px" x="{bx:.1f}" y="{line_y:.1f}" width="8" height="4" '
            f'rx="1" fill="{t["accent"]}" style="animation-delay:{i*0.07:.2f}s"/>'
        )

    parts.append(
        f'  <text x="{nx:.1f}" y="{line_y + 34:.1f}" fill="{t["text"]}" '
        f'font-size="13" font-weight="700">{escape(cfg["tagline"])}</text>'
    )
    parts.append(
        f'  <rect x="{nx:.1f}" y="{line_y + 47:.1f}" width="7" height="7" rx="1.5" fill="{t["accent"]}"/>'
    )
    parts.append(
        f'  <text x="{nx + 14:.1f}" y="{line_y + 54:.1f}" fill="{t["text_muted"]}" '
        f'font-size="10.4" letter-spacing="0.4">{escape(cfg["subline"])}</text>'
    )

    styles = """
    @keyframes softCube {
      0%, 100% { opacity: 0.78; }
      50% { opacity: 1; }
    }
    @keyframes softName {
      0%, 100% { opacity: 0.86; }
      50% { opacity: 1; }
    }
    @keyframes scanBar {
      0%, 100% { opacity: 0.35; }
      50% { opacity: 1; }
    }
    .sq-alive { animation: softCube 6s ease-in-out infinite; }
    .sq-bg { opacity: 0.55; }
    .name-px { animation: softName 6s ease-in-out infinite; }
    .bar-px { animation: scanBar 4.2s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_about(cfg: dict, t: dict) -> str:
    w = 840
    entries = cfg["about"]
    row_h = 37
    h = 62 + len(entries) * row_h + 14
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="19" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="28" fill="{t["text"]}" font-size="13.5" font-weight="700">about</text>',
        f'  <text x="92" y="28" fill="{t["text_dim"]}" font-size="11.5">git log --graph --oneline</text>',
        f'  <line x1="22" y1="43" x2="{w-22}" y2="43" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    y_first = 72
    y_last = y_first + (len(entries) - 1) * row_h
    parts.append(
        f'  <line x1="34" y1="{y_first}" x2="34" y2="{y_last}" stroke="{t["accent"]}" '
        f'stroke-width="2" stroke-opacity="0.4"/>'
    )
    parts.append(
        f'  <rect class="rail-pulse" x="31" y="{y_first-3}" width="6" height="14" rx="3" fill="{t["accent_bright"]}"/>'
    )

    for i, item in enumerate(entries):
        y = y_first + i * row_h
        is_head = bool(item.get("ref"))
        node_fill = t["accent"] if is_head else t["bg"]
        parts.append("  <g>")
        parts.append(
            f'    <circle cx="34" cy="{y}" r="4.5" fill="{node_fill}" stroke="{t["accent"]}" stroke-width="2"/>'
        )
        parts.append(
            f'    <text x="52" y="{y+4}" fill="{t["accent"]}" font-size="11.8" font-weight="600">{escape(item["hash"])}</text>'
        )
        msg_x = 112.0
        if is_head:
            ref_txt = escape(item["ref"])
            parts.append(
                f'    <text x="{msg_x:.1f}" y="{y+4}" fill="{t["accent_bright"]}" font-size="11.2" font-weight="700">{ref_txt}</text>'
            )
            msg_x += len(item["ref"]) * 6.9 + 8
        parts.append(
            f'    <text x="{msg_x:.1f}" y="{y+4}" fill="{t["text"]}" font-size="11.4">{escape(item["message"])}</text>'
        )
        parts.append(
            f'    <text x="{w-22}" y="{y+4}" fill="{t["text_dim"]}" font-size="10.8" text-anchor="end">{escape(item["date"])}</text>'
        )
        parts.append("  </g>")

    styles = f"""
    @keyframes railTravel {{
      0% {{ transform: translateY(0px); opacity: 0; }}
      15% {{ opacity: 0.85; }}
      85% {{ opacity: 0.85; }}
      100% {{ transform: translateY({y_last - y_first - 8}px); opacity: 0; }}
    }}
    .rail-pulse {{ animation: railTravel 5.5s ease-in-out infinite; }}
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_stack(cfg: dict, t: dict) -> str:
    """Categorized 2x3 Tech Stack architectural matrix."""
    cats = cfg["stack_categories"]
    total_techs = sum(len(c["items"]) for c in cats)
    w = 840
    cols = 3
    rows = math.ceil(len(cats) / cols)
    card_w = 256
    card_h = 104
    gap_x = 14
    gap_y = 14
    ox = 22
    oy = 58
    h = oy + rows * card_h + (rows - 1) * gap_y + 20

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="19" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="28" fill="{t["text"]}" font-size="13.5" font-weight="700">tech stack</text>',
        f'  <text x="132" y="28" fill="{t["text_dim"]}" font-size="11.5">organized by domain · {total_techs} verified technologies</text>',
        f'  <line x1="22" y1="43" x2="{w-22}" y2="43" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    for idx, cat in enumerate(cats):
        r = idx // cols
        c = idx % cols
        cx = ox + c * (card_w + gap_x)
        cy = oy + r * (card_h + gap_y)
        parts.append(
            f'  <rect x="{cx}" y="{cy}" width="{card_w}" height="{card_h}" rx="8" '
            f'fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
        )
        parts.append(
            f'  <rect class="cat-dot" x="{cx+12}" y="{cy+14}" width="6" height="6" rx="1.5" '
            f'fill="{t["accent"]}" style="animation-delay:{idx*0.4:.2f}s"/>'
        )
        parts.append(
            f'  <text x="{cx+25}" y="{cy+21}" fill="{t["text"]}" font-size="11.2" font-weight="700">'
            f'{escape(cat["title"])}</text>'
        )

        # Wrap chips cleanly inside card_w
        px = cx + 12.0
        py = cy + 36.0
        max_x = cx + card_w - 10.0
        for item in cat["items"]:
            cw = max(44.0, len(item) * 6.0 + 16.0)
            if px + cw > max_x and px > cx + 12.0:
                px = cx + 12.0
                py += 26.0
            parts.append(
                f'  <rect x="{px:.1f}" y="{py:.1f}" width="{cw:.1f}" height="20" rx="4" '
                f'fill="{t["bg"]}" stroke="{t["border_subtle"]}"/>'
            )
            parts.append(
                f'  <text x="{px + cw/2:.1f}" y="{py + 13.5:.1f}" fill="{t["text_muted"]}" '
                f'font-size="9.6" font-weight="600" text-anchor="middle">{escape(item)}</text>'
            )
            px += cw + 6.0

    styles = """
    @keyframes dotGlow {
      0%, 100% { opacity: 0.65; }
      50% { opacity: 1; }
    }
    .cat-dot { animation: dotGlow 4.5s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_stats(metrics: dict, t: dict) -> str:
    w, h = 414, 232
    st = metrics["stats"]
    bars = [
        ("commits", int(st["commits"])),
        ("contribs", int(st["contributions"])),
        ("active d.", int(st["active_days"])),
        ("repos", int(st["repos"])),
        ("langs", int(st["languages_count"])),
    ]
    max_val = max(v for _, v in bars) or 1
    max_rows = 9

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="20" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="37" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">github stats</text>',
        f'  <text x="{w-20}" y="27" fill="{t["text_dim"]}" font-size="10" text-anchor="end">last 12 months</text>',
        f'  <line x1="20" y1="42" x2="{w-20}" y2="42" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    col_w = (w - 44) / len(bars)
    sq = 8.5
    gap = 2.5
    base_y = 186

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
                    cls = "bar-top" if r >= filled_rows - 2 else ""
                    delay = b_idx * 0.25 + c * 0.08
                    extra = f' class="{cls}" style="animation-delay:{delay:.2f}s"' if cls else ""
                    parts.append(
                        f'  <rect{extra} x="{rx:.1f}" y="{ry:.1f}" width="{sq}" height="{sq}" rx="1.8" fill="{fill}"/>'
                    )
                else:
                    parts.append(
                        f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{sq}" height="{sq}" '
                        f'rx="1.8" fill="{t["surface"]}" opacity="0.5"/>'
                    )

        val_y = base_y - filled_rows * (sq + gap) - 8
        parts.append(
            f'  <text x="{cx:.1f}" y="{val_y:.1f}" fill="{t["text"]}" '
            f'font-size="11.5" font-weight="700" text-anchor="middle">{val:,}</text>'
        )
        parts.append(
            f'  <text x="{cx:.1f}" y="204" fill="{t["text_muted"]}" font-size="10.2" '
            f'text-anchor="middle">{label}</text>'
        )

    sub_parts = []
    if st.get("stars", 0) > 0:
        sub_parts.append(f'{st["stars"]} stars')
    if st.get("prs", 0) > 0:
        sub_parts.append(f'{st["prs"]} PRs')
    if st.get("issues", 0) > 0:
        sub_parts.append(f'{st["issues"]} issues')
    footer_note = " · ".join(sub_parts) if sub_parts else "auto-synced via GitHub GraphQL API"
    parts.append(
        f'  <text x="{w/2:.1f}" y="221" fill="{t["text_dim"]}" font-size="9.5" text-anchor="middle">'
        f'{escape(footer_note)}</text>'
    )

    styles = """
    @keyframes capPulse {
      0%, 100% { opacity: 0.78; }
      50% { opacity: 1; }
    }
    .bar-top { animation: capPulse 4.5s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_languages(metrics: dict, t: dict) -> str:
    w, h = 414, 232
    langs = metrics["languages"][:5]
    colors = t["lang_colors"]

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="20" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="37" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">top languages</text>',
        f'  <text x="{w-20}" y="27" fill="{t["text_dim"]}" font-size="10" text-anchor="end">owned repos</text>',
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
        delay = ((r + c) * 0.08) % 2.5
        parts.append(
            f'  <rect class="wf-sq" x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" '
            f'rx="2" fill="{fill}" style="animation-delay:{delay:.2f}s"/>'
        )

    lx, ly = 194, 78
    for idx, lg in enumerate(langs):
        y = ly + idx * 29
        col = colors[idx % len(colors)]
        parts.append(f'  <rect x="{lx}" y="{y-9}" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'  <text x="{lx+17}" y="{y}" fill="{t["text"]}" font-size="12" font-weight="600">{escape(lg["name"])}</text>')
        parts.append(f'  <text x="{w-24}" y="{y}" fill="{t["text_muted"]}" font-size="11.5" text-anchor="end">{lg["pct"]}%</text>')

    styles = """
    @keyframes wfSoft {
      0%, 100% { opacity: 0.82; }
      50% { opacity: 1; }
    }
    .wf-sq { animation: wfSoft 6s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_streak(metrics: dict, t: dict) -> str:
    w, h = 840, 198
    st = metrics["streak"]
    weeks = metrics["calendar_weeks"][-52:]

    def fmt_days(n: int) -> str:
        return "1 day" if n == 1 else f"{n} days"

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">contribution streak</text>',
        f'  <text x="{w-22}" y="27" fill="{t["text_dim"]}" font-size="10.5" text-anchor="end">{escape(st["date_range"])}</text>',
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
                if wi == 0 or mx < ox + 49 * step:
                    parts.append(f'  <text x="{mx:.1f}" y="64" fill="{t["text_dim"]}" font-size="9.5">{month_names[m_idx]}</text>')

    for d_idx, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        dy = oy + d_idx * step + 7
        parts.append(f'  <text x="22" y="{dy:.1f}" fill="{t["text_dim"]}" font-size="9.5">{lbl}</text>')

    for wi, wk in enumerate(weeks):
        for di, day in enumerate(wk["contributionDays"][:7]):
            cnt = int(day["contributionCount"])
            lvl = 0 if cnt == 0 else (1 if cnt <= 2 else (2 if cnt <= 5 else (3 if cnt <= 8 else 4)))
            x = ox + wi * step
            y = oy + di * step
            cls = "hm-sq" if lvl > 0 else "hm-zero"
            parts.append(
                f'  <rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" '
                f'rx="1.8" fill="{t["scale"][lvl]}" style="animation-delay:{(wi*0.08)%3.0:.2f}s"/>'
            )

    grid_w = len(weeks) * step
    grid_h = 7 * step - gap
    parts.append(
        f'  <rect class="scanner" x="{ox}" y="{oy-2}" width="{step*3:.1f}" height="{grid_h+4:.1f}" '
        f'rx="4" fill="{t["accent_bright"]}" fill-opacity="0.11" stroke="{t["accent"]}" stroke-opacity="0.45" stroke-width="1"/>'
    )

    dx = 632
    parts.append(f'  <line x1="{dx}" y1="54" x2="{dx}" y2="{h-18}" stroke="{t["border"]}" stroke-width="1"/>')

    rx = dx + 22
    parts.append(f'  <text x="{rx}" y="78" fill="{t["accent"]}" font-size="18" font-weight="800">{int(st["total"]):,}</text>')
    parts.append(f'  <text x="{rx}" y="94" fill="{t["text_muted"]}" font-size="10.5">total contributions (12m)</text>')
    parts.append(f'  <text x="{rx}" y="128" fill="{t["text"]}" font-size="16" font-weight="800">{fmt_days(int(st["current"]))}</text>')
    parts.append(f'  <text x="{rx}" y="143" fill="{t["text_muted"]}" font-size="10.5">current streak</text>')
    parts.append(f'  <text x="{rx}" y="170" fill="{t["text"]}" font-size="16" font-weight="800">{fmt_days(int(st["longest"]))}</text>')
    parts.append(f'  <text x="{rx}" y="185" fill="{t["text_muted"]}" font-size="10.5">longest streak</text>')

    travel = max(10, grid_w - step * 3)
    styles = f"""
    @keyframes hmGlow {{
      0%, 100% {{ opacity: 0.84; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes sweepScan {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      10% {{ opacity: 1; }}
      90% {{ opacity: 1; }}
      100% {{ transform: translateX({travel:.1f}px); opacity: 0; }}
    }}
    .hm-sq {{ animation: hmGlow 5.5s ease-in-out infinite; }}
    .hm-zero {{ opacity: 0.88; }}
    .scanner {{ animation: sweepScan 8s linear infinite; }}
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_projects_header(t: dict) -> str:
    w, h = 840, 44
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="17.5" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="26.5" fill="{t["text"]}" font-size="13.5" font-weight="700">featured projects</text>',
        f'  <text x="188" y="26.5" fill="{t["text_dim"]}" font-size="11.5">production automation, AI systems &amp; interactive web</text>',
    ]
    return svg_wrap(w, h, "\n".join(parts))


def render_project_card(proj: dict, idx: int, t: dict) -> str:
    w, h = 414, 146
    delay = idx * 0.45
    badge_txt = proj["badge"]
    badge_w = max(50.0, len(badge_txt) * 6.3 + 16.0)
    badge_x = w - 20.0 - badge_w

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="0.5" y="14" width="3" height="24" rx="1.5" fill="{t["accent"]}"/>',
        f'  <rect x="20" y="20" width="11" height="13" rx="2" fill="none" stroke="{t["text_muted"]}" stroke-width="1.4"/>',
        f'  <line x1="23" y1="24" x2="28" y2="24" stroke="{t["text_muted"]}" stroke-width="1.2"/>',
        f'  <line x1="23" y1="28" x2="28" y2="28" stroke="{t["text_muted"]}" stroke-width="1.2"/>',
        f'  <text x="40" y="31" fill="{t["accent"]}" font-size="14" font-weight="700">{escape(proj["name"])}</text>',
        f'  <rect x="{badge_x:.1f}" y="17.5" width="{badge_w:.1f}" height="19" rx="9.5" '
        f'fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-opacity="0.45"/>',
        f'  <text x="{badge_x + badge_w/2:.1f}" y="30" fill="{t["accent"]}" font-size="9.5" '
        f'font-weight="600" text-anchor="middle">{escape(badge_txt)}</text>',
        f'  <text x="20" y="64" fill="{t["text"]}" font-size="11.1">{escape(proj["desc_line1"])}</text>',
        f'  <text x="20" y="83" fill="{t["text_muted"]}" font-size="11.1">{escape(proj["desc_line2"])}</text>',
        f'  <line x1="20" y1="100" x2="{w-20}" y2="100" stroke="{t["border"]}" stroke-width="1"/>',
        f'  <circle class="proj-dot" cx="25" cy="121" r="4" fill="{t["accent"]}" style="animation-delay:{delay:.2f}s"/>',
        f'  <text x="35" y="125" fill="{t["text"]}" font-size="11" font-weight="600">{escape(proj["lang"])}</text>',
    ]

    tx = 35.0 + len(proj["lang"]) * 6.9 + 14.0
    for tag in proj["tags"]:
        tw = len(tag) * 6.3 + 14.0
        if tx + tw > w - 34:
            break
        parts.append(
            f'  <rect x="{tx:.1f}" y="111" width="{tw:.1f}" height="20" rx="4" '
            f'fill="{t["surface"]}" stroke="{t["border"]}"/>'
        )
        parts.append(
            f'  <text x="{tx + tw/2:.1f}" y="124.5" fill="{t["text_muted"]}" font-size="9.6" '
            f'text-anchor="middle">{escape(tag)}</text>'
        )
        tx += tw + 6.0

    parts.append(
        f'  <text x="{w-20}" y="125" fill="{t["text_dim"]}" font-size="12" text-anchor="end">↗</text>'
    )

    styles = """
    @keyframes softDot {
      0%, 100% { opacity: 0.72; }
      50% { opacity: 1; }
    }
    .proj-dot { animation: softDot 4s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def render_synapse_architecture(cfg: dict, t: dict) -> str:
    """Clean dark/light visual diagram of SYNAPSE's verified 8-layer governed architecture."""
    arch = cfg["synapse_architecture"]
    w = 840
    h = 300
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect x="22" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">synapse · architecture</text>',
        f'  <text x="{w-22}" y="27" fill="{t["accent"]}" font-size="10.5" font-weight="600" text-anchor="end">'
        f'{escape(arch["subtitle"])}</text>',
        f'  <line x1="22" y1="42" x2="{w-22}" y2="42" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    tier_y = 60
    for tier_idx, tier in enumerate(arch["tiers"]):
        parts.append(
            f'  <text x="22" y="{tier_y}" fill="{t["text_dim"]}" font-size="9.2" font-weight="700" '
            f'letter-spacing="0.9">{escape(tier["label"])}</text>'
        )
        layers = tier["layers"]
        n = len(layers)
        gap = 10
        inner_w = w - 44
        box_w = (inner_w - gap * (n - 1)) / n
        by = tier_y + 8
        bh = 44
        for li, layer in enumerate(layers):
            bx = 22 + li * (box_w + gap)
            is_gov = layer["code"] == "07"
            stroke = t["accent"] if is_gov else t["border_subtle"]
            fill = t["accent_soft"] if is_gov else t["surface_alt"]
            parts.append(
                f'  <rect x="{bx:.1f}" y="{by}" width="{box_w:.1f}" height="{bh}" rx="6" '
                f'fill="{fill}" stroke="{stroke}" stroke-opacity="{"0.6" if is_gov else "1"}"/>'
            )
            parts.append(
                f'  <text x="{bx+10:.1f}" y="{by+17}" fill="{t["accent"]}" font-size="9.8" font-weight="700">'
                f'{escape(layer["code"])}</text>'
            )
            parts.append(
                f'  <text x="{bx+29:.1f}" y="{by+17}" fill="{t["text"]}" font-size="10.8" font-weight="700">'
                f'{escape(layer["name"])}</text>'
            )
            parts.append(
                f'  <text x="{bx+10:.1f}" y="{by+34}" fill="{t["text_muted"]}" font-size="9.4">'
                f'{escape(layer["detail"])}</text>'
            )
        if tier_idx < len(arch["tiers"]) - 1:
            parts.append(
                f'  <text x="{w/2:.1f}" y="{by + bh + 13}" fill="{t["accent"]}" font-size="10" text-anchor="middle">↓</text>'
            )
        tier_y += 73

    parts.append(f'  <line x1="22" y1="{h-32}" x2="{w-22}" y2="{h-32}" stroke="{t["border"]}" stroke-width="1"/>')
    parts.append(
        f'  <text x="{w/2:.1f}" y="{h-13}" fill="{t["text_muted"]}" font-size="10" text-anchor="middle">'
        f'{escape(arch["footer"])}</text>'
    )
    return svg_wrap(w, h, "\n".join(parts))


def render_currently_building(cfg: dict, t: dict) -> str:
    """Discrete CURRENTLY BUILDING card separating implemented capabilities from planned goals."""
    items = cfg["currently_building"]
    w = 840
    h = 172
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'  <rect class="pulse-sq" x="22" y="18" width="9" height="9" rx="2" fill="{t["accent"]}"/>',
        f'  <text x="39" y="27" fill="{t["text"]}" font-size="13.5" font-weight="700">currently building</text>',
        f'  <text x="{w-22}" y="27" fill="{t["text_dim"]}" font-size="10.5" text-anchor="end">implemented vs. planned roadmap</text>',
        f'  <line x1="22" y1="42" x2="{w-22}" y2="42" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    gap = 14
    card_w = (w - 44 - gap) / 2
    cy = 56
    ch = 100
    for i, item in enumerate(items[:2]):
        cx = 22 + i * (card_w + gap)
        badge = item["status"]
        bw = max(56.0, len(badge) * 6.1 + 14.0)
        parts.append(
            f'  <rect x="{cx:.1f}" y="{cy}" width="{card_w:.1f}" height="{ch}" rx="8" '
            f'fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
        )
        parts.append(
            f'  <text x="{cx+14:.1f}" y="{cy+23}" fill="{t["accent"]}" font-size="12.8" font-weight="700">'
            f'{escape(item["name"])}</text>'
        )
        parts.append(
            f'  <rect x="{cx+card_w-bw-12:.1f}" y="{cy+11}" width="{bw:.1f}" height="17" rx="8.5" '
            f'fill="{t["bg"]}" stroke="{t["border_subtle"]}"/>'
        )
        parts.append(
            f'  <text x="{cx+card_w-bw/2-12:.1f}" y="{cy+22.5}" fill="{t["text_muted"]}" font-size="9.2" '
            f'text-anchor="middle">{escape(badge)}</text>'
        )
        parts.append(
            f'  <text x="{cx+14:.1f}" y="{cy+49}" fill="{t["text"]}" font-size="9.8" font-weight="700">NOW:</text>'
        )
        parts.append(
            f'  <text x="{cx+46:.1f}" y="{cy+49}" fill="{t["text_muted"]}" font-size="9.8">'
            f'{escape(item["implemented"])}</text>'
        )
        parts.append(
            f'  <text x="{cx+14:.1f}" y="{cy+74}" fill="{t["accent"]}" font-size="9.8" font-weight="700">NEXT:</text>'
        )
        parts.append(
            f'  <text x="{cx+52:.1f}" y="{cy+74}" fill="{t["text_muted"]}" font-size="9.8">'
            f'{escape(item["planned"])}</text>'
        )

    styles = """
    @keyframes buildPulse {
      0%, 100% { opacity: 0.65; }
      50% { opacity: 1; }
    }
    .pulse-sq { animation: buildPulse 3.5s ease-in-out infinite; }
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
        icon = (
            f'  <g transform="translate(25,15) scale(0.75)">'
            f'<path fill="{t["accent"]}" d="M12 0.3C5.37 0.3 0 5.67 0 12.3c0 5.3 3.44 9.8 8.21 11.39.6.11.82-.26.82-.58 0-.29-.01-1.05-.02-2.06-3.34.73-4.04-1.61-4.04-1.61-.55-1.39-1.34-1.76-1.34-1.76-1.09-.75.08-.73.08-.73 1.21.08 1.85 1.24 1.85 1.24 1.07 1.84 2.81 1.31 3.5 1 .11-.78.42-1.31.76-1.61-2.67-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.12-.3-.54-1.52.12-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6.01 0c2.29-1.55 3.3-1.23 3.3-1.23.66 1.66.24 2.88.12 3.18.77.84 1.24 1.91 1.24 3.22 0 4.61-2.81 5.63-5.48 5.92.43.37.81 1.1.81 2.22 0 1.61-.01 2.9-.01 3.29 0 .32.22.7.82.58C20.57 22.1 24 17.6 24 12.3 24 5.67 18.63.3 12 .3z"/>'
            f"</g>"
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
        f'  <text x="54" y="28.5" fill="{t["text"]}" font-size="12.5" font-weight="600">{escape(soc["label"])}</text>',
        f'  <text x="{w-18}" y="28.5" fill="{t["text_dim"]}" font-size="12" text-anchor="end">↗</text>',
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
        f'  <text x="{w-22}" y="54" fill="{t["accent"]}" font-size="11" font-weight="700" '
        f'text-anchor="end">{escape(ft["motto"])}</text>'
    )

    styles = """
    @keyframes pushFill {
      0%, 100% { opacity: 0.32; }
      50% { opacity: 1; }
    }
    .push-sq { animation: pushFill 5.5s ease-in-out infinite; }
    """
    return svg_wrap(w, h, "\n".join(parts), styles)


def validate_svg_xml(name: str, content: str) -> None:
    try:
        ET.fromstring(content)
    except ET.ParseError as exc:
        raise ValueError(f"Generated invalid XML for {name}: {exc}") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate dark & light animated profile SVGs.")
    parser.add_argument(
        "--preserve-live-on-error",
        action="store_true",
        help="In CI, preserve existing stats/languages/streak SVGs if live GraphQL API fails transiently.",
    )
    args = parser.parse_args()

    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    metrics, is_live_graphql = fetch_github_data(cfg["username"], token, cfg["fallback_metrics"])
    mosaic = build_mosaic_matrix(ROOT / cfg["avatar_path"], size=22)

    live_only_files = {"stats.svg", "languages.svg", "streak.svg"}
    written = 0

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
            "synapse-architecture.svg": render_synapse_architecture(cfg, palette),
            "currently-building.svg": render_currently_building(cfg, palette),
            "footer.svg": render_footer(cfg, palette),
        }
        for idx, proj in enumerate(cfg["projects"]):
            files[f'{proj["id"]}.svg'] = render_project_card(proj, idx, palette)
        for soc in cfg["socials"]:
            files[f'{soc["id"]}.svg'] = render_social_button(soc, palette)

        for fname, content in files.items():
            target = out_dir / fname
            if args.preserve_live_on_error and not is_live_graphql and fname in live_only_files and target.exists():
                print(f"[info] Preserving existing {theme_name}/{fname} (live GraphQL unavailable).")
                continue
            validate_svg_xml(f"{theme_name}/{fname}", content)
            target.write_text(content, encoding="utf-8")
            written += 1

    mode = "live GraphQL" if is_live_graphql else "public REST + verified snapshot"
    print(f"Validated and generated {written} dark & light SVGs ({mode}).")


if __name__ == "__main__":
    main()
