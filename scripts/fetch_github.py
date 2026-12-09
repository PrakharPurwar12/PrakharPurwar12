"""
Fetches GitHub user profile and repository statistics into data/profile.json.
Preserves previously validated metrics if the GitHub API is unavailable or rate-limited.
"""

import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

PROFILE_PATH = os.path.join("data", "profile.json")
MAX_RETRIES = 3


def request_json(url: str, token: str | None) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "PrakharPurwar12-Portfolio-Automation",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429, 500, 502, 503) and attempt < MAX_RETRIES:
                time.sleep(2 * attempt)
                continue
            raise
        except Exception:
            if attempt < MAX_RETRIES:
                time.sleep(2 * attempt)
                continue
            raise


def fetch_all_repos(username: str, token: str | None) -> list[dict]:
    repos: list[dict] = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{username}/repos?per_page=100&page={page}&sort=pushed"
        batch = request_json(url, token)
        if not isinstance(batch, list) or not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def main() -> None:
    with open(PROFILE_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    username = data["manual"]["username"]
    token = os.environ.get("GITHUB_TOKEN")
    prev_github = data.get("auto", {}).get("github", {})

    try:
        user_info = request_json(f"https://api.github.com/users/{username}", token)
        repos = fetch_all_repos(username, token)

        non_fork = [r for r in repos if not r.get("fork")]
        public_repos = int(user_info.get("public_repos", len(repos)))
        followers = int(user_info.get("followers", prev_github.get("followers", 0)))
        total_stars = sum(int(r.get("stargazers_count", 0)) for r in non_fork)
        total_forks = sum(int(r.get("forks_count", 0)) for r in non_fork)

        non_fork_sorted = sorted(
            [r for r in non_fork if r.get("name", "").lower() != username.lower()],
            key=lambda r: r.get("pushed_at", ""),
            reverse=True,
        )
        recent_repos = [
            {
                "name": r["name"],
                "url": r["html_url"],
                "language": r.get("language") or "—",
                "stars": int(r.get("stargazers_count", 0)),
                "pushed_at": (r.get("pushed_at") or "")[:10],
            }
            for r in non_fork_sorted[:5]
        ]

        data.setdefault("auto", {})["github"] = {
            "public_repos": public_repos,
            "followers": followers,
            "total_stars": total_stars,
            "total_forks": total_forks,
            "recent_repos": recent_repos,
            "status": "ok",
            "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        print(
            f"[fetch_github] OK: {public_repos} repos, {total_stars} stars, "
            f"{total_forks} forks, {followers} followers."
        )
    except Exception as exc:
        print(f"[fetch_github] WARN: API fetch failed ({exc}); preserving previous valid metrics.")
        if prev_github:
            prev_github["status"] = "stale"
            data.setdefault("auto", {})["github"] = prev_github

    with open(PROFILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
