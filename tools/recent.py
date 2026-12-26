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
    ("metabrainz", "MusicBrainz Picard", "metabrainz/picard", 3720,
     "After a failed lookup, an album’s other versions stayed empty and were never requested again."),
    ("openvinotoolkit", "OpenVINO Tokenizers", "openvinotoolkit/openvino_tokenizers", 884,
     "Decoding dropped the space before a backslash, which changed code and LaTeX."),
    ("ArduPilot", "ArduPilot Methodic Configurator", "ArduPilot/MethodicConfigurator", 2646,
     "Seven parameters were written to a file twice, so it could not be loaded again."),
    ("aces", "CBRAIN CLI", "aces/cbrain-cli", 111,
     "On Windows, a server that was down gave a raw socket error instead of a clear message."),
)


def query(org):
    return f"is:public is:pr is:merged author:{USER} org:{org}"


def merge_count(org):
    result = api("/search/issues?per_page=1&q=" + urllib.parse.quote(query(org)))
    if result.get("incomplete_results") or result["total_count"] < 1:
        raise RuntimeError(f"Unexpected search result for {org}. Keeping previous counts.")
    return result["total_count"]


def table(counts):
    lines = [f"{sum(counts)} pull requests merged into these projects.", "",
             "| Project | Merged | One of the fixes |", "| :-- | --: | :-- |"]
    for (org, name, repo, number, fix), count in zip(PROJECTS, counts, strict=True):
        url = "https://github.com/search?type=pullrequests&q=" + urllib.parse.quote(query(org))
        lines.append(f"| [{name}](https://github.com/{repo}) | [{count}]({url}) | {fix} "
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
