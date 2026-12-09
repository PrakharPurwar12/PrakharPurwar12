"""
Generates all custom dark-theme SVG assets from data/profile.json and data/projects.json:
  - assets/banner.svg
  - assets/stats-dashboard.svg
  - assets/section-divider.svg
  - assets/learning-timeline.svg
  - assets/arch-fairsplit.svg, assets/arch-carintel.svg, assets/arch-loan-agents.svg
  - assets/card-*.svg (project identity cards)
"""

import html
import json
import os

PROFILE_PATH = os.path.join("data", "profile.json")
PROJECTS_PATH = os.path.join("data", "projects.json")
ASSETS_DIR = "assets"

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', Consolas, monospace"


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def truncate(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def generate_banner(profile: dict) -> str:
    manual = profile["manual"]
    gh = profile["auto"]["github"]
    name = esc(manual["name"].upper())
    headline = esc(manual["headline"])
    tagline = esc(manual["tagline"])
    repos = int(gh.get("public_repos", 0))
    stars = int(gh.get("total_stars", 0))
    synced = esc((gh.get("last_updated") or "")[:10])
    status_suffix = " (stale)" if gh.get("status") == "stale" else ""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 400" width="100%" height="100%" role="img" aria-label="{esc(manual['name'])} — {headline}">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0B1220" />
      <stop offset="55%" stop-color="#0F172A" />
      <stop offset="100%" stop-color="#111827" />
    </linearGradient>
    <radialGradient id="glowBlue" cx="74%" cy="46%" r="42%">
      <stop offset="0%" stop-color="#4F8CFF" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#0B1220" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="glowViolet" cx="85%" cy="62%" r="36%">
      <stop offset="0%" stop-color="#7C5CFC" stop-opacity="0.24" />
      <stop offset="100%" stop-color="#111827" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#4F8CFF" />
      <stop offset="55%" stop-color="#7C5CFC" />
      <stop offset="100%" stop-color="#4F8CFF" stop-opacity="0.1" />
    </linearGradient>
    <linearGradient id="curveFill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4F8CFF" stop-opacity="0.3" />
      <stop offset="100%" stop-color="#7C5CFC" stop-opacity="0.0" />
    </linearGradient>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <pattern id="techGrid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#1F2937" stroke-width="0.8" stroke-opacity="0.6" />
    </pattern>
    <path id="e1" d="M 760 130 L 860 96" />
    <path id="e2" d="M 760 205 L 860 168" />
    <path id="e3" d="M 760 280 L 860 242" />
    <path id="e4" d="M 860 96 L 950 170" />
    <path id="e5" d="M 860 168 L 950 240" />
    <path id="e6" d="M 950 170 L 1030 205" />
    <path id="e7" d="M 950 240 L 1030 205" />
  </defs>

  <rect width="1280" height="400" rx="16" fill="url(#bgGrad)" />
  <rect width="1280" height="400" rx="16" fill="url(#techGrid)" />
  <rect width="1280" height="400" rx="16" fill="url(#glowBlue)" />
  <rect width="1280" height="400" rx="16" fill="url(#glowViolet)" />
  <rect x="64" y="42" width="168" height="3" rx="1.5" fill="url(#accentLine)" />
  <rect x="0" y="397" width="1280" height="3" fill="url(#accentLine)" opacity="0.75" />

  <g transform="translate(64, 98)">
    <circle cx="7" cy="-5" r="4.5" fill="#4F8CFF" filter="url(#softGlow)">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite" />
    </circle>
    <text x="22" y="0" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="#4F8CFF" letter-spacing="1.6">AI · ML · DATA SCIENCE PORTFOLIO</text>
    <text x="0" y="68" font-family="{FONT_SANS}" font-size="52" font-weight="800" fill="#F8FAFC" letter-spacing="0.5">{name}</text>
    <text x="2" y="108" font-family="{FONT_SANS}" font-size="21" font-weight="600" fill="#93C5FD">{headline}</text>
    <text x="2" y="142" font-family="{FONT_SANS}" font-size="16" fill="#94A3B8">{tagline}</text>

    <g transform="translate(0, 174)">
      <rect x="0" y="0" width="170" height="32" rx="16" fill="#1F2937" stroke="#4F8CFF" stroke-opacity="0.45" />
      <text x="85" y="20.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" fill="#E2E8F0">B.Tech CSE @ LPU</text>

      <rect x="184" y="0" width="152" height="32" rx="16" fill="#1F2937" stroke="#7C5CFC" stroke-opacity="0.45" />
      <text x="260" y="20.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" fill="#E2E8F0">{repos} Public Repos</text>

      <rect x="350" y="0" width="120" height="32" rx="16" fill="#1F2937" stroke="#4F8CFF" stroke-opacity="0.45" />
      <text x="410" y="20.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" fill="#E2E8F0">{stars} Stars</text>
    </g>

    <text x="2" y="240" font-family="{FONT_MONO}" font-size="12" fill="#64748B">github.com/{esc(manual['username'])}  //  Synced {synced}{esc(status_suffix)}</text>
  </g>

  <g>
    <path d="M 970 308 C 1030 308, 1060 128, 1120 128 C 1180 128, 1210 308, 1264 308 Z" fill="url(#curveFill)" />
    <path d="M 970 308 C 1030 308, 1060 128, 1120 128 C 1180 128, 1210 308, 1264 308" fill="none" stroke="#4F8CFF" stroke-width="2" filter="url(#softGlow)" />
    <path d="M 960 284 Q 1090 250, 1236 120" fill="none" stroke="#7C5CFC" stroke-width="1.8" stroke-dasharray="6 5" opacity="0.8">
      <animate attributeName="stroke-dashoffset" values="0;-22" dur="2.6s" repeatCount="indefinite" />
    </path>
    <g stroke="#4F8CFF" stroke-width="1.2" stroke-opacity="0.28">
      <line x1="760" y1="130" x2="860" y2="96" />
      <line x1="760" y1="130" x2="860" y2="168" />
      <line x1="760" y1="205" x2="860" y2="96" />
      <line x1="760" y1="205" x2="860" y2="168" />
      <line x1="760" y1="205" x2="860" y2="242" />
      <line x1="760" y1="280" x2="860" y2="168" />
      <line x1="760" y1="280" x2="860" y2="242" />
      <line x1="860" y1="96" x2="950" y2="170" stroke="#7C5CFC" />
      <line x1="860" y1="168" x2="950" y2="170" stroke="#7C5CFC" />
      <line x1="860" y1="168" x2="950" y2="240" stroke="#7C5CFC" />
      <line x1="860" y1="242" x2="950" y2="240" stroke="#7C5CFC" />
      <line x1="950" y1="170" x2="1030" y2="205" stroke="#7C5CFC" stroke-width="1.5" />
      <line x1="950" y1="240" x2="1030" y2="205" stroke="#7C5CFC" stroke-width="1.5" />
    </g>
    <g filter="url(#softGlow)">
      <circle r="3" fill="#4F8CFF"><animateMotion dur="2.4s" repeatCount="indefinite"><mpath href="#e1" /></animateMotion></circle>
      <circle r="3" fill="#4F8CFF"><animateMotion dur="2.4s" begin="0.7s" repeatCount="indefinite"><mpath href="#e2" /></animateMotion></circle>
      <circle r="3" fill="#4F8CFF"><animateMotion dur="2.4s" begin="1.3s" repeatCount="indefinite"><mpath href="#e3" /></animateMotion></circle>
      <circle r="3" fill="#7C5CFC"><animateMotion dur="2.2s" begin="0.4s" repeatCount="indefinite"><mpath href="#e4" /></animateMotion></circle>
      <circle r="3" fill="#7C5CFC"><animateMotion dur="2.2s" begin="1.1s" repeatCount="indefinite"><mpath href="#e5" /></animateMotion></circle>
      <circle r="3.2" fill="#93C5FD"><animateMotion dur="1.9s" begin="0.8s" repeatCount="indefinite"><mpath href="#e6" /></animateMotion></circle>
      <circle r="3.2" fill="#93C5FD"><animateMotion dur="1.9s" begin="1.6s" repeatCount="indefinite"><mpath href="#e7" /></animateMotion></circle>
    </g>
    <g filter="url(#softGlow)">
      <circle cx="760" cy="130" r="6.5" fill="#0B1220" stroke="#4F8CFF" stroke-width="2" />
      <circle cx="760" cy="205" r="6.5" fill="#0B1220" stroke="#4F8CFF" stroke-width="2" />
      <circle cx="760" cy="280" r="6.5" fill="#0B1220" stroke="#4F8CFF" stroke-width="2" />
      <circle cx="860" cy="96" r="7" fill="#0B1220" stroke="#4F8CFF" stroke-width="2" />
      <circle cx="860" cy="168" r="7" fill="#0B1220" stroke="#607BFF" stroke-width="2" />
      <circle cx="860" cy="242" r="7" fill="#0B1220" stroke="#7C5CFC" stroke-width="2" />
      <circle cx="950" cy="170" r="7.5" fill="#0B1220" stroke="#7C5CFC" stroke-width="2.2" />
      <circle cx="950" cy="240" r="7.5" fill="#0B1220" stroke="#7C5CFC" stroke-width="2.2" />
      <circle cx="1030" cy="205" r="8.5" fill="#1F2937" stroke="#93C5FD" stroke-width="2.4" />
    </g>
  </g>
</svg>
"""


def generate_stats_dashboard(profile: dict) -> str:
    gh = profile["auto"]["github"]
    lc = profile["auto"]["leetcode"]
    cp = profile["manual"]["coding_platforms_manual"]

    repos = int(gh.get("public_repos", 0))
    stars = int(gh.get("total_stars", 0))
    forks = int(gh.get("total_forks", 0))
    lc_total = int(lc.get("total_solved", 0))
    lc_easy = int(lc.get("easy_solved", 0))
    lc_med = int(lc.get("medium_solved", 0))
    lc_hard = int(lc.get("hard_solved", 0))
    lc_rating = int(lc.get("contest_rating", 0))
    lc_top = lc.get("top_percentage", 0)
    lc_badge = esc(lc.get("badge", ""))
    synced = esc((gh.get("last_updated") or "")[:10])
    gh_status = "STALE" if gh.get("status") == "stale" else "LIVE"
    lc_status = "STALE" if lc.get("status") == "stale" else "LIVE"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 220" width="100%" height="100%" role="img" aria-label="Dynamic GitHub and Coding Statistics Dashboard">
  <defs>
    <linearGradient id="dashBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0B1220" />
      <stop offset="100%" stop-color="#111827" />
    </linearGradient>
    <linearGradient id="topBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#4F8CFF" />
      <stop offset="100%" stop-color="#7C5CFC" />
    </linearGradient>
  </defs>

  <rect width="1000" height="220" rx="14" fill="url(#dashBg)" stroke="#1F2937" stroke-width="1.5" />
  <rect x="0" y="0" width="1000" height="4" rx="2" fill="url(#topBar)" />

  <text x="28" y="34" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="#4F8CFF">DEVELOPER TELEMETRY DASHBOARD</text>
  <text x="972" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="#64748B">GitHub: {gh_status} · LeetCode: {lc_status} · Synced {synced}</text>

  <!-- Card 1: GitHub Overview -->
  <rect x="28" y="54" width="222" height="140" rx="10" fill="#1F2937" fill-opacity="0.72" stroke="#334155" />
  <text x="46" y="80" font-family="{FONT_MONO}" font-size="12" fill="#94A3B8">GITHUB REPOSITORIES</text>
  <text x="46" y="122" font-family="{FONT_SANS}" font-size="36" font-weight="800" fill="#F8FAFC">{repos}</text>
  <text x="46" y="152" font-family="{FONT_MONO}" font-size="12.5" fill="#93C5FD">★ {stars} Stars  ·  ⑂ {forks} Forks</text>
  <text x="46" y="174" font-family="{FONT_SANS}" font-size="11.5" fill="#64748B">Non-fork original projects</text>

  <!-- Card 2: LeetCode Solved -->
  <rect x="268" y="54" width="228" height="140" rx="10" fill="#1F2937" fill-opacity="0.72" stroke="#334155" />
  <text x="286" y="80" font-family="{FONT_MONO}" font-size="12" fill="#94A3B8">LEETCODE SOLVED</text>
  <text x="286" y="122" font-family="{FONT_SANS}" font-size="36" font-weight="800" fill="#4F8CFF">{lc_total}</text>
  <text x="286" y="152" font-family="{FONT_MONO}" font-size="12" fill="#CBD5E1">E:{lc_easy}  ·  M:{lc_med}  ·  H:{lc_hard}</text>
  <text x="286" y="174" font-family="{FONT_SANS}" font-size="11.5" fill="#64748B">Verified via LeetCode GraphQL</text>

  <!-- Card 3: Contest Rating -->
  <rect x="514" y="54" width="222" height="140" rx="10" fill="#1F2937" fill-opacity="0.72" stroke="#334155" />
  <text x="532" y="80" font-family="{FONT_MONO}" font-size="12" fill="#94A3B8">CONTEST RATING</text>
  <text x="532" y="122" font-family="{FONT_SANS}" font-size="36" font-weight="800" fill="#7C5CFC">{lc_rating}</text>
  <text x="532" y="152" font-family="{FONT_MONO}" font-size="12.5" fill="#C4B5FD">{lc_badge} · Top {lc_top}%</text>
  <text x="532" y="174" font-family="{FONT_SANS}" font-size="11.5" fill="#64748B">Competitive problem solving</text>

  <!-- Card 4: Multi-Platform DSA -->
  <rect x="754" y="54" width="218" height="140" rx="10" fill="#1F2937" fill-opacity="0.72" stroke="#334155" />
  <text x="772" y="80" font-family="{FONT_MONO}" font-size="12" fill="#94A3B8">CODING PLATFORMS</text>
  <text x="772" y="114" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="#F8FAFC">Code360: {esc(cp['code360_solved'])}</text>
  <text x="772" y="142" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="#F8FAFC">GFG: {esc(cp['geeksforgeeks_solved'])}</text>
  <text x="772" y="174" font-family="{FONT_SANS}" font-size="11.5" fill="#93C5FD">670+ Total DSA Problems</text>
</svg>
"""


def generate_divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 12" width="100%" height="12" role="presentation">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0B1220" stop-opacity="0" />
      <stop offset="25%" stop-color="#4F8CFF" stop-opacity="0.75" />
      <stop offset="50%" stop-color="#7C5CFC" stop-opacity="0.9" />
      <stop offset="75%" stop-color="#4F8CFF" stop-opacity="0.75" />
      <stop offset="100%" stop-color="#0B1220" stop-opacity="0" />
    </linearGradient>
  </defs>
  <rect x="0" y="5" width="1200" height="2" rx="1" fill="url(#divGrad)" />
</svg>
"""


def generate_learning_timeline(profile: dict) -> str:
    stages = profile["manual"]["learning_journey"]
    nodes_svg = []
    start_x = 95
    step_x = 162
    for idx, item in enumerate(stages):
        cx = start_x + idx * step_x
        color = "#4F8CFF" if idx % 2 == 0 else "#7C5CFC"
        stage = esc(item["stage"])
        detail = esc(truncate(item["detail"], 26))
        if idx < len(stages) - 1:
            nodes_svg.append(
                f'<line x1="{cx + 16}" y1="62" x2="{cx + step_x - 16}" y2="62" stroke="#334155" stroke-width="2" stroke-dasharray="4 3" />'
            )
        nodes_svg.append(f"""
  <circle cx="{cx}" cy="62" r="14" fill="#1F2937" stroke="{color}" stroke-width="2.5" />
  <text x="{cx}" y="66.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="#F8FAFC">0{idx + 1}</text>
  <text x="{cx}" y="102" text-anchor="middle" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="#F8FAFC">{stage}</text>
  <text x="{cx}" y="122" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="#94A3B8">{detail}</text>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 155" width="100%" height="100%" role="img" aria-label="Learning Journey Timeline">
  <rect width="1000" height="155" rx="14" fill="#0B1220" stroke="#1F2937" stroke-width="1.5" />
  <text x="28" y="28" font-family="{FONT_MONO}" font-size="12" font-weight="700" fill="#4F8CFF">TECHNICAL PROGRESSION</text>
  {"".join(nodes_svg)}
</svg>
"""


def generate_arch_svg(title: str, accent: str, nodes: list[tuple[str, str]]) -> str:
    boxes = []
    box_w = 164
    gap = 28
    start_x = 26
    for i, (label, sub) in enumerate(nodes):
        x = start_x + i * (box_w + gap)
        boxes.append(f"""
  <rect x="{x}" y="50" width="{box_w}" height="68" rx="10" fill="#1F2937" stroke="{accent}" stroke-opacity="0.65" stroke-width="1.5" />
  <text x="{x + box_w // 2}" y="79" text-anchor="middle" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="#F8FAFC">{esc(label)}</text>
  <text x="{x + box_w // 2}" y="100" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="#94A3B8">{esc(sub)}</text>""")
        if i < len(nodes) - 1:
            ax1 = x + box_w + 4
            ax2 = x + box_w + gap - 4
            boxes.append(
                f'<line x1="{ax1}" y1="84" x2="{ax2}" y2="84" stroke="{accent}" stroke-width="2" />'
                f'<polygon points="{ax2},84 {ax2-6},79 {ax2-6},89" fill="{accent}" />'
            )

    total_w = start_x * 2 + len(nodes) * box_w + (len(nodes) - 1) * gap
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} 140" width="100%" height="100%" role="img" aria-label="{esc(title)} Architecture">
  <rect width="{total_w}" height="140" rx="12" fill="#0B1220" stroke="#1F2937" stroke-width="1.5" />
  <text x="26" y="30" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{accent}">{esc(title.upper())} — VERIFIED ARCHITECTURE</text>
  {"".join(boxes)}
</svg>
"""


def generate_project_card(proj: dict) -> str:
    p1 = proj["accent_primary"]
    p2 = proj["accent_secondary"]
    title = esc(truncate(proj["title"], 58))
    tagline = esc(truncate(proj["tagline"], 84))
    auto = proj.get("auto", {})
    stars = int(auto.get("stars", 0))
    forks = int(auto.get("forks", 0))
    lang = esc(auto.get("language") or "Python")
    demo_status = auto.get("demo_status", "n/a")
    status_pill = "LIVE DEMO" if demo_status == "online" else f"UPDATED {esc(auto.get('updated_at', ''))}"

    pills = []
    px = 28
    for tech in proj.get("tech", [])[:4]:
        t = esc(tech)
        pw = max(68, len(tech) * 8 + 22)
        pills.append(
            f'<rect x="{px}" y="108" width="{pw}" height="24" rx="12" fill="#1F2937" stroke="{p1}" stroke-opacity="0.45" />'
            f'<text x="{px + pw // 2}" y="124" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="#E2E8F0">{t}</text>'
        )
        px += pw + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 152" width="100%" height="100%" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="cardGrad-{esc(proj['id'])}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p1}" />
      <stop offset="100%" stop-color="{p2}" />
    </linearGradient>
  </defs>
  <rect width="880" height="152" rx="12" fill="#0B1220" stroke="#1F2937" stroke-width="1.5" />
  <rect x="0" y="0" width="6" height="152" rx="3" fill="url(#cardGrad-{esc(proj['id'])})" />

  <text x="28" y="42" font-family="{FONT_SANS}" font-size="20" font-weight="800" fill="#F8FAFC">{title}</text>
  <text x="28" y="72" font-family="{FONT_SANS}" font-size="13.5" fill="#94A3B8">{tagline}</text>

  <text x="852" y="40" text-anchor="end" font-family="{FONT_MONO}" font-size="12" font-weight="700" fill="{p1}">★ {stars} · ⑂ {forks} · {lang}</text>
  <text x="852" y="64" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="#64748B">{status_pill}</text>

  {"".join(pills)}
</svg>
"""


def write_svg(filename: str, content: str) -> None:
    path = os.path.join(ASSETS_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[generate_svgs] Wrote {path}")


def main() -> None:
    os.makedirs(ASSETS_DIR, exist_ok=True)
    with open(PROFILE_PATH, "r", encoding="utf-8") as f:
        profile = json.load(f)
    with open(PROJECTS_PATH, "r", encoding="utf-8") as f:
        projects_doc = json.load(f)

    write_svg("banner.svg", generate_banner(profile))
    write_svg("stats-dashboard.svg", generate_stats_dashboard(profile))
    write_svg("section-divider.svg", generate_divider())
    write_svg("learning-timeline.svg", generate_learning_timeline(profile))

    write_svg(
        "arch-fairsplit.svg",
        generate_arch_svg(
            "FairSplit",
            "#4F8CFF",
            [
                ("React 19 + Vite", "Nginx SPA :80"),
                ("Django 6 / DRF", "JWT + REST API"),
                ("PostgreSQL 16", "Relational Store"),
                ("ML & Heuristic", "RandomForest Risk"),
                ("AWS + Nagios", "Terraform · Ansible"),
            ],
        ),
    )
    write_svg(
        "arch-carintel.svg",
        generate_arch_svg(
            "CarIntel",
            "#06B6D4",
            [
                ("Raw CSV", "8,148 Listings"),
                ("PySpark ETL", "6,946 Parquet"),
                ("Spark MLlib", "RandomForest 0.90 R²"),
                ("Scala GraphX", "6,985V PageRank"),
                ("Streamlit UI", "4-Page Dashboard"),
            ],
        ),
    )
    write_svg(
        "arch-loan-agents.svg",
        generate_arch_svg(
            "Loan Underwriting Agents",
            "#7C5CFC",
            [
                ("Raw Application", "Text Input"),
                ("Manager Agent", "Semantic Kernel"),
                ("5 Specialists", "Doc·EMI·Aff·Cred·CO"),
                ("Pydantic State", "SHA-256 Run Log"),
                ("Policy Verdict", "Sanction / Decline"),
            ],
        ),
    )

    for proj in projects_doc.get("projects", []):
        card_file = os.path.basename(proj["card_svg"])
        write_svg(card_file, generate_project_card(proj))


if __name__ == "__main__":
    main()
