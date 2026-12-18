"""Generate cohesive Midnight-Violet telemetry SVGs for the GitHub profile README.

Fetches live public telemetry from GitHub (profile, repositories, language bytes,
and contribution calendar) and Hugging Face Hub (models, spaces, downloads),
rendering three standalone SVG cards into ``assets/`` using only Python's stdlib.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
import html
import json
import os
from pathlib import Path
import re
import urllib.error
import urllib.request

GITHUB_USER = "upendra-sin1100"
HF_USER = "UpendraTomar"
PUBLISHED_PAPERS_COUNT = 2
TIMEOUT_SECONDS = 15

LANGUAGE_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "Jupyter Notebook": "#DA5B0B",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "HTML": "#e34c26",
    "CSS": "#663399",
    "Shell": "#89e051",
    "C": "#555555",
    "C++": "#f34b7d",
    "Dockerfile": "#384d54",
}
FALLBACK_PALETTE = ("#a78bfa", "#38bdf8", "#34d399", "#f472b6", "#fbbf24", "#fb7185")


@dataclass(frozen=True)
class ContributionStats:
    """Aggregated contribution metrics parsed from the 365-day calendar."""

    total: int
    active_days: int
    current_streak: int
    longest_streak: int
    best_day_count: int
    best_day_date: str
    weekly_series: list[tuple[date, int]]


def fetch_text(url: str, headers: dict[str, str] | None = None) -> str:
    """Fetch UTF-8 response body from a URL with a standard User-Agent."""
    req_headers = {"User-Agent": "upendra-sin1100-profile-generator/1.0"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        return resp.read().decode("utf-8")


def fetch_json(url: str, headers: dict[str, str] | None = None) -> object:
    """Fetch and decode JSON from a URL."""
    return json.loads(fetch_text(url, headers=headers))


def github_headers() -> dict[str, str]:
    """Build GitHub REST API headers, including GITHUB_TOKEN when available."""
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_github_summary(username: str) -> tuple[dict, list[dict], dict[str, int]]:
    """Fetch GitHub user profile, public non-fork repos, and aggregate language bytes."""
    headers = github_headers()
    user = fetch_json(f"https://api.github.com/users/{username}", headers=headers)
    repos_raw = fetch_json(
        f"https://api.github.com/users/{username}/repos?per_page=100&type=owner",
        headers=headers,
    )
    repos = [r for r in repos_raw if not r.get("fork")]

    lang_totals: dict[str, int] = defaultdict(int)
    for repo in repos:
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        try:
            langs = fetch_json(lang_url, headers=headers)
            if isinstance(langs, dict):
                for lang, byte_count in langs.items():
                    lang_totals[lang] += int(byte_count)
        except (urllib.error.URLError, json.JSONDecodeError, ValueError):
            continue

    return user, repos, dict(lang_totals)


def fetch_contributions(username: str) -> ContributionStats:
    """Parse daily contributions from GitHub's public contributions calendar HTML."""
    body = fetch_text(f"https://github.com/users/{username}/contributions")

    # Map element id -> YYYY-MM-DD from grid cells
    id_to_date: dict[str, date] = {}
    td_pattern = re.compile(
        r'<td[^>]*data-date="(\d{4}-\d{2}-\d{2})"[^>]*id="([^"]+)"'
        r'|<td[^>]*id="([^"]+)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"'
    )
    for match in td_pattern.finditer(body):
        if match.group(1) and match.group(2):
            day_str, elem_id = match.group(1), match.group(2)
        else:
            elem_id, day_str = match.group(3), match.group(4)
        id_to_date[elem_id] = date.fromisoformat(day_str)

    # Map element id -> exact daily count from tool-tip elements
    daily_counts: dict[date, int] = {}
    tip_pattern = re.compile(
        r'<tool-tip[^>]*for="([^"]+)"[^>]*>(.*?)</tool-tip>', re.DOTALL
    )
    for match in tip_pattern.finditer(body):
        elem_id, text = match.group(1), html.unescape(match.group(2)).strip()
        day = id_to_date.get(elem_id)
        if day is None:
            continue
        if text.startswith("No contributions"):
            count = 0
        else:
            num_match = re.match(r"^([\d,]+)\s+contribution", text)
            count = int(num_match.group(1).replace(",", "")) if num_match else 0
        daily_counts[day] = count

    if not daily_counts:
        raise RuntimeError("No contribution cells parsed from GitHub calendar.")

    sorted_days = sorted(daily_counts)
    total = sum(daily_counts.values())
    active_days = sum(1 for c in daily_counts.values() if c > 0)

    best_day = max(sorted_days, key=lambda d: daily_counts[d])
    best_count = daily_counts[best_day]

    # Longest streak across the window
    longest_streak = 0
    run = 0
    for day in sorted_days:
        if daily_counts[day] > 0:
            run += 1
            longest_streak = max(longest_streak, run)
        else:
            run = 0

    # Current streak ending today (or yesterday if today has 0 commits so far)
    latest_day = sorted_days[-1]
    current_streak = 0
    cursor = latest_day
    if daily_counts.get(cursor, 0) == 0:
        cursor = cursor - timedelta(days=1)
    while cursor in daily_counts and daily_counts[cursor] > 0:
        current_streak += 1
        cursor = cursor - timedelta(days=1)

    # Group into Sunday-anchored weekly buckets (52 most recent full/active weeks)
    weekly_map: dict[date, int] = defaultdict(int)
    for day in sorted_days:
        # Python weekday(): Mon=0 .. Sun=6 -> Sunday offset = (weekday + 1) % 7
        week_start = day - timedelta(days=(day.weekday() + 1) % 7)
        weekly_map[week_start] += daily_counts[day]

    weekly_series = sorted(weekly_map.items())[-52:]

    return ContributionStats(
        total=total,
        active_days=active_days,
        current_streak=current_streak,
        longest_streak=longest_streak,
        best_day_count=best_count,
        best_day_date=best_day.strftime("%b %d"),
        weekly_series=weekly_series,
    )


def fetch_huggingface_summary(username: str) -> tuple[int, int, int]:
    """Fetch published model count, space count, and total model downloads from HF."""
    models = fetch_json(f"https://huggingface.co/api/models?author={username}")
    spaces = fetch_json(f"https://huggingface.co/api/spaces?author={username}")
    model_count = len(models) if isinstance(models, list) else 0
    space_count = len(spaces) if isinstance(spaces, list) else 0
    downloads = sum(int(m.get("downloads", 0)) for m in models) if isinstance(models, list) else 0
    return model_count, space_count, downloads


def format_bytes(num_bytes: int) -> str:
    """Format byte counts cleanly for display."""
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.1f} MB"
    if num_bytes >= 1_000:
        return f"{num_bytes / 1_000:.0f} KB"
    return f"{num_bytes} B"


def svg_defs_card() -> str:
    """Return shared SVG gradient and filter definitions for profile cards."""
    return """  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d1117"/>
      <stop offset="60%" stop-color="#130d24"/>
      <stop offset="100%" stop-color="#0d1117"/>
    </linearGradient>
    <linearGradient id="accentBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c3aed"/>
      <stop offset="50%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <linearGradient id="areaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#8b5cf6" stop-opacity="0.02"/>
    </linearGradient>
  </defs>"""


def render_stats_overview_svg(
    user: dict,
    repos: list[dict],
    contribs: ContributionStats,
    hf_models: int,
    hf_spaces: int,
    hf_downloads: int,
    synced_date: str,
) -> str:
    """Render the 580x230 Engineering & Research Telemetry SVG card."""
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    public_repos = int(user.get("public_repos", len(repos)))
    followers = int(user.get("followers", 0))

    metrics = [
        ("Contributions (12m)", f"{contribs.total:,}", f"{contribs.active_days} active days", "#a78bfa"),
        ("Longest / Current Streak", f"{contribs.longest_streak}d / {contribs.current_streak}d", f"Peak: {contribs.best_day_count} on {contribs.best_day_date}", "#34d399"),
        ("GitHub Repositories", f"{public_repos}", f"{total_stars} stars · {followers} followers", "#38bdf8"),
        ("Hugging Face Hub", f"{hf_models} Models · {hf_spaces} Space", f"{hf_downloads:,}+ model downloads", "#fbbf24"),
        ("Published Research", f"{PUBLISHED_PAPERS_COUNT} Papers", "IIP Vol.6 · IJAMRED", "#f472b6"),
        ("Core Focus", "LLMs + Full-Stack", "From-scratch pretraining & APIs", "#c4b5fd"),
    ]

    tiles_svg = []
    for idx, (label, value, sub, accent) in enumerate(metrics):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 272
        y = 56 + row * 58
        tiles_svg.append(
            f'  <rect x="{x}" y="{y}" width="260" height="50" rx="8" fill="#161229" stroke="#7c3aed" stroke-opacity="0.24"/>\n'
            f'  <rect x="{x}" y="{y + 9}" width="3" height="32" rx="1.5" fill="{accent}"/>\n'
            f'  <text x="{x + 12}" y="{y + 18}" font-family="\'Segoe UI\', system-ui, sans-serif" font-size="10.5" fill="#9ca3af">{html.escape(label)}</text>\n'
            f'  <text x="{x + 250}" y="{y + 18}" text-anchor="end" font-family="\'Segoe UI\', system-ui, sans-serif" font-size="10" fill="{accent}">{html.escape(sub)}</text>\n'
            f'  <text x="{x + 12}" y="{y + 39}" font-family="\'JetBrains Mono\', ui-monospace, monospace" font-size="13.5" font-weight="700" fill="#f3f4f6">{html.escape(value)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="580" height="256" viewBox="0 0 580 256" fill="none">
{svg_defs_card()}
  <rect width="580" height="256" rx="14" fill="url(#cardBg)" stroke="#7c3aed" stroke-opacity="0.35"/>
  <rect x="24" y="18" width="4" height="18" rx="2" fill="url(#accentBar)"/>
  <text x="36" y="32" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5" font-weight="700" fill="#e9d5ff">Engineering &amp; Research Telemetry</text>
  <text x="556" y="32" text-anchor="end" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="10.5" fill="#7c3aed">GitHub + HF Hub</text>
{chr(10).join(tiles_svg)}
  <text x="556" y="242" text-anchor="end" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="9.5" fill="#6b7280">synced {html.escape(synced_date)}</text>
</svg>
"""


def render_languages_svg(lang_totals: dict[str, int], repo_count: int) -> str:
    """Render the 580x256 Codebase Language Telemetry SVG card."""
    total_bytes = sum(lang_totals.values()) or 1
    sorted_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)

    top_langs = sorted_langs[:5]
    other_bytes = sum(b for _, b in sorted_langs[5:])
    if other_bytes > 0:
        top_langs.append(("Other", other_bytes))

    # Build proportional stacked bar (width 532px at x=24, y=62)
    bar_width = 532
    cursor_x = 24.0
    bar_segments = []
    legend_items = []

    for idx, (lang, byte_count) in enumerate(top_langs):
        pct = (byte_count / total_bytes) * 100.0
        color = LANGUAGE_COLORS.get(lang, FALLBACK_PALETTE[idx % len(FALLBACK_PALETTE)])
        seg_w = (byte_count / total_bytes) * bar_width
        if idx == len(top_langs) - 1:
            seg_w = max(0.0, (24 + bar_width) - cursor_x)
        bar_segments.append(
            f'    <rect x="{cursor_x:.2f}" y="62" width="{seg_w:.2f}" height="12" fill="{color}"/>'
        )
        cursor_x += seg_w

        col = idx % 2
        row = idx // 2
        lx = 24 + col * 272
        ly = 100 + row * 44
        legend_items.append(
            f'  <rect x="{lx}" y="{ly}" width="260" height="34" rx="7" fill="#161229" stroke="#7c3aed" stroke-opacity="0.2"/>\n'
            f'  <circle cx="{lx + 14}" cy="{ly + 17}" r="4.5" fill="{color}"/>\n'
            f'  <text x="{lx + 26}" y="{ly + 21}" font-family="\'Segoe UI\', system-ui, sans-serif" font-size="12" font-weight="600" fill="#e5e7eb">{html.escape(lang)}</text>\n'
            f'  <text x="{lx + 248}" y="{ly + 21}" text-anchor="end" font-family="\'JetBrains Mono\', ui-monospace, monospace" font-size="11.5" fill="#c4b5fd">{pct:.1f}%</text>'
        )

    defs_block = svg_defs_card().replace(
        "  </defs>",
        '    <clipPath id="barClip">\n      <rect x="24" y="62" width="532" height="12" rx="6"/>\n    </clipPath>\n  </defs>',
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="580" height="256" viewBox="0 0 580 256" fill="none">
{defs_block}
  <rect width="580" height="256" rx="14" fill="url(#cardBg)" stroke="#7c3aed" stroke-opacity="0.35"/>
  <rect x="24" y="18" width="4" height="18" rx="2" fill="url(#accentBar)"/>
  <text x="36" y="32" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5" font-weight="700" fill="#e9d5ff">Language Footprint</text>
  <text x="556" y="32" text-anchor="end" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="10.5" fill="#a78bfa">{repo_count} source repos · {format_bytes(total_bytes)}</text>
  <g clip-path="url(#barClip)">
{chr(10).join(bar_segments)}
  </g>
{chr(10).join(legend_items)}
  <text x="556" y="242" text-anchor="end" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="9.5" fill="#6b7280">aggregated across owned non-fork repos</text>
</svg>
"""


def smooth_bezier_path(points: list[tuple[float, float]]) -> str:
    """Create a smooth cubic Bezier SVG path through ordered (x, y) points."""
    if not points:
        return ""
    if len(points) == 1:
        return f"M {points[0][0]:.2f} {points[0][1]:.2f}"
    parts = [f"M {points[0][0]:.2f} {points[0][1]:.2f}"]
    for i in range(1, len(points)):
        x0, y0 = points[i - 1]
        x1, y1 = points[i]
        cx = (x0 + x1) / 2.0
        parts.append(f"C {cx:.2f} {y0:.2f}, {cx:.2f} {y1:.2f}, {x1:.2f} {y1:.2f}")
    return " ".join(parts)


def render_activity_pulse_svg(contribs: ContributionStats) -> str:
    """Render the 1180x240 52-Week Contribution Velocity SVG chart."""
    series = contribs.weekly_series
    if not series:
        series = [(date.today(), 0)]

    chart_x, chart_y = 56.0, 56.0
    chart_w, chart_h = 1090.0, 134.0
    max_val = max((v for _, v in series), default=1)
    y_max = max(5, ((max_val + 4) // 5) * 5)

    n = len(series)
    step_x = chart_w / max(1, n - 1)
    points: list[tuple[float, float]] = []
    for idx, (_, val) in enumerate(series):
        px = chart_x + idx * step_x
        py = chart_y + chart_h - (val / y_max) * chart_h
        points.append((px, py))

    line_d = smooth_bezier_path(points)
    area_d = f"{line_d} L {points[-1][0]:.2f} {chart_y + chart_h:.2f} L {points[0][0]:.2f} {chart_y + chart_h:.2f} Z"

    # Horizontal gridlines & Y-axis labels
    grid_svg = []
    for frac in (0.0, 0.5, 1.0):
        gy = chart_y + chart_h * (1.0 - frac)
        label_val = int(round(y_max * frac))
        grid_svg.append(
            f'  <line x1="{chart_x}" y1="{gy:.1f}" x2="{chart_x + chart_w}" y2="{gy:.1f}" stroke="#4c1d95" stroke-opacity="0.28" stroke-dasharray="4 4"/>\n'
            f'  <text x="{chart_x - 10}" y="{gy + 3.5:.1f}" text-anchor="end" font-family="\'JetBrains Mono\', ui-monospace, monospace" font-size="10" fill="#6b7280">{label_val}</text>'
        )

    # Month labels along X-axis
    month_svg = []
    seen_months: set[tuple[int, int]] = set()
    for idx, (wk_date, _) in enumerate(series):
        ym = (wk_date.year, wk_date.month)
        if ym not in seen_months and idx > 0:
            seen_months.add(ym)
            mx = chart_x + idx * step_x
            month_svg.append(
                f'  <text x="{mx:.1f}" y="{chart_y + chart_h + 20:.1f}" text-anchor="middle" font-family="\'JetBrains Mono\', ui-monospace, monospace" font-size="10" fill="#9ca3af">{wk_date.strftime("%b")}</text>'
            )

    # Peak week callout
    peak_idx = max(range(len(series)), key=lambda i: series[i][1])
    peak_date, peak_val = series[peak_idx]
    peak_x, peak_y = points[peak_idx]
    label_anchor = "end" if peak_x > chart_x + chart_w - 130 else "start"
    label_dx = -10 if label_anchor == "end" else 10

    # Subtle dots on active weeks
    dots_svg = []
    for idx, (_, val) in enumerate(series):
        if val > 0:
            px, py = points[idx]
            radius = 3.5 if idx == peak_idx else 2.0
            fill = "#38bdf8" if idx == peak_idx else "#c4b5fd"
            dots_svg.append(f'  <circle cx="{px:.2f}" cy="{py:.2f}" r="{radius}" fill="{fill}" opacity="0.9"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="240" viewBox="0 0 1180 240" fill="none">
{svg_defs_card()}
  <rect width="1180" height="240" rx="14" fill="url(#cardBg)" stroke="#7c3aed" stroke-opacity="0.35"/>
  <rect x="24" y="18" width="4" height="18" rx="2" fill="url(#accentBar)"/>
  <text x="36" y="32" font-family="'Segoe UI', system-ui, sans-serif" font-size="15" font-weight="700" fill="#e9d5ff">52-Week Contribution Velocity</text>
  <text x="1156" y="32" text-anchor="end" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="11" fill="#a78bfa">{contribs.total:,} commits &amp; PRs · {contribs.active_days} active days · peak {peak_val}/wk ({peak_date.strftime("%b %d")})</text>
{chr(10).join(grid_svg)}
  <path d="{area_d}" fill="url(#areaGrad)"/>
  <path d="{line_d}" stroke="url(#accentBar)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
{chr(10).join(dots_svg)}
  <circle cx="{peak_x:.2f}" cy="{peak_y:.2f}" r="6" stroke="#38bdf8" stroke-width="1.5" stroke-opacity="0.65">
    <animate attributeName="r" values="5;8;5" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <text x="{peak_x + label_dx:.1f}" y="{max(chart_y + 12, peak_y - 8):.1f}" text-anchor="{label_anchor}" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="10.5" fill="#38bdf8">peak: {peak_val} ({peak_date.strftime("%b %d")})</text>
{chr(10).join(month_svg)}
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GitHub profile telemetry SVGs.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "assets",
        help="Output directory for generated SVG files.",
    )
    args = parser.parse_args()
    out_dir: Path = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    user, repos, lang_totals = fetch_github_summary(GITHUB_USER)
    contribs = fetch_contributions(GITHUB_USER)

    try:
        hf_models, hf_spaces, hf_downloads = fetch_huggingface_summary(HF_USER)
    except (urllib.error.URLError, json.JSONDecodeError, ValueError) as exc:
        print(f"Warning: Hugging Face fetch failed ({exc}); using fallback counts.")
        hf_models, hf_spaces, hf_downloads = 4, 1, 250

    synced_date = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    outputs = {
        "stats-overview.svg": render_stats_overview_svg(
            user, repos, contribs, hf_models, hf_spaces, hf_downloads, synced_date
        ),
        "languages-card.svg": render_languages_svg(lang_totals, len(repos)),
        "activity-pulse.svg": render_activity_pulse_svg(contribs),
    }

    for filename, svg_content in outputs.items():
        target = out_dir / filename
        target.write_text(svg_content, encoding="utf-8")
        print(f"Wrote {target} ({len(svg_content):,} bytes)")


if __name__ == "__main__":
    main()
