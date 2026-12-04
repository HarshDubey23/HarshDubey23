"""Refresh the self-updating parts of README.md from the GitHub API (standard library only).

  recent: the latest pull request merged into each of my repositories
  oss:    my pull requests to other people's projects with 500+ stars, with their live status

Run: GITHUB_TOKEN=... python tools/recent.py   (the readme workflow does this daily)
     python tools/recent.py --selftest
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

USER = "HarshDubey23"
README = Path(__file__).resolve().parent.parent / "README.md"
MIN_STARS = 500  # keeps class-assignment and teammate repos out of "open source"
SKIP = {USER, "StratIq"}  # the profile itself, and a superseded copy of StrataIQ


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-readme"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def search(q, n):
    return api("/search/issues?per_page=%d&sort=updated&order=desc&q=%s" % (n, urllib.parse.quote(q)))["items"]


def day(iso):
    return datetime.strptime(iso[:10], "%Y-%m-%d").strftime("%-d %b %Y" if os.name != "nt" else "%#d %b %Y")


def repo_of(item):
    return item["repository_url"].split("/repos/")[1]


def recent_lines():
    out, seen = [], set()
    items = sorted(search(f"is:public is:pr is:merged author:{USER} user:{USER}", 50), key=lambda i: i["closed_at"], reverse=True)
    for it in items:
        repo = repo_of(it).split("/")[1]
        if repo in seen or repo in SKIP or len(out) == 6:
            continue  # one line per repository: what shipped where
        seen.add(repo)
        out.append(f"- **[{repo}](https://github.com/{USER}/{repo})** · [{it['title']}]({it['html_url']}) · {day(it['closed_at'])}")
    return out


def oss_lines():
    out, stars = [], {}
    for it in search(f"is:public is:pr author:{USER} -user:{USER}", 50):
        repo = repo_of(it)
        if repo not in stars:
            stars[repo] = api(f"/repos/{repo}")["stargazers_count"]
        if stars[repo] < MIN_STARS:
            continue
        merged = bool(it.get("pull_request", {}).get("merged_at"))
        if it["state"] == "closed" and not merged:
            continue  # declined or withdrawn: not a contribution
        status = "merged" if merged else "open"
        num = it["html_url"].rsplit("/", 1)[1]
        out.append(f"- **[{repo}#{num}]({it['html_url']})** ({status}): {it['title']}")
    return out or ["- None open right now."]


def splice(text, name, lines):
    pat = re.compile(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"marker {name} missing from README")
    return pat.sub(lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), text)


def selftest():
    t = "a\n<!-- x:start -->\nold\n<!-- x:end -->\nb"
    assert splice(t, "x", ["new 1", "new 2"]) == "a\n<!-- x:start -->\nnew 1\nnew 2\n<!-- x:end -->\nb"
    assert splice(splice(t, "x", ["n"]), "x", ["n"]) == splice(t, "x", ["n"])  # idempotent
    try:
        splice("no markers", "x", [])
        raise AssertionError("missing marker must fail")
    except SystemExit:
        pass
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit()
    text = README.read_text(encoding="utf-8")
    text = splice(text, "recent", recent_lines())
    text = splice(text, "oss", oss_lines())
    README.write_text(text, encoding="utf-8", newline="\n")
