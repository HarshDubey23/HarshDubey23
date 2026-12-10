<!-- Field Notes: each project image links to its own accessible case. Do not remove the two refresh marker pairs. -->
<img src="./assets/gallery-index/masthead.jpg" width="100%" alt="Harsh Dubey · Field Notes project index. Editorial illustration, not a product screenshot.">

# Applied AI, with proof

[Full Stack](#full-stack) · [AI &amp; ML](#ai-and-machine-learning) · [Research](#research) · [Full portfolio](./PORTFOLIO.md) · [LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328/) · [Email](mailto:harshimp123455@gmail.com)

<sub>KIET · B.Tech CSE (AI &amp; ML) · 2028 · AWS Certified Cloud Practitioner</sub>

<a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><img src="./assets/fieldnotes/strataiq-live.gif" width="100%" alt="Screen recording of the live StrataIQ app: typing a US address for a gym, then 75 gyms nearby from Foursquare Places, the 10,000-customer simulation view, and the members needed to break even."></a>

<sub>Recorded 10 Dec 2026 from the <a href="https://strataiq-app.centralindia.cloudapp.azure.com/">live StrataIQ app</a>, not a mock-up. The rival count is live Foursquare data; the day-by-day dots are the page's own illustration of the simulation.</sub>

### What is checked, and what is not yet

<table>
<tr>
<td width="50%" valign="top">

**[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** · Python, MCP<br>
A gateway between an AI agent and a payment tool. The model proposes a basket; code enforces the payment rules.

✅ [0/240](https://github.com/HarshDubey23/SELLABLE/blob/83699ab7a428bc6b082228fbee2d38668934c1bf/eval/llm_injection/RESULTS.md#L13-L17) prompt-injected episodes broke payment policy through the gateway, vs 32/240 with direct access<br>
⏳ Simulated episodes, not real payments; the hosted sandbox is offline
</td>
<td width="50%" valign="top">

**[StrataIQ](https://github.com/HarshDubey23/StrataIQ)** · Next.js, FastAPI, PostGIS<br>
Test a shop location before you sign the lease: real rivals and census data, 10,000 simulated customers.

✅ Live on Azure; the recording above is from it<br>
⏳ The customers are synthetic agents, not observed sales
</td>
</tr>
<tr>
<td width="50%" valign="top">

**[ProctorIQ](https://github.com/HarshDubey23/ProctorIQ)** · TypeScript, ONNX, WebAssembly<br>
Exam-integrity signals computed in the browser; only structured events reach the server, never video.

✅ The quantized attention classifier is about 27 KB<br>
⏳ The live site currently falls back to rule-based scoring; ONNX Runtime fails to load (version mismatch, fix pending)
</td>
<td width="50%" valign="top">

**[ChokeBench](https://huggingface.co/datasets/Harsharhs/ChokeBench)** · Research, PyTorch<br>
Where does an LLM's reasoning actually go wrong? Human-marked first errors and choke points on failed traces.

✅ One verifier found 73% of first errors and 45% of choke points across 230 failed traces; dataset is public<br>
⏳ Exploratory analysis with a single verifier
</td>
</tr>
</table>

<sub>Demo links checked 10 Dec 2026. A claim I can no longer verify is removed, not softened.</sub>

<table width="100%">
<tr>
<td width="50%" valign="top">
<p><strong>What I build</strong></p>
<p>I build full-stack AI you can inspect, with rules for what a model can do.</p>
</td>
<td width="50%" valign="top">
<p><strong>Tech stack</strong></p>
<p><strong>Build:</strong> TypeScript, Next.js, FastAPI, PostGIS<br><strong>Model:</strong> Python, PyTorch, ONNX, RAG<br><strong>Ship:</strong> Docker, CI/CD, Azure</p>
<p><a href="./PORTFOLIO.md#stack-and-subjects">Stack &amp; subjects →</a></p>
</td>
</tr>
</table>

## Full Stack

<p align="center">
<a href="./PORTFOLIO.md#strataiq"><img src="./assets/gallery-index/strataiq.jpg" width="100%" alt="StrataIQ’s actual geospatial simulation interface for Connaught Place. Each scenario uses 10,000 synthetic customers, not observed store sales."></a>
</p>

<sub>Map imagery: <a href="https://openfreemap.org/">OpenFreeMap</a> · © <a href="https://openmaptiles.org/">OpenMapTiles</a> · © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a></sub>

**StrataIQ:** 10,000 synthetic customers per scenario, not observed sales. [Azure demo](https://strataiq-app.centralindia.cloudapp.azure.com/) · [Sample report](https://strataiq-app.centralindia.cloudapp.azure.com/sample-report)

<div align="center">
<a href="./PORTFOLIO.md#repotale"><img src="./assets/gallery-index/repotale.jpg" width="48%" alt="RepoTale’s real static-analysis view shows a pull request’s impact through imports you can trace to source."></a>&nbsp;<a href="./PORTFOLIO.md#abhed"><img src="./assets/gallery-index/abhed.jpg" width="48%" alt="An authentic Abhed demo frame showing a reviewer voiding a simulated refund. No real payment was made."></a>
</div>

<div align="center">
<a href="./PORTFOLIO.md#reporeel"><img src="./assets/gallery-index/reporeel.jpg" width="48%" alt="RepoReel’s own rendered storyboard shows the CLI output: a walkthrough assembled into a video, captions, and a GIF."></a>&nbsp;<a href="./PORTFOLIO.md#abhed-mcp"><img src="./assets/gallery-index/abhed-mcp.jpg" width="48%" alt="Architecture sketch: the Abhed MCP adapter routes a proposed tool call to allow, human review, or block."></a>
</div>

<div align="center">
<a href="./PORTFOLIO.md#chandra-gram-sabha"><img src="./assets/gallery-index/chandra.jpg" width="48%" alt="Chandra Gram Sabha prototype schematic: turn a voice report into a trackable civic ticket, not an official reporting channel."></a>&nbsp;<a href="./PORTFOLIO.md#darshanease"><img src="./assets/gallery-index/darshanease.jpg" width="48%" alt="DarshanEase prototype workflow covers discovery, booking, and organizer updates."></a>
</div>

<div align="center">
<a href="./PORTFOLIO.md#expensetracker"><img src="./assets/gallery-index/expense.jpg" width="48%" alt="ExpenseTracker diagram: an account’s expense records and category summaries stay scoped to that user."></a>&nbsp;<a href="./PORTFOLIO.md#jollyrx-storefront-prototype"><img src="./assets/gallery-index/jollyrx.jpg" width="48%" alt="JollyRx prototype diagram: a masked catalogue and request-for-quote workflow. The public preview is static, not a live pharma service."></a>
</div>

**Case studies:** [StrataIQ](./PORTFOLIO.md#strataiq) · [RepoTale](./PORTFOLIO.md#repotale) · [Abhed](./PORTFOLIO.md#abhed) · [RepoReel](./PORTFOLIO.md#reporeel) · [Abhed MCP](./PORTFOLIO.md#abhed-mcp) · [Chandra Gram Sabha](./PORTFOLIO.md#chandra-gram-sabha) · [DarshanEase](./PORTFOLIO.md#darshanease) · [ExpenseTracker](./PORTFOLIO.md#expensetracker) · [JollyRx storefront prototype](./PORTFOLIO.md#jollyrx-storefront-prototype)

## AI and Machine Learning

On-device inference, private proofs, evaluation, and policy gates for agents.

<p align="center">
<a href="./PORTFOLIO.md#sellable"><img src="./assets/gallery-index/sellable.jpg" width="100%" alt="SELLABLE simulated trials: a money-policy violation occurred in 32/240 direct-pay episodes, 36/240 prompt-filter episodes, and 0/240 gateway episodes. All 48 authorized controls succeeded for each setup."></a>
</p>

**SELLABLE:** 0/240 gateway episodes violated payment policy in the simulation, versus 32/240 with direct access and 36/240 with a prompt filter. [Benchmark](https://github.com/HarshDubey23/SELLABLE/blob/83699ab7a428bc6b082228fbee2d38668934c1bf/eval/llm_injection/RESULTS.md#L13-L17)

<div align="center">
<a href="./PORTFOLIO.md#proctoriq"><img src="./assets/gallery-index/proctoriq.jpg" width="48%" alt="ProctorIQ public landing page. The quantized ONNX model file is approximately 27 KB; this is not the size of the whole pipeline. Self-Test needs camera permission."></a>&nbsp;<a href="./PORTFOLIO.md#saakh"><img src="./assets/gallery-index/saakh.jpg" width="48%" alt="Saakh’s public landing diagram shows the sample credit-tier flow. The sample browser demo makes a 256-byte Groth16 proof, not a lending decision."></a>
</div>

<div align="center">
<a href="./PORTFOLIO.md#creator-outreach-engine"><img src="./assets/gallery-index/outreach.jpg" width="48%" alt="Public Creator Outreach results. The project discovered 2,629 distinct YouTube channels across one real brand brief and seven demo briefs. Contact details are masked."></a>&nbsp;<a href="./PORTFOLIO.md#credit-card-fraud-scoring"><img src="./assets/gallery-index/fraud.jpg" width="48%" alt="Fraud-scoring benchmark: XGBoost achieved 0.793 test PR-AUC, with a 95% interval of 0.702–0.875 on a temporal holdout."></a>
</div>

<div align="center">
<a href="./PORTFOLIO.md#pdf-retrieval-assistant"><img src="./assets/gallery-index/rag.jpg" width="48%" alt="PDF retrieval assistant schematic: retrieve chunks from a technical document and show their source-page references."></a>&nbsp;<a href="./PORTFOLIO.md#decodelabs-ml-projects"><img src="./assets/gallery-index/decode.jpg" width="48%" alt="DecodeLabs ML projects: a schematic of rule-based chat, Iris classification, TF-IDF recommendation, and OCR."></a>
</div>

**Case studies:** [SELLABLE](./PORTFOLIO.md#sellable) · [ProctorIQ](./PORTFOLIO.md#proctoriq) · [Saakh](./PORTFOLIO.md#saakh) · [Creator Outreach Engine](./PORTFOLIO.md#creator-outreach-engine) · [Credit-card fraud scoring](./PORTFOLIO.md#credit-card-fraud-scoring) · [PDF retrieval assistant](./PORTFOLIO.md#pdf-retrieval-assistant) · [DecodeLabs ML projects](./PORTFOLIO.md#decodelabs-ml-projects)

## Research

Three studies with datasets, evaluation scope, and results you can inspect.

<p align="center">
<a href="./PORTFOLIO.md#errors-are-not-choke-points"><img src="./assets/gallery-index/chokebench.jpg" width="100%" alt="ChokeBench exploratory analysis on 230 failed traces: one verifier found 73% of first errors and 45% of estimated choke points."></a>
</p>

**ChokeBench:** one verifier found 73% of human-marked first errors and 45% of choke points in an exploratory analysis of 230 failed traces. [Dataset](https://huggingface.co/datasets/Harsharhs/ChokeBench)

<div align="center">
<a href="./PORTFOLIO.md#calibrate-the-loop-not-the-answer"><img src="./assets/gallery-index/retry.jpg" width="48%" alt="Calibrate the Loop: in a specified MATH-500 run with a 20% risk budget, the fraction of calibration draws exceeding the budget fell from 54% with first-answer calibration to 9% with loop-level calibration. Not error rates."></a>&nbsp;<a href="./PORTFOLIO.md#hybrid-retrieval--llm-as-judge"><img src="./assets/gallery-index/judge.jpg" width="48%" alt="On 23 answerable items, search found evidence in the top five for 15 with dense retrieval and 18 with hybrid retrieval. This is not answer accuracy."></a>
</div>

**Case studies:** [Errors Are Not Choke Points](./PORTFOLIO.md#errors-are-not-choke-points) · [Calibrate the Loop, Not the Answer](./PORTFOLIO.md#calibrate-the-loop-not-the-answer) · [Hybrid retrieval & LLM-as-judge](./PORTFOLIO.md#hybrid-retrieval--llm-as-judge)

## See the work run

<details>
<summary><strong>Watch RepoTale map a codebase (4-second GIF)</strong></summary>

<img src="./assets/fieldnotes/repotale-demo.gif" width="680" alt="Actual RepoTale recording showing the ky import graph and referenced source files.">

</details>

[RepoTale example](https://harshdubey23.github.io/RepoTale/#demo) · [Sample credit proof](https://harshdubey23.github.io/saakh/#demo) · [ProctorIQ Self-Test (camera needed)](https://proctoriq-exam.onrender.com/) · [Abhed recording (simulated refund)](https://github.com/HarshDubey23/abhed/blob/main/docs/video/abhed-demo.mp4)

## Open source

<details>
<summary><strong>Upstream contributions and recent updates</strong></summary>

### Upstream contributions

<!-- oss:start -->
- **[BerriAI/litellm#48368](https://github.com/BerriAI/litellm/pull/48368)** (open): fix(hosted_vllm): forward provider-specific params in Responses API (closes #48362)
- **[ethz-spylab/agentdojo#232](https://github.com/ethz-spylab/agentdojo/pull/232)** (open): Fix --max-workers > 1 passing wrong arguments to benchmark_suite
<!-- oss:end -->

### Recent updates

<!-- recent:start -->
- **[abhed](https://github.com/HarshDubey23/abhed)** · [Align the gateway summary with the measured evaluation](https://github.com/HarshDubey23/abhed/pull/10) · 4 Dec 2026
- **[nlp_labs](https://github.com/HarshDubey23/nlp_labs)** · [Make the first NLP lab runnable with sample reviews](https://github.com/HarshDubey23/nlp_labs/pull/1) · 4 Dec 2026
- **[DecodeLabs_internship](https://github.com/HarshDubey23/DecodeLabs_internship)** · [Make the internship demos runnable from a fresh checkout](https://github.com/HarshDubey23/DecodeLabs_internship/pull/1) · 4 Dec 2026
- **[genai-rag-llm-judge](https://github.com/HarshDubey23/genai-rag-llm-judge)** · [Reproduce the judge evaluation offline](https://github.com/HarshDubey23/genai-rag-llm-judge/pull/1) · 4 Dec 2026
- **[Rag_Pipeline](https://github.com/HarshDubey23/Rag_Pipeline)** · [Fix local Gemini setup and document PDF retrieval](https://github.com/HarshDubey23/Rag_Pipeline/pull/1) · 4 Dec 2026
- **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** · [README: headline result above the fold, real screenshots, install fix, fresh evidence](https://github.com/HarshDubey23/SELLABLE/pull/24) · 2 Dec 2026
<!-- recent:end -->

</details>

[**Browse all 29 public repositories**](./PORTFOLIO.md#repository-index) · [Full portfolio](./PORTFOLIO.md)
