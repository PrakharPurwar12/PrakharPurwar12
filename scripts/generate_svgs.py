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
import xml.etree.ElementTree as ET

PROFILE_PATH = os.path.join("data", "profile.json")
PROJECTS_PATH = os.path.join("data", "projects.json")
ASSETS_DIR = "assets"
BANNER_TEMPLATE_PATH = os.path.join("assets", "templates", "banner.template.svg")

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', Consolas, monospace"


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def truncate(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def generate_banner(profile: dict) -> str:
    manual = profile["manual"]
    gh = profile["auto"]["github"]
    focus_list = manual.get("banner_focus_areas", ["Data Science", "Machine Learning", "AI"])
    focus_str = " · ".join(focus_list).upper()

    raw_ts = gh.get("last_updated") or ""
    synced_at = raw_ts.replace("T", " ").replace("Z", " UTC") if raw_ts else "Pending sync"
    if gh.get("status") == "stale":
        synced_at += " (cached)"

    with open(BANNER_TEMPLATE_PATH, "r", encoding="utf-8") as f:
        tpl = f.read()

    replacements = {
        "{{ARIA_LABEL}}": esc(f"{manual['name']} — {manual['headline']}"),
        "{{FONT_MONO}}": FONT_MONO,
        "{{FONT_SANS}}": FONT_SANS,
        "{{FOCUS_AREAS}}": esc(focus_str),
        "{{NAME}}": esc(manual["name"].upper()),
        "{{HEADLINE}}": esc(manual["headline"]),
        "{{TAGLINE}}": esc(manual["tagline"]),
        "{{PUBLIC_REPOS}}": esc(int(gh.get("public_repos", 0))),
        "{{TOTAL_STARS}}": esc(int(gh.get("total_stars", 0))),
        "{{FOLLOWERS}}": esc(int(gh.get("followers", 0))),
        "{{USERNAME}}": esc(manual["username"]),
        "{{SYNCED_AT}}": esc(synced_at),
    }
    for token, val in replacements.items():
        tpl = tpl.replace(token, val)
    return tpl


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
    try:
        ET.fromstring(content)
    except ET.ParseError as exc:
        print(f"[generate_svgs] WARN: XML validation failed for {filename} ({exc}); preserving previous file.")
        return

    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as existing:
            if existing.read() == content:
                print(f"[generate_svgs] Unchanged {path}")
                return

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
