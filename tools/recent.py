"""Refresh the merged pull request table in README.md. The daily workflow runs this."""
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


# (organisation, project, repository, pull request, what it fixed). Counts cover the whole
# organisation, so Mesa includes mesa-examples.
PROJECTS = (
    ("mesa", "Mesa", "mesa/mesa", 4771,
     "A value read halfway through a batch could stay wrong once the batch ended."),
    ("graphistry", "PyGraphistry", "graphistry/pygraphistry", 2619,
     "A filter that one edge passed also let its twin between the same two nodes through."),
    ("metabrainz", "MusicBrainz", "metabrainz/picard", 3720,
     "After a failed lookup, an album’s other versions stayed empty and were never requested again."),
    ("openvinotoolkit", "OpenVINO", "openvinotoolkit/openvino_tokenizers", 884,
     "Decoding dropped the space before a backslash, which changed code and LaTeX."),
    ("ArduPilot", "ArduPilot", "ArduPilot/MethodicConfigurator", 2646,
     "Seven parameters were written to a file twice, so it could not be loaded again."),
    ("aces", "CBRAIN", "aces/cbrain-cli", 111,
     "On Windows, a server that was down gave a raw socket error instead of a clear message."),
)


# Each project's own icon, from its repository at a fixed commit so the link cannot break.
RAW = "https://raw.githubusercontent.com/"
ICONS = {
    "mesa": RAW + "mesa/mesa/836047212f9537c87f5f95d0d70e64eaf06559f6/docs/images/mesa_logo.png",
    "graphistry": "https://avatars.githubusercontent.com/u/6157633?s=96",
    "metabrainz": RAW + "metabrainz/picard/61277272438e28b230a73f899e6f3777503e9c81/resources/images/128x128/org.musicbrainz.Picard.png",
    "openvinotoolkit": RAW + "openvinotoolkit/openvino/3dfbf91e308eec0f959a65ecaa3697e2dc8c20e9/docs/sphinx_setup/_static/favicon.ico",
    "ArduPilot": RAW + "ArduPilot/MethodicConfigurator/889b076cc1af6bf554e0a379ea685023c386bcf7/ardupilot_methodic_configurator/images/ArduPilot_icon.png",
    "aces": RAW + "aces/cbrain/a18f2f46f7d46095a1de049810cf07f7130136da/BrainPortal/public/images/custom_logos/cb-small_white_blue.png",
}


def query(org):
    return f"is:public is:pr is:merged author:{USER} org:{org}"


def merge_count(org):
    result = api("/search/issues?per_page=1&q=" + urllib.parse.quote(query(org)))
    if result.get("incomplete_results") or result["total_count"] < 1:
        raise RuntimeError(f"Unexpected search result for {org}. Keeping previous counts.")
    return result["total_count"]


def table(counts):
    # GitHub gives images no width of their own in a table, so the heading keeps room for the icons
    room = "&nbsp;" * 16
    lines = [f"{sum(counts)} pull requests merged into these projects.", "",
             f"| Project{room} | Merged | One of the fixes |", "| :-- | --: | :-- |"]
    for (org, name, repo, number, fix), count in zip(PROJECTS, counts, strict=True):
        url = "https://github.com/search?type=pullrequests&q=" + urllib.parse.quote(query(org))
        # beside the name: in a column of its own GitHub shrinks it to nothing on phones
        icon = f'<img src="{ICONS[org]}" width="20" height="20" valign="middle" alt="">'
        lines.append(f"| {icon}&nbsp; [{name}](https://github.com/{repo}) | [{count}]({url}) | {fix} "
                     f"[#{number}](https://github.com/{repo}/pull/{number}) |")
    return lines


def selftest():
    t = "a\n<!-- x:start -->\nold\n<!-- x:end -->\nb"
    assert splice(t, "x", ["new 1", "new 2"]) == "a\n<!-- x:start -->\nnew 1\nnew 2\n<!-- x:end -->\nb"
    assert splice(splice(t, "x", ["n"]), "x", ["n"]) == splice(t, "x", ["n"])  # idempotent
    try:
        splice("no markers", "x", [])
        raise AssertionError("missing marker must fail")
    except SystemExit:
        pass
    rows = table(range(1, len(PROJECTS) + 1))
    assert rows[0].startswith("21 pull requests") and len(rows) == 4 + len(PROJECTS)
    assert all(row.count("|") == 4 for row in rows[2:])
    assert query("mesa").endswith(" org:mesa")
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit()
    text = README.read_text(encoding="utf-8")
    text = splice(text, "merges", table([merge_count(org) for org, *_ in PROJECTS]))
    README.write_text(text, encoding="utf-8", newline="\n")
