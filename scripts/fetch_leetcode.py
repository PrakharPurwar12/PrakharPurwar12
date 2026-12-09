"""
Fetches live LeetCode problem-solving and contest statistics via LeetCode's public GraphQL API.
Limitation: LeetCode GraphQL is an unofficial public endpoint and may rate-limit or block CI IPs.
On failure, previously validated metrics in data/profile.json are preserved with status='stale'.
"""

import json
import os
import time
import urllib.request
from datetime import datetime, timezone

PROFILE_PATH = os.path.join("data", "profile.json")
MAX_RETRIES = 3

GRAPHQL_QUERY = """
query getUserProfile($username: String!) {
  matchedUser(username: $username) {
    username
    submitStats {
      acSubmissionNum {
        difficulty
        count
      }
    }
  }
  userContestRanking(username: $username) {
    rating
    globalRanking
    topPercentage
  }
}
"""


def fetch_leetcode(username: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"username": username}}).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://leetcode.com",
    }

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            req = urllib.request.Request("https://leetcode.com/graphql", data=payload, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                if "data" in body and body["data"].get("matchedUser"):
                    return body["data"]
                raise ValueError("Missing matchedUser in GraphQL response")
        except Exception:
            if attempt < MAX_RETRIES:
                time.sleep(2 * attempt)
                continue
            raise


def main() -> None:
    with open(PROFILE_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    prev_lc = data.get("auto", {}).get("leetcode", {})
    username = prev_lc.get("username", "eZci8M0apV")

    try:
        lc_data = fetch_leetcode(username)
        counts = {
            item["difficulty"]: int(item["count"])
            for item in lc_data["matchedUser"]["submitStats"]["acSubmissionNum"]
        }
        total_solved = counts.get("All", 0)
        if total_solved <= 0:
            raise ValueError("Invalid total_solved count <= 0")

        contest = lc_data.get("userContestRanking") or {}
        rating = round(float(contest.get("rating", prev_lc.get("contest_rating", 0))))
        global_ranking = int(contest.get("globalRanking", prev_lc.get("global_ranking", 0)))
        top_pct = round(float(contest.get("topPercentage", prev_lc.get("top_percentage", 0))), 2)

        badge = prev_lc.get("badge", "")
        if rating >= 2200:
            badge = "Guardian"
        elif rating >= 1850:
            badge = "Knight"

        data.setdefault("auto", {})["leetcode"] = {
            "username": username,
            "total_solved": total_solved,
            "easy_solved": counts.get("Easy", prev_lc.get("easy_solved", 0)),
            "medium_solved": counts.get("Medium", prev_lc.get("medium_solved", 0)),
            "hard_solved": counts.get("Hard", prev_lc.get("hard_solved", 0)),
            "contest_rating": rating,
            "global_ranking": global_ranking,
            "top_percentage": top_pct,
            "badge": badge,
            "status": "ok",
            "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        print(f"[fetch_leetcode] OK: {total_solved} solved, rating {rating} ({badge}).")
    except Exception as exc:
        print(f"[fetch_leetcode] WARN: LeetCode fetch failed ({exc}); preserving previous valid metrics.")
        if prev_lc:
            prev_lc["status"] = "stale"
            data.setdefault("auto", {})["leetcode"] = prev_lc

    with open(PROFILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
