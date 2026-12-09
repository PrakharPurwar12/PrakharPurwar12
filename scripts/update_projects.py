"""
Updates dynamic repository metadata (stars, forks, language, updated_at) and
live deployment health checks in data/projects.json while preserving manual fields.
"""

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone

PROFILE_PATH = os.path.join("data", "profile.json")
PROJECTS_PATH = os.path.join("data", "projects.json")


def fetch_repo_meta(owner: str, repo: str, token: str | None) -> dict:
    url = f"https://api.github.com/repos/{owner}/{repo}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "PrakharPurwar12-Portfolio-Automation",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_deployment(url: str | None) -> str:
    if not url:
        return "n/a"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}, method="GET")
        with urllib.request.urlopen(req, timeout=12) as resp:
            return "online" if 200 <= resp.status < 400 else f"http-{resp.status}"
    except urllib.error.HTTPError as exc:
        return f"http-{exc.code}"
    except Exception:
        return "unreachable"


def main() -> None:
    with open(PROFILE_PATH, "r", encoding="utf-8") as f:
        profile = json.load(f)
    with open(PROJECTS_PATH, "r", encoding="utf-8") as f:
        projects_doc = json.load(f)

    owner = profile["manual"]["username"]
    token = os.environ.get("GITHUB_TOKEN")
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    for proj in projects_doc.get("projects", []):
        repo = proj["repo"]
        auto = proj.setdefault("auto", {})
        try:
            meta = fetch_repo_meta(owner, repo, token)
            auto["stars"] = int(meta.get("stargazers_count", auto.get("stars", 0)))
            auto["forks"] = int(meta.get("forks_count", auto.get("forks", 0)))
            if meta.get("language"):
                auto["language"] = meta["language"]
            if meta.get("pushed_at"):
                auto["updated_at"] = meta["pushed_at"][:10]
            print(f"[update_projects] {repo}: ★{auto['stars']} ⑂{auto['forks']} ({auto['language']})")
        except Exception as exc:
            print(f"[update_projects] WARN {repo}: GitHub API failed ({exc}); keeping previous metrics.")

        if proj.get("demo_url"):
            auto["demo_status"] = check_deployment(proj["demo_url"])
            print(f"[update_projects] {repo} demo: {auto['demo_status']}")
        else:
            auto["demo_status"] = "n/a"
        auto["last_checked"] = now_iso

    with open(PROJECTS_PATH, "w", encoding="utf-8") as f:
        json.dump(projects_doc, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
