"""Refresh the merged pull request logo grid in README.md. The daily workflow runs this."""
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


# (organisation, name, repository, logo in assets/logos). Counts cover the whole organisation,
# so Mesa includes mesa-examples. Logos come from each project's own repository: Mesa
# docs/images, the Graphistry GitHub avatar, Picard resources/images, the OpenVINO notebooks
# wordmark cut down to its eye, the ArduPilot wiki app icon and CBRAIN custom_logos.
PROJECTS = (
    ("mesa", "Mesa", "mesa/mesa", "mesa.png"),
    ("graphistry", "PyGraphistry", "graphistry/pygraphistry", "graphistry.png"),
    ("metabrainz", "MusicBrainz", "metabrainz/picard", "picard.png"),
    ("openvinotoolkit", "OpenVINO", "openvinotoolkit/openvino_tokenizers", "openvino.svg"),
    ("ArduPilot", "ArduPilot", "ArduPilot/MethodicConfigurator", "ardupilot.png"),
    ("aces", "CBRAIN", "aces/cbrain-cli", "cbrain.png"),
)
COLUMNS = 3
# Leftover badge files still carry a hardcoded count. Keep those numbers aligned
# with the same per-organisation search the daily workflow already uses.
SVG_ORGS = (
    ("merged-mesa.svg", "mesa"),
    ("merged-graphistry.svg", "graphistry"),
    ("merged-metabrainz.svg", "metabrainz"),
    ("merged-openvinotoolkit.svg", "openvinotoolkit"),
    ("merged-up-for-grabs.svg", "up-for-grabs"),
    ("merged-chain-love.svg", "Chain-Love"),
)


def query(org):
    return f"is:public is:pr is:merged author:{USER} org:{org}"


def merge_count(org):
    result = api("/search/issues?per_page=1&q=" + urllib.parse.quote(query(org)))
    if result.get("incomplete_results") or result["total_count"] < 1:
        raise RuntimeError(f"Unexpected search result for {org}. Keeping previous counts.")
    return result["total_count"]


def refresh_svg_counts(assets, counts_by_org):
    for path, org in SVG_ORGS:
        file = assets / path
        if not file.exists():
            continue
        count = counts_by_org[org]
        svg = file.read_text(encoding="utf-8")
        updated, matches = re.subn(r'(<text id="count"[^>]*>)[0-9]+(</text>)',
                                   lambda m: f"{m[1]}{count}{m[2]}", svg)
        if matches != 1:
            raise ValueError(f"Expected one count in {path}")
        if updated != svg:
            file.write_text(updated, encoding="utf-8", newline="\n")


def grid(counts):
    cells = []
    for (org, name, repo, logo), count in zip(PROJECTS, counts, strict=True):
        url = "https://github.com/search?type=pullrequests&amp;q=" + urllib.parse.quote(query(org))
        cells.append(f'<td align="center" width="{100 // COLUMNS}%"><a href="https://github.com/{repo}">'
                     f'<img src="./assets/logos/{logo}" width="56" height="56" alt="{name}"></a><br>'
                     f'<b>{name}</b><br><a href="{url}">{count} merged</a></td>')
    rows = ["<tr>" + "".join(cells[i:i + COLUMNS]) + "</tr>" for i in range(0, len(cells), COLUMNS)]
    return [f"**{sum(counts)} pull requests merged** into projects I don’t own.", "", "<table>", *rows, "</table>"]


def selftest():
    t = "a\n<!-- x:start -->\nold\n<!-- x:end -->\nb"
    assert splice(t, "x", ["new 1", "new 2"]) == "a\n<!-- x:start -->\nnew 1\nnew 2\n<!-- x:end -->\nb"
    assert splice(splice(t, "x", ["n"]), "x", ["n"]) == splice(t, "x", ["n"])  # idempotent
    try:
        splice("no markers", "x", [])
        raise AssertionError("missing marker must fail")
    except SystemExit:
        pass
    rows = grid(range(1, len(PROJECTS) + 1))
    assert rows[0].startswith("**21 pull requests") and rows[-1] == "</table>"
    assert sum(row.count("<td") for row in rows) == len(PROJECTS) and len(rows) == 4 + len(PROJECTS) // COLUMNS
    assert ("merged-mesa.svg", "mesa") in SVG_ORGS
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit()
    text = README.read_text(encoding="utf-8")
    counts = [merge_count(org) for org, *_ in PROJECTS]
    text = splice(text, "merges", grid(counts))
    README.write_text(text, encoding="utf-8", newline="\n")
    counts_by_org = {org: count for (org, *_), count in zip(PROJECTS, counts, strict=True)}
    for _, org in SVG_ORGS:
        counts_by_org.setdefault(org, merge_count(org))
    refresh_svg_counts(README.parent / "assets", counts_by_org)
