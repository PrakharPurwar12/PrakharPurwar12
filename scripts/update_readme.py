"""
Renders README.md from data/profile.json, data/projects.json, and data/certifications.json
following the 9-section portfolio structure with responsive mobile-friendly layouts.
"""

import json
import os

PROFILE_PATH = os.path.join("data", "profile.json")
PROJECTS_PATH = os.path.join("data", "projects.json")
CERTS_PATH = os.path.join("data", "certifications.json")
README_PATH = "README.md"


def render_projects(projects: list[dict]) -> str:
    blocks = []
    for idx, p in enumerate(projects, start=1):
        auto = p.get("auto", {})
        links = [f'[![Source Code](https://img.shields.io/badge/Source_Code-1F2937?style=flat-square&logo=github&logoColor=white)]({p["repo_url"]})']
        if p.get("demo_url"):
            status_label = "Live_Demo" if auto.get("demo_status") != "unreachable" else "Demo_Check"
            links.insert(0, f'[![Live Demo](https://img.shields.io/badge/{status_label}-4F8CFF?style=flat-square&logo=vercel&logoColor=white)]({p["demo_url"]})')

        lines = [
            f'### {idx}. [{p["title"]}]({p["repo_url"]})',
            "",
            f'<a href="{p["repo_url"]}"><img width="100%" src="./{p["card_svg"]}" alt="{p["title"]}" /></a>',
            "",
            " ".join(links),
            "",
            f'- **Problem:** {p["problem"]}',
            f'- **Solution:** {p["solution"]}',
            f'- **Architecture:** `{p["architecture"]}`',
            f'- **Key Results:** {p["metrics"]}',
        ]

        if p.get("diagram") or p.get("screenshot"):
            lines.append("")
            lines.append("<details>")
            lines.append("  <summary><b>Architecture Diagram &amp; Visual Preview</b></summary>")
            lines.append("  <br />")
            if p.get("diagram"):
                lines.append("")
                lines.append(f'<img width="100%" src="./{p["diagram"]}" alt="{p["title"]} architecture diagram" />')
            if p.get("screenshot"):
                lines.append("")
                lines.append(f'<img width="100%" src="{p["screenshot"]}" alt="{p["title"]} application screenshot" />')
            lines.append("")
            lines.append("</details>")

        blocks.append("\n".join(lines))

    return "\n\n---\n\n".join(blocks)


def render_recent_activity(profile: dict) -> str:
    recent = profile.get("auto", {}).get("github", {}).get("recent_repos", [])
    if not recent:
        return "_Recent repository activity will populate automatically on the next GitHub Actions sync._"
    rows = [
        "| Repository | Primary Language | Stars | Last Pushed |",
        "| :--- | :--- | --: | :--- |",
    ]
    for r in recent:
        rows.append(f'| [{r["name"]}]({r["url"]}) | {r["language"]} | {r["stars"]} | {r["pushed_at"]} |')
    return "\n".join(rows)


def render_certifications(certs: list[dict]) -> str:
    lines = []
    for c in certs:
        lines.append(f'- **{c["title"]}** — *{c["issuer"]}* ({c["date"]})')

    thumbs = [c for c in certs if c.get("thumbnail")]
    if thumbs:
        lines.append("")
        lines.append("<details>")
        lines.append("  <summary><b>View Verified Certificate Thumbnails</b></summary>")
        lines.append("  <br />")
        lines.append("")
        lines.append("| " + " | ".join(c["issuer"] for c in thumbs) + " |")
        lines.append("| " + " | ".join(":---:" for _ in thumbs) + " |")
        lines.append(
            "| "
            + " | ".join(f'<img src="{c["thumbnail"]}" alt="{c["title"]}" width="260" />' for c in thumbs)
            + " |"
        )
        lines.append("")
        lines.append("</details>")
    return "\n".join(lines)


def main() -> None:
    with open(PROFILE_PATH, "r", encoding="utf-8") as f:
        profile = json.load(f)
    with open(PROJECTS_PATH, "r", encoding="utf-8") as f:
        projects = json.load(f)["projects"]
    with open(CERTS_PATH, "r", encoding="utf-8") as f:
        certs = json.load(f)["certifications"]

    m = profile["manual"]
    links = m["links"]
    lc = profile["auto"]["leetcode"]
    cp = m["coding_platforms_manual"]

    content = f"""<div align="center">

<!-- 01 — Premium Hero Banner -->
<img width="100%" src="./assets/banner.svg" alt="{m["name"]} — {m["headline"]}" />

<br />

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=19&duration=3200&pause=900&color=4F8CFF&center=true&vCenter=true&width=760&height=42&lines=Data+Science+%26+Machine+Learning+Engineer+(B.Tech+CSE);Building+Predictive+Models%2C+Multi-Agent+AI+%26+Spark+Pipelines;Turning+Complex+Data+into+Scalable+Engineering+Decisions" alt="Animated role summary" />
</a>

<br />

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)]({links["linkedin"]})
[![Portfolio](https://img.shields.io/badge/Portfolio-4F8CFF?style=for-the-badge&logo=googlechrome&logoColor=white)]({links["portfolio"]})
[![Resume](https://img.shields.io/badge/Resume-7C5CFC?style=for-the-badge&logo=googledrive&logoColor=white)]({links["resume"]})
[![LeetCode](https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=black)]({links["leetcode"]})
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:{m["email"]})

<br />

**[About](#about-me)** · **[Ecosystem](#technology-ecosystem)** · **[Projects](#featured-projects)** · **[Statistics](#github--coding-statistics)** · **[Journey](#learning-journey)** · **[Certifications](#certifications--achievements)** · **[Activity](#contribution-activity)** · **[Connect](#lets-connect)**

</div>

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 02 — About Me -->
<a id="about-me"></a>
## About Me

{m["about"]["summary"]}

- **Core Focus:** {m["about"]["highlights"][0]}
- **Engineering Practice:** {m["about"]["highlights"][1]}
- **Problem Solving:** {lc["total_solved"]} LeetCode solved ({lc["badge"]}, {lc["contest_rating"]} rating), {cp["code360_solved"]} Code360, and {cp["geeksforgeeks_solved"]} GeeksforGeeks
- **Availability:** {m["about"]["highlights"][2]}

```python
class PrakharPurwar:
    education = "{m["education"]}"
    primary_focus = ["Data Science", "Machine Learning", "AI", "Data Analytics"]
    engineering_stack = ["Python", "SQL", "Apache Spark", "Django REST", "Docker", "Power BI"]

    def approach(self) -> str:
        return "Clean data, rigorous evaluation, practical deployment."
```

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 03 — Technology Ecosystem -->
<a id="technology-ecosystem"></a>
## Technology Ecosystem

<div align="center">
  <img src="https://skillicons.dev/icons?i=py,cpp,java,js,sklearn,tensorflow,django,react,tailwind,docker,aws,linux,git,postgres,mysql&theme=dark" alt="Core technology ecosystem icons" />
</div>

<br />

| Category | Technologies |
| :--- | :--- |
| **Programming Languages** | Python, SQL, C++, Java, JavaScript |
| **AI / ML & Data Science** | Pandas, NumPy, Scikit-learn, Random Forest, XGBoost, PySpark, Spark MLlib, Scala GraphX, Semantic Kernel, NLP & Embeddings |
| **Backend & Frontend** | Django, Django REST Framework, REST APIs, React, Tailwind CSS, HTML5, CSS3, Streamlit |
| **Cloud & DevOps** | Docker, Git, GitHub Actions, Linux, Bash, Jenkins, Terraform, Ansible, Puppet, AWS |
| **Databases & BI** | PostgreSQL, MySQL, SQLite, Power BI (Power Query, DAX), Tableau, Microsoft Excel, Matplotlib, Seaborn |

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 04 — Featured Projects -->
<a id="featured-projects"></a>
## Featured Projects

{render_projects(projects)}

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 05 — GitHub & Coding Statistics -->
<a id="github--coding-statistics"></a>
## GitHub & Coding Statistics

<div align="center">

<img width="100%" src="./assets/stats-dashboard.svg" alt="Dynamic GitHub and Coding Statistics Dashboard" />

<br /><br />

<a href="{links["leetcode"]}">
  <img width="540" src="https://leetcard.jacoblin.cool/{lc["username"]}?theme=dark&font=JetBrains%20Mono&ext=heatmap" alt="LeetCode problem solving heatmap and statistics" />
</a>

</div>

- **LeetCode:** {lc["total_solved"]} Solved (`{lc["easy_solved"]}` Easy · `{lc["medium_solved"]}` Medium · `{lc["hard_solved"]}` Hard) · **{lc["badge"]}** (`{lc["contest_rating"]}` Rating, Top `{lc["top_percentage"]}%`) ([Profile]({links["leetcode"]}))
- **Code360:** {cp["code360_solved"]} Problems Solved ([Profile]({links["code360"]}))
- **GeeksforGeeks:** {cp["geeksforgeeks_solved"]} Problems Solved

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 06 — Learning Journey -->
<a id="learning-journey"></a>
## Learning Journey

<div align="center">
  <img width="100%" src="./assets/learning-timeline.svg" alt="Technical learning journey from Python and DSA to Cloud and DevOps" />
</div>

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 07 — Certifications & Achievements -->
<a id="certifications--achievements"></a>
## Certifications & Achievements

{render_certifications(certs)}

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 08 — Contribution Activity -->
<a id="contribution-activity"></a>
## Contribution Activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user={m["username"]}&theme=tokyonight-duo&hide_border=true&background=0B1220&ring=4F8CFF&fire=7C5CFC&currStreakLabel=4F8CFF" />
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com/?user={m["username"]}&theme=default&hide_border=true&background=FFFFFF&ring=4F8CFF&fire=7C5CFC&currStreakLabel=4F8CFF" />
  <img width="72%" alt="GitHub contribution streak" src="https://streak-stats.demolab.com/?user={m["username"]}&theme=tokyonight-duo&hide_border=true&background=0B1220&ring=4F8CFF&fire=7C5CFC" />
</picture>

<br /><br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/{m["username"]}/{m["username"]}/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/{m["username"]}/{m["username"]}/output/github-contribution-grid-snake.svg" />
  <img width="94%" alt="Animated GitHub contribution snake" src="https://raw.githubusercontent.com/{m["username"]}/{m["username"]}/output/github-contribution-grid-snake.svg" />
</picture>

</div>

### Recent Repository Updates

{render_recent_activity(profile)}

<img width="100%" src="./assets/section-divider.svg" alt="" />

<!-- 09 — Let's Connect -->
<a id="lets-connect"></a>
## Let's Connect

<div align="center">

Open to **Data Science, Machine Learning, and Data Analytics** internships, full-time roles, and technical collaborations.

[![GitHub](https://img.shields.io/badge/GitHub-111827?style=for-the-badge&logo=github&logoColor=white)]({links["github"]})
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)]({links["linkedin"]})
[![Portfolio](https://img.shields.io/badge/Portfolio-4F8CFF?style=for-the-badge&logo=googlechrome&logoColor=white)]({links["portfolio"]})
[![Resume](https://img.shields.io/badge/Resume-7C5CFC?style=for-the-badge&logo=googledrive&logoColor=white)]({links["resume"]})
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:{m["email"]})

<br />

<sub><b>"Clean data, rigorous evaluation, and models built to solve real problems."</b></sub>

</div>
"""

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[update_readme] Rendered {README_PATH} ({len(content.splitlines())} lines).")


if __name__ == "__main__":
    main()
