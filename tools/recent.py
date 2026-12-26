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


# Logos stay on the featured organizations. Search the entire org so
# contributions to both mesa and mesa-examples are included.
ORGS = (
    ("mesa", "Mesa"),
    ("graphistry", "Graphistry"),
    ("openvinotoolkit", "OpenVINO"),
    ("metabrainz", "MetaBrainz"),
    ("up-for-grabs", "Up For Grabs"),
    ("Chain-Love", "Chain Love"),
)


def query(org):
    return f"is:public is:pr is:merged author:{USER} org:{org}"


def external_query():
    return f"is:public is:pr is:merged author:{USER} -user:{USER}"


def search_issues(q, per_page=100):
    items = []
    page = 1
    total = None
    while True:
        result = api(
            "/search/issues?per_page="
            + str(per_page)
            + "&page="
            + str(page)
            + "&q="
            + urllib.parse.quote(q)
        )
        if result.get("incomplete_results"):
            raise RuntimeError(f"Incomplete search result for {q}. Keeping previous counts.")
        total = result["total_count"]
        batch = result.get("items") or []
        items.extend(batch)
        if not batch or len(items) >= total or page >= 10:
            break
        page += 1
    if total is None or total < 1 or len(items) != total:
        raise RuntimeError(f"Unexpected search result for {q}. Keeping previous counts.")
    return total, items


def merge_count(org):
    result = api("/search/issues?per_page=1&q=" + urllib.parse.quote(query(org)))
    if result.get("incomplete_results") or result["total_count"] < 1:
        raise RuntimeError(f"Unexpected search result for {org}. Keeping previous counts.")
    return result["total_count"]


def owner_of(item):
    return item["repository_url"].rstrip("/").split("/")[-2]


def external_totals():
    total, items = search_issues(external_query())
    owners = {owner_of(item) for item in items}
    if USER in owners:
        raise RuntimeError("External search included the profile owner's repositories.")
    return total, len(owners)


def summary(total, projects):
    return [
        f"**{total} pull requests merged** into {projects} projects I don’t own. "
        "Most are in [Mesa](https://github.com/mesa/mesa) and "
        "[PyGraphistry](https://github.com/graphistry/pygraphistry)."
    ]


def logo_rows(counts, assets):
    links = []
    for (org, name), count in zip(ORGS, counts, strict=True):
        url = "https://github.com/search?type=pullrequests&amp;q=" + urllib.parse.quote(query(org))
        title = f"{name} · {count} merged PR" + ("s" if count != 1 else "")
        path = f"merged-{org.lower()}.svg"
        links.append(f'<a href="{url}" title="{title}"><img src="./assets/{path}" width="84" alt="{title}"></a>')
        file = assets / path
        svg = file.read_text(encoding="utf-8")
        updated, matches = re.subn(r'(<text id="count"[^>]*>)[0-9]+(</text>)',
                                   lambda m: f"{m[1]}{count}{m[2]}", svg)
        if matches != 1:
            raise ValueError(f"Expected one count in {path}")
        if updated != svg:
            file.write_text(updated, encoding="utf-8", newline="\n")
    return ['<p>', "".join(links), '</p>']


def refresh_counts(text, total, projects, counts, assets):
    text = splice(text, "merges", summary(total, projects))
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
    assert "12 pull requests merged** into 3 projects" in summary(12, 3)[0]
    assert query("mesa").endswith(" org:mesa")
    assert external_query().endswith(f" -user:{USER}")
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit()
    text = README.read_text(encoding="utf-8")
    total, projects = external_totals()
    counts = [merge_count(org) for org, _ in ORGS]
    text = refresh_counts(text, total, projects, counts, README.parent / "assets")
    README.write_text(text, encoding="utf-8", newline="\n")
