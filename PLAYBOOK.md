# Profile playbook

## Regenerate the banner
Edit `tools/banner.py` and run `PYTHONUTF8=1 python tools/banner.py` (needs `fonttools`; fonts are in `tools/fonts`). Project screenshots in `assets/shots` are taken from the live apps at 1440x900 and saved as 1200x750 JPEGs.
The snake refreshes itself twice a day; run **Contribution snake** once from the Actions tab after a colour change.

## Achievements (7 can still be earned; Arctic Code Vault and Mars 2020 are retired)
| Badge | How | Status |
| --- | --- | --- |
| Pull Shark | Merged PRs: 2, 16, 128, 1024 | Have it. Ship work through PRs, never straight to main, to reach x2 at 16. |
| YOLO | Merge a PR without review | Have it |
| Quickdraw | Close an issue or PR within 5 minutes | Have it |
| Pair Extraordinaire | A merged PR with a commit co-authored by another real person (`Co-authored-by: Name <their GitHub no-reply email>`) | Do one with an Abhed teammate |
| Galaxy Brain | 2 of your answers accepted in GitHub Discussions | Answer questions in libraries you use (FastAPI, MediaPipe, MCP SDKs) |
| Starstruck | 16 stars on one repo | ProctorIQ is closest; post a 30-second demo on LinkedIn |
| Public Sponsor | Sponsor anyone on GitHub Sponsors ($1 works) | One click, your call |

No second accounts or spam PRs: recruiters click through, and fake activity breaks GitHub's terms.

## Housekeeping
- The profile’s activity sections use public pull requests. Run `python tools/recent.py --selftest` to check the markers before refreshing them.
- Turn on Settings, Public profile, "Include private contributions".
