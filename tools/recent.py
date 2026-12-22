"""Refresh public PR counts for the featured projects using the existing daily workflow."""
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

USER = "HarshDubey23"
README = Path(__file__).resolve().parent.parent / "README.md"


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-readme"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def splice(text, name, lines):
    pat = re.compile(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"marker {name} missing from README")
    return pat.sub(lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), text)


# Count only the organizations displayed below. Search the entire org so
# contributions to both mesa and mesa-examples are included.
ORGS = (
    ("mesa", "Mesa", 8754505),
    ("graphistry", "Graphistry", 6157633),
    ("openvinotoolkit", "OpenVINO", 55443902),
    ("metabrainz", "MetaBrainz", 293421),
    ("up-for-grabs", "Up For Grabs", 15620132),
    ("Chain-Love", "Chain Love", 224585032),
)


def query(org):
    return f"is:public is:pr is:merged author:{USER} org:{org}"


def merge_count(org):
    result = api("/search/issues?per_page=1&q=" + urllib.parse.quote(query(org)))
    if result.get("incomplete_results") or result["total_count"] < 1:
        raise RuntimeError(f"Unexpected search result for {org}. Keeping previous counts.")
    return result["total_count"]


def summary(counts):
    return [f"I’ve had **{sum(counts)} PRs merged** across the six projects below, mostly in Mesa and Graphistry."]


def logo_rows(counts, assets):
    icons, numbers = [], []
    for (org, name, avatar), count in zip(ORGS, counts, strict=True):
        url = "https://github.com/search?type=pullrequests&amp;q=" + urllib.parse.quote(query(org))
        title = f"{name} · {count} merged PR" + ("s" if count != 1 else "")
        link = f'<a href="{url}" title="{title}">'
        icons.append(link + f'<img src="https://avatars.githubusercontent.com/u/{avatar}?s=96" width="32" height="32" alt="{name}"></a>')
        path = f"merged-{org.lower()}.svg"
        numbers.append(link + f'<img src="./assets/{path}" width="32" height="20" alt="{count}"></a>')
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="20" viewBox="0 0 32 20">\n'
            '  <style>text{fill:#59636e}@media(prefers-color-scheme:dark){text{fill:#a7b2bf}}</style>\n'
            f'  <text x="16" y="15" text-anchor="middle" font-family="Arial,sans-serif" font-size="14">{count}</text>\n'
            '</svg>\n'
        )
        (assets / path).write_text(svg, encoding="utf-8", newline="\n")
    return ["<p>", "&emsp;".join(icons) + "<br>", "&emsp;".join(numbers), "</p>"]


def refresh_counts(text, counts, assets):
    text = splice(text, "merges", summary(counts))
    return splice(text, "logos", logo_rows(counts, assets))


def selftest():
    t = "a\n<!-- x:start -->\nold\n<!-- x:end -->\nb"
    assert splice(t, "x", ["new 1", "new 2"]) == "a\n<!-- x:start -->\nnew 1\nnew 2\n<!-- x:end -->\nb"
    assert splice(splice(t, "x", ["n"]), "x", ["n"]) == splice(t, "x", ["n"])  # idempotent
    try:
        splice("no markers", "x", [])
        raise AssertionError("missing marker must fail")
    except SystemExit:
        pass
    assert "23 PRs merged" in summary([12, 7, 1, 1, 1, 1])[0]
    assert query("mesa").endswith(" org:mesa")
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit()
    text = README.read_text(encoding="utf-8")
    text = refresh_counts(text, [merge_count(org) for org, _, _ in ORGS], README.parent / "assets")
    README.write_text(text, encoding="utf-8", newline="\n")
