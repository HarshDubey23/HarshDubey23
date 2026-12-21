<picture>
  <img src="./assets/profile-header.svg" alt="Harsh Dubey — engineering portfolio, applied AI and LLM evaluation" width="100%">
</picture>

# Harsh Dubey

**AI engineering · Agent safety · Open-source software**

I work on the boundary between a model's decision and the action it takes: tool authorization, reliable execution, and evaluations that make failure visible.

B.Tech CSE (AI & ML), KIET · Class of 2028 · AWS Certified Cloud Practitioner

[Portfolio](https://iamharshdubey.onrender.com/) &nbsp;·&nbsp; [Resume](./assets/Harsh_Dubey_Resume.pdf) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328/) &nbsp;·&nbsp; [Email](mailto:harshimp123455@gmail.com)

---

## Open-source engineering

Selected upstream work, with the original pull requests and maintainer discussions. Merged code and issue acknowledgements are listed separately.

| Project | Selected work | Evidence |
| :--- | :--- | :--- |
| **Mesa** | Reactive computed-property invalidation, inherited signal subscriptions, cell-space correctness | [Merged PRs](https://github.com/mesa/mesa/pulls?q=author%3AHarshDubey23+is%3Amerged) · [#4771](https://github.com/mesa/mesa/pull/4771) · [#4770](https://github.com/mesa/mesa/pull/4770) |
| **Graphistry** | GFQL query semantics, relationship bindings and regression tests | [Merged PRs](https://github.com/graphistry/pygraphistry/pulls?q=author%3AHarshDubey23+is%3Amerged) · [#2680](https://github.com/graphistry/pygraphistry/pull/2680) |
| **OpenVINO** | Detokenizer compatibility with Hugging Face text cleanup | [Merged #884](https://github.com/openvinotoolkit/openvino_tokenizers/pull/884) |
| **OpenAI Agents SDK** | Stream-cancellation leak investigation | [Issue #6624 · acknowledgement](https://github.com/openai/openai-agents-python/issues/6624) |
| **Wagtail** | Documentation correction | [#14899 · acknowledgement](https://github.com/wagtail/wagtail/pull/14899) |

[All public merged pull requests](https://github.com/search?q=is%3Apr+is%3Amerged+author%3AHarshDubey23+-user%3AHarshDubey23+is%3Apublic&type=pullrequests)

## Selected projects

### SELLABLE — transaction safety for shopping agents

<a href="https://sellable-mcp.vercel.app/#cart"><img src="./assets/shots/sellable.jpg" width="100%" alt="SELLABLE shopping-agent transaction safety interface"></a>

An open-source MCP server that lets agents propose shopping baskets while a deterministic gateway checks signed budgets, product restrictions and single-use approvals. Checkout is simulated; no real payment is required.

**Recorded evaluation:** 0/240 unauthorized simulated transactions with the gateway versus 32/240 with a direct payment tool. These are results for the tested scenarios, not a production security guarantee.

[Source](https://github.com/HarshDubey23/SELLABLE) · [Live sandbox](https://sellable-mcp.vercel.app/#cart) · [PyPI](https://pypi.org/project/sellable-mcp/) · [Benchmark and limitations](https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md)

```sh
uvx sellable-mcp serve --http --sandbox
```

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/HarshDubey23/abhed"><img src="./assets/cards/abhed.gif" width="100%" alt="Abhed agent governance demonstration"></a>
<h3>Abhed</h3>
<p>Action-level policy checks, human review and a tamper-evident ledger for AI agents.</p>
<p><a href="https://github.com/HarshDubey23/abhed">Source</a> · <a href="https://abhed.onrender.com/">Live demo</a></p>
</td>
<td width="50%" valign="top">
<a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><img src="./assets/shots/strataiq.jpg" width="100%" alt="StrataIQ site-selection and simulation dashboard"></a>
<h3>StrataIQ</h3>
<p>Geospatial site selection using synthetic customer scenarios; estimates, not observed sales.</p>
<p><a href="https://github.com/HarshDubey23/StrataIQ">Source</a> · <a href="https://strataiq-app.centralindia.cloudapp.azure.com/">Azure demo</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/HarshDubey23/ProctorIQ"><img src="./assets/shots/proctoriq.jpg" width="100%" alt="ProctorIQ exam integrity interface"></a>
<h3>ProctorIQ</h3>
<p>Exam integrity with on-device video processing.</p>
<p><a href="https://github.com/HarshDubey23/ProctorIQ">Source</a> · <a href="https://proctoriq-exam.onrender.com/">Live demo</a></p>
</td>
<td width="50%" valign="top">
<a href="https://harshdubey23.github.io/RepoTale/"><img src="./assets/shots/repotale.jpg" width="100%" alt="RepoTale repository architecture and import graph"></a>
<h3>RepoTale</h3>
<p>Explore a codebase through its actual imports and subsystem relationships.</p>
<p><a href="https://github.com/HarshDubey23/RepoTale">Source</a> · <a href="https://harshdubey23.github.io/RepoTale/">Live demo</a></p>
</td>
</tr>
</table>

[Full project portfolio](./PORTFOLIO.md) · [RepoReel](https://github.com/HarshDubey23/reporeel) · [Saakh](https://github.com/HarshDubey23/saakh)

## Research — when reasoning fails

<a href="https://github.com/HarshDubey23/early-failure-detection-cot"><img src="./assets/shots/research.jpg" width="100%" alt="Research on language-model reasoning and retry auditing"></a>

I study where failed reasoning becomes difficult to recover, how a retry policy changes the answers it delivers, and what limited labels can establish about its risk.

| Study | Research question |
| :--- | :--- |
| **Errors Are Not Choke Points** | Where does prefix recoverability collapse, and when is rewinding better than restarting? |
| **Calibrate the Loop, Not the Answer** | How should a retry policy be calibrated against the answers it actually delivers? |
| **Sharp finite-cap auditing** | What can first-attempt labels and coverage establish about delivered risk? |

[Research repository and manuscripts](https://github.com/HarshDubey23/early-failure-detection-cot) · [ChokeBench dataset](https://huggingface.co/datasets/Harsharhs/ChokeBench) · [Live Space](https://huggingface.co/spaces/Harsharhs/choke) · [Corpus Hub](https://hub.xerj.org/corpus/harshdubey23--early-failure-detection-cot)

<sub>Research artifacts and experimental evaluations; independent review is outstanding. See the repository for methodology, errata and reproducibility limits.</sub>

## Published software

| Artifact | Install / inspect |
| :--- | :--- |
| SELLABLE MCP server | [PyPI](https://pypi.org/project/sellable-mcp/) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.HarshDubey23%2Fsellable/versions/latest) |
| RepoReel | [npm](https://www.npmjs.com/package/@theharshdubey/reporeel) · `npx @theharshdubey/reporeel` |
| ChokeBench | [Hugging Face](https://huggingface.co/datasets/Harsharhs/ChokeBench) |

**Tooling:** Python, TypeScript, PyTorch, FastAPI, Next.js, PostgreSQL, Docker, Azure and GitHub Actions.

<details>
<summary><b>Recent open-source activity</b> — automatically refreshed</summary>

#### Upstream pull requests

<!-- oss:start -->
- **[mesa/mesa#4881](https://github.com/mesa/mesa/pull/4881)** (merged): Pass arguments to scheduled events through schedule_event and schedule_recurring
- **[mesa/mesa#4904](https://github.com/mesa/mesa/pull/4904)** (open): Free meta-agent group classes once no model uses them
- **[graphistry/pygraphistry#2767](https://github.com/graphistry/pygraphistry/pull/2767)** (open): fix(networkx): reject missing endpoint IDs before edge write-back scoring (#2694)
- **[graphistry/pygraphistry#2761](https://github.com/graphistry/pygraphistry/pull/2761)** (open): fix(gfql): explicit engine='pandas' accepts Polars input for same-path WHERE (#2758)
- **[metabrainz/picard#3718](https://github.com/metabrainz/picard/pull/3718)** (open): PICARD-2309: Ignore the left-to-right mark when sorting items
- **[mesa/mesa#4907](https://github.com/mesa/mesa/pull/4907)** (open): Let ContinuousStates with a callable rate be pickled
- **[metabrainz/picard#3717](https://github.com/metabrainz/picard/pull/3717)** (open): PICARD-1863: Leave the cluster artist empty if no file has an artist
- **[metabrainz/picard#3720](https://github.com/metabrainz/picard/pull/3720)** (open): PICARD-2810: Retry loading other versions after a failed request
- **[metabrainz/picard#3716](https://github.com/metabrainz/picard/pull/3716)** (open): PICARD-1977: Don't duplicate MP4 tags also set in a freeform atom
- **[graphistry/pygraphistry#2742](https://github.com/graphistry/pygraphistry/pull/2742)** (merged): fix(gfql): edge-property CALL on Polars LazyFrame edges (#2694 item 2)
- **[mesa/mesa#4818](https://github.com/mesa/mesa/pull/4818)** (merged): Dispatch batched signals when the batch body raises
- **[mesa/mesa#4817](https://github.com/mesa/mesa/pull/4817)** (merged): Document that each scenario in run_scenarios needs its own run id
- **[mesa/mesa#4808](https://github.com/mesa/mesa/pull/4808)** (merged): Let copy.copy() of an ObservableList return a plain list
- **[up-for-grabs/up-for-grabs.net#6708](https://github.com/up-for-grabs/up-for-grabs.net/pull/6708)** (open): Add SELLABLE
- **[mesa/mesa#4770](https://github.com/mesa/mesa/pull/4770)** (merged): Let class-level subscriptions reach instances of subclasses
- **[mesa/mesa#4771](https://github.com/mesa/mesa/pull/4771)** (merged): Mark computed properties dirty right away inside batch()
- **[mesa/mesa#4756](https://github.com/mesa/mesa/pull/4756)** (merged): Show an error when Reset can't create the model in SolaraViz
- **[openvinotoolkit/openvino.genai#5257](https://github.com/openvinotoolkit/openvino.genai/pull/5257)** (open): Size the stop string window by bytes, not standalone tokens
- **[openvinotoolkit/openvino.genai#5267](https://github.com/openvinotoolkit/openvino.genai/pull/5267)** (open): Reject an empty stop string in GenerationConfig::validate
- **[graphistry/pygraphistry#2680](https://github.com/graphistry/pygraphistry/pull/2680)** (merged): fix(gfql): keep one binding row per match when an edge plays two roles in relationship WHERE (#2678)
- **[foss42/apidash#2010](https://github.com/foss42/apidash/pull/2010)** (open): Set text/plain content type in Dart (dio) snippets for text bodies
- **[mesa/mesa#4645](https://github.com/mesa/mesa/pull/4645)** (merged): Copy a cell's given position before making it read-only
- **[graphistry/pygraphistry#2652](https://github.com/graphistry/pygraphistry/pull/2652)** (merged): fix(gfql): keep each alias's edges when an edge id is bound in relationship WHERE (#2648)
- **[mesa/mesa#4604](https://github.com/mesa/mesa/pull/4604)** (merged): Make Cell.position read-only on every space
- **[mesa/mesa#4587](https://github.com/mesa/mesa/pull/4587)** (merged): Score the starting moves in the Prisoner's Dilemma example
- **[punkpeye/awesome-mcp-servers#22846](https://github.com/punkpeye/awesome-mcp-servers/pull/22846)** (open): Add SELLABLE to E-Commerce
- **[aboutcode-org/scancode-toolkit#5622](https://github.com/aboutcode-org/scancode-toolkit/pull/5622)** (open): Do not report ==X.* PyPI requirements as pinned #5621
- **[aboutcode-org/scancode-toolkit#5628](https://github.com/aboutcode-org/scancode-toolkit/pull/5628)** (open): Add buildpack_toml to the expected --list-packages output
- **[graphistry/pygraphistry#2635](https://github.com/graphistry/pygraphistry/pull/2635)** (merged): fix(gfql): compare temporal columns with date() literals on Polars (#2631)
- **[graphistry/pygraphistry#2619](https://github.com/graphistry/pygraphistry/pull/2619)** (merged): fix(gfql): keep parallel edges apart in relationship WHERE pruning (#2615)
- **[graphistry/pygraphistry#2634](https://github.com/graphistry/pygraphistry/pull/2634)** (merged): docs(gfql): full-length underline for the Cypher guide heading (#2504)
<!-- oss:end -->

#### Recently shipped

<!-- recent:start -->
- **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** · [Add a roadmap that groups open work by what it does for users](https://github.com/HarshDubey23/SELLABLE/pull/232) · 19 Dec 2026
- **[TripMate-AI](https://github.com/HarshDubey23/TripMate-AI)** · [Redesign TripMate with an illustrated responsive planner and recovera…](https://github.com/HarshDubey23/TripMate-AI/pull/1) · 13 Dec 2026
- **[abhed](https://github.com/HarshDubey23/abhed)** · [Align the gateway summary with the measured evaluation](https://github.com/HarshDubey23/abhed/pull/10) · 4 Dec 2026
- **[nlp_labs](https://github.com/HarshDubey23/nlp_labs)** · [Make the first NLP lab runnable with sample reviews](https://github.com/HarshDubey23/nlp_labs/pull/1) · 4 Dec 2026
- **[DecodeLabs_internship](https://github.com/HarshDubey23/DecodeLabs_internship)** · [Make the internship demos runnable from a fresh checkout](https://github.com/HarshDubey23/DecodeLabs_internship/pull/1) · 4 Dec 2026
- **[genai-rag-llm-judge](https://github.com/HarshDubey23/genai-rag-llm-judge)** · [Reproduce the judge evaluation offline](https://github.com/HarshDubey23/genai-rag-llm-judge/pull/1) · 4 Dec 2026
<!-- recent:end -->

</details>

---

Open to AI/ML research and software engineering internships. [Get in touch](mailto:harshimp123455@gmail.com).
