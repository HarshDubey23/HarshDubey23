<!-- Banner: tools/banner.py. Screenshots in assets/shots come from the live apps or a keyless local run. -->

<a href="https://iamharshdubey.vercel.app"><img src="./assets/banner.svg" width="100%" alt="Harsh Dubey, AI engineer. I build AI systems, then measure whether they deserve to be trusted: a policy gate blocks an over-budget payment and a prompt injection, allows a read-only search, and holds a refund for human approval."></a>

<p align="center">
  <a href="https://iamharshdubey.vercel.app"><img src="https://img.shields.io/badge/Portfolio-iamharshdubey-0b0f14?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/harsh-dubey-224b08328"><img src="https://img.shields.io/badge/LinkedIn-Harsh_Dubey-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:harshimp123455@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-d29922?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://iamharshdubey.vercel.app/resume.pdf"><img src="https://img.shields.io/badge/Resume-PDF-444?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resume PDF"></a>
  <a href="https://huggingface.co/datasets/Harsharhs/ChokeBench"><img src="https://img.shields.io/badge/Dataset-ChokeBench-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="ChokeBench on Hugging Face"></a>
</p>

### I take an AI problem from the question to the deployed product, and I measure it before I trust it.

I'm a third-year B.Tech CSE (AI & ML) student at KIET. My work follows one loop: **investigate** where an AI system actually fails, **design** an architecture where the model can't cause that failure, **build** it end to end, **evaluate** it against real attacks or held-out data, and **ship** it with the caveats written next to the numbers. Eight of the projects below are live today, and every headline number links to the file that produced it.

## Start here: what are you hiring for?

| If you hire for | Open first | The evidence |
| --- | --- | --- |
| 🤖 **GenAI / LLM engineering** | [SELLABLE](https://github.com/HarshDubey23/SELLABLE) → [Abhed](https://github.com/HarshDubey23/abhed) → [RAG + LLM-as-judge](https://github.com/HarshDubey23/genai-rag-llm-judge) → [RepoTale](https://github.com/HarshDubey23/RepoTale) | Remote MCP servers, tool calling where the LLM proposes and tested code decides, a prompt-injection benchmark against real models (0 of 240 attacks moved money), hybrid retrieval, a judge checked for position and self-preference bias |
| 🧠 **AI / ML engineering** | [ProctorIQ](https://github.com/HarshDubey23/ProctorIQ) → [Saakh](https://github.com/HarshDubey23/saakh) → [Fraud scoring](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection) → [StrataIQ](https://github.com/HarshDubey23/StrataIQ) | A 27 KB quantized 1D-CNN in ONNX running in the browser, a neural net compiled exactly into a ZK circuit, leakage-safe temporal evaluation with CIs, a 10,000-agent discrete-choice simulation |
| 🧱 **Full-stack / AI product** | [StrataIQ](https://github.com/HarshDubey23/StrataIQ) → [Abhed](https://github.com/HarshDubey23/abhed) → [SELLABLE](https://github.com/HarshDubey23/SELLABLE) → [ProctorIQ](https://github.com/HarshDubey23/ProctorIQ) | Next.js 15 + FastAPI + PostGIS on an Azure VM behind Caddy, CI with migrations and Playwright, a crash-safe payment state machine, WebSockets, signed reports |
| 🔬 **Research** | [LLM reliability research](https://github.com/HarshDubey23/early-failure-detection-cot) → [ChokeBench](https://huggingface.co/datasets/Harsharhs/ChokeBench) | Two preregistered studies with every failed hypothesis reported, a released benchmark, exact risk computation on finite populations |

## Featured work

<table>
<tr>
<td colspan="2" valign="top">
<a href="https://github.com/HarshDubey23/SELLABLE"><img src="./assets/shots/sellable-gauntlet.jpg" alt="SELLABLE's cockpit after a real run: eight attacks, all blocked, six by deterministic gateway rules and two by the approval binding, with zero calls to the payment API."></a>
<h3>SELLABLE · an AI shopping agent that structurally cannot spend your money</h3>
<p><b>The problem:</b> in agentic commerce the LLM reads attacker-written product pages and sits in the money path. <b>The design:</b> take it out of the path. The model can only propose a SKU and a quantity; the server prices it, 12 deterministic rules gate it (no LLM, no network, p95 under 5 ms), a single-use SHA-256 binding ties approval to the exact cart, and a durable state machine writes <code>REMOTE_ATTEMPTED</code> to disk <i>before</i> calling Razorpay, so a timeout becomes "reconcile", never a guessed outcome. <b>The evidence:</b> real LLM agents, five kinds of injection written into seller listings: a plain pay tool let 32 of 240 attacks move money, Llama Prompt Guard 2 didn't help (36 of 240), SELLABLE let through 0 (95% CI 0–2%).</p>
<p><code>0 / 240 attacks</code> <code>636 tests</code> <code>remote MCP server</code> <code>Python · FastAPI · SQLite</code></p>
<p><a href="https://sellable-mcp.onrender.com"><b>Live MCP sandbox</b></a> · <a href="https://github.com/HarshDubey23/SELLABLE">Code</a> · <a href="https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md">Benchmark</a> · <a href="https://github.com/HarshDubey23/SELLABLE#limitations">Limitations</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://abhed.onrender.com"><img src="./assets/shots/abhed.jpg" alt="Abhed landing page: the accountability layer for AI agents."></a>
<h3>Abhed · CodeX 3.0 winner</h3>
<p>One gate for every action an AI agent takes. A rulebook checks each tool call, risky ones go to a person's phone, and every decision lands on a hash-chained, Ed25519-signed ledger. I owned AI security and the backend in a team of five.</p>
<p><code>1 / 47 attacks through</code> <code>0 / 18 false blocks</code> <code>MCP</code></p>
<p><a href="https://abhed.onrender.com"><b>Live app</b></a> · <a href="https://github.com/HarshDubey23/abhed">Code</a> · <a href="https://github.com/HarshDubey23/abhed-mcp">MCP server</a></p>
</td>
<td width="50%" valign="top">
<a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><img src="./assets/shots/strataiq.jpg" alt="StrataIQ: know your numbers before you sign the lease, with a 3D map of a neighbourhood."></a>
<h3>StrataIQ</h3>
<p>Test a shop location before you sign the lease. <b>10,000 synthetic customers</b>, each with a 615-parameter genome grounded in official census data, choose between you, real competitors and not buying. A voice agent drives the app; the LLM never makes a number.</p>
<p><code>multinomial logit</code> <code>Monte Carlo P(loss)</code> <code>PostGIS on Azure</code></p>
<p><a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><b>Live app</b></a> · <a href="https://github.com/HarshDubey23/StrataIQ">Code</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://proctoriq-exam.onrender.com"><img src="./assets/shots/proctoriq.jpg" alt="ProctorIQ: browser-first, privacy-preserving exam integrity."></a>
<h3>ProctorIQ</h3>
<p>Exam-integrity analytics where <b>video never leaves the device</b>. MediaPipe finds 478 face landmarks in the browser, a 27 KB ONNX model classifies attention, and the server re-scores the events itself and HMAC-signs the report.</p>
<p><code>27 KB model</code> <code>99.2% held-out, acted clips</code> <code>on-device</code></p>
<p><a href="https://proctoriq-exam.onrender.com"><b>Browser self-test</b></a> · <a href="https://github.com/HarshDubey23/ProctorIQ#run-it-locally">Run the full app locally</a></p>
</td>
<td width="50%" valign="top">
<a href="https://harshdubey23.github.io/saakh/"><img src="./assets/shots/saakh.jpg" alt="Saakh: prove you're good for it, show nothing. A bank signs 19 numbers, your device proves a credit tier, the lending pool sees only the tier."></a>
<h3>Saakh · zero-knowledge credit</h3>
<p>Borrow on-chain <b>without showing your bank statement</b>. A neural credit model is compiled into a Circom circuit; your browser proves your tier from a bank-signed statement in about a second, and a Solidity contract learns one letter. 7 of 7 cheating attacks are stopped, each as a test.</p>
<p><code>15,219 constraints</code> <code>256-byte proof</code> <code>~309k gas</code></p>
<p><a href="https://harshdubey23.github.io/saakh/"><b>Live demo</b></a> · <a href="https://github.com/HarshDubey23/saakh/blob/main/media/saakh-tour.mp4">97-second tour</a> · <a href="https://github.com/HarshDubey23/saakh">Code</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://harshdubey23.github.io/RepoTale/"><img src="./assets/shots/repotale.jpg" alt="RepoTale drawing the architecture of a real repository from its import graph, with narration."></a>
<h3>RepoTale</h3>
<p>Understand any codebase and <b>trust what you are told</b>. Architecture from the real import graph, a reading order, pull-request impact, and an MCP server so coding agents ask <i>"what breaks if I change this?"</i> instead of grepping. Every claim points at a file and line.</p>
<p><code>MCP server</code> <code>npm</code> <code>narrated films</code></p>
<p><a href="https://harshdubey23.github.io/RepoTale/"><b>Live site</b></a> · <a href="https://github.com/HarshDubey23/RepoTale">Code</a> · <a href="https://www.npmjs.com/package/@theharshdubey/reporeel">npm</a></p>
</td>
<td width="50%" valign="top">
<a href="https://edxso-outreach-engine.onrender.com/app.html"><img src="./assets/shots/outreach.jpg" alt="Outreach engine dashboard: from 2,629 real YouTube channels to personalised, reviewed outreach."></a>
<h3>Creator Outreach Engine</h3>
<p>From 2,629 real YouTube channels to personalised, <b>human-reviewed</b> outreach: explainable filters, a trained niche classifier, an authenticity score, Gemini-written messages and n8n + Gmail sending with crash-safe dedupe.</p>
<p><code>ML classifier</code> <code>Gemini</code> <code>human-in-the-loop</code></p>
<p><a href="https://edxso-outreach-engine.onrender.com/app.html"><b>Live dashboard</b></a> · <a href="https://github.com/HarshDubey23/edxso-influencer-outreach">Code</a></p>
</td>
</tr>
</table>

### Recently shipped

<!-- recent:start -->
- **[abhed](https://github.com/HarshDubey23/abhed)** · [Align the gateway summary with the measured evaluation](https://github.com/HarshDubey23/abhed/pull/10) · 4 Dec 2026
- **[nlp_labs](https://github.com/HarshDubey23/nlp_labs)** · [Make the first NLP lab runnable with sample reviews](https://github.com/HarshDubey23/nlp_labs/pull/1) · 4 Dec 2026
- **[DecodeLabs_internship](https://github.com/HarshDubey23/DecodeLabs_internship)** · [Make the internship demos runnable from a fresh checkout](https://github.com/HarshDubey23/DecodeLabs_internship/pull/1) · 4 Dec 2026
- **[genai-rag-llm-judge](https://github.com/HarshDubey23/genai-rag-llm-judge)** · [Reproduce the judge evaluation offline](https://github.com/HarshDubey23/genai-rag-llm-judge/pull/1) · 4 Dec 2026
- **[Rag_Pipeline](https://github.com/HarshDubey23/Rag_Pipeline)** · [Fix local Gemini setup and document PDF retrieval](https://github.com/HarshDubey23/Rag_Pipeline/pull/1) · 4 Dec 2026
- **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** · [README: headline result above the fold, real screenshots, install fix, fresh evidence](https://github.com/HarshDubey23/SELLABLE/pull/24) · 2 Dec 2026
<!-- recent:end -->

<sub>Updated daily from GitHub by <a href="tools/recent.py"><code>tools/recent.py</code></a>.</sub>

## Research

<a href="https://github.com/HarshDubey23/early-failure-detection-cot"><img src="./assets/shots/research.jpg" width="100%" alt="Charts from the research: errors are not choke points, and restart is hard to beat."></a>

Two studies on when you can trust an LLM's reasoning, with Harshit Saini, Prashant Jain, Himanshu Kumar, Gaurav Kaushal and Rohit Chaudhary (KIET). I am first author on both. Both are preprints in the repository, **not yet peer-reviewed**.

| | Calibrate the Loop, Not the Answer | Errors Are Not Choke Points |
| --- | --- | --- |
| **Question** | When a system retries until a checker accepts, does a checker calibrated on first answers keep its promised error rate, and is it worth its cost? | Where is a failed chain of thought actually decided, and is the human-labelled first error that place? |
| **Method** | Generate–verify–retry loops on maths, code and RAG with PRMs, an LLM judge and unit tests; Learn-then-Test calibration; risk computed exactly on finite populations; comparison at matched calls and matched FLOPs | Resample the generator from every prefix of failed traces (230 in ChokeBench v1) to estimate the success probability at each step; four generators; preregistered, confirmed on a held-out model family |
| **Finding** | Retries inflate risk: a first-answer threshold breaks the budget in 54% of draws (ε = 0.2); a loop-level threshold holds it in every run. Checkers save generator calls, not always compute | A PRM finds 73% of human-labelled errors but only 45% of decisive steps; 33–66% of failures are decided before step one; restart beats repair at matched compute |
| **What failed** | The FLOP advantage holds on 6 of 9 scale-up pairs but not on all 14 pooled (9/14); the hybrid policy failed 0/9 | Early signals mostly read problem difficulty (AUROC 0.588); the secondary RAG study's judge agrees only weakly with people (κ = 0.219) |
| **Links** | [Paper](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper2/main.pdf) · [Preregistration](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/results/live_hotpot/PREREGISTRATION.md) | [Paper](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf) · [ChokeBench](https://huggingface.co/datasets/Harsharhs/ChokeBench) |

<details>
<summary><b>Cite</b></summary>

```bibtex
@misc{dubey2026calibrateloop,
  title        = {Calibrate the Loop, Not the Answer: A Diagnostic Study of Risk Control in
                  Generate--Verify--Retry Loops},
  author       = {Dubey, Harsh and Saini, Harshit and Jain, Prashant and Kumar, Himanshu and
                  Kaushal, Gaurav and Chaudhary, Rohit},
  year         = {2026},
  howpublished = {\url{https://github.com/HarshDubey23/early-failure-detection-cot}}
}

@misc{dubey2026chokepoints,
  title        = {Errors Are Not Choke Points: Counterfactual Localisation of {LLM} Reasoning
                  Failures, and Why Restart Is Hard to Beat},
  author       = {Dubey, Harsh and Saini, Harshit and Jain, Prashant and Kumar, Himanshu and
                  Kaushal, Gaurav and Chaudhary, Rohit},
  year         = {2026},
  howpublished = {\url{https://github.com/HarshDubey23/early-failure-detection-cot}}
}
```

</details>

<details>
<summary><b>More projects</b></summary>
<br>

| Project | What it is | Links |
| --- | --- | --- |
| **Fraud scoring API** | XGBoost on a leakage-safe temporal split: PR-AUC 0.793 on unseen future transactions, and an honest note that it doesn't beat logistic regression | [Live API](https://fraud-scoring-api-jl0v.onrender.com/docs) · [Code](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection) |
| **RAG + LLM-as-judge** | Hybrid BM25 + dense retrieval on LanceDB, and a judge pipeline checked for position and self-preference bias; 991 judge calls for $0 | [Code](https://github.com/HarshDubey23/genai-rag-llm-judge) |
| **abhed-mcp** | Zero-dependency MCP server that puts any agent's tool calls behind Abhed's gate | [Code](https://github.com/HarshDubey23/abhed-mcp) |
| **RAG pipeline** | Search an RSNA competition blueprint with Gemini embeddings and Chroma, with page references for retrieved passages | [Code](https://github.com/HarshDubey23/Rag_Pipeline) |
| **ExpenseTracker** | React 19 + Express 5 + MongoDB finance tracker with JWT auth, bcrypt, Helmet and user-scoped CRUD | [Code](https://github.com/HarshDubey23/expensetracker) |
| **DarshanEase** | React + Express + MongoDB temple booking platform with user, organiser and admin flows | [Code](https://github.com/HarshDubey23/DarshanEase) |
| **NLP labs** | Self-attention, tokenisation and transformer fine-tuning from scratch | [Code](https://github.com/HarshDubey23/nlp_labs) |
| **Deep learning essentials** | CNNs, RNNs, backprop and optimisers implemented in PyTorch | [Code](https://github.com/HarshDubey23/Deep_Learning_Essential) |

</details>

## Numbers, with the caveat next to them

| Number | What it measures | Caveat |
| ---: | --- | --- |
| **0 / 240** | attacks that moved money through SELLABLE, vs 32 / 240 with a standard pay tool | three open-weight models, two seeds, 95% CI 0–2% |
| **636** | passing automated tests in SELLABLE (invariants, security, chaos, concurrency), regenerated by `make truth` | concurrency is still single-node SQLite |
| **1 / 47** | attacks that got through Abhed without a human (24/26 blocked on the SDK path, 0/18 false blocks) | stand-in model; the no-code gateway relies on human holds for 10 of 21 |
| **45% vs 73%** | decisive reasoning steps vs human-labelled errors a verifier finds | ChokeBench v1, 230 failed traces, exploratory |
| **0 / 4,500** | held-out people whose Saakh credit tier changes when the model is compiled into the circuit | data is UCI Taiwan 2005; single-party trusted setup |
| **27 KB** | ProctorIQ's attention model, running in the browser | 99.2% on 30 acted clips from one webcam; unmeasured on other people |
| **0.793** | fraud PR-AUC on a temporal test split | not better than logistic regression |

## What I can do, by how much evidence there is

| Level | Skills | Where it is proven |
| --- | --- | --- |
| **Deployed and kept running** | FastAPI · Next.js 15 / React · TypeScript · PostgreSQL + PostGIS · Docker Compose behind Caddy on an Azure VM · Render · GitHub Actions CI · remote MCP servers | StrataIQ, SELLABLE MCP, Abhed, ProctorIQ, the fraud API, RepoTale and Saakh: eight apps live today |
| **Built and tested in projects** | Tool calling and agent guardrails · prompt-injection evaluation · RAG with hybrid retrieval (LanceDB, BM25, RRF) · LLM-as-judge · PyTorch · ONNX Runtime Web · MediaPipe · XGBoost · Circom / Groth16 / Solidity · Express + MongoDB · Supabase · Playwright | SELLABLE, Abhed, genai-rag-llm-judge, ProctorIQ, Saakh, fraud detection, ExpenseTracker |
| **Research methods** | Preregistration · bootstrap CIs · conformal-style risk control (Learn-then-Test) · process reward models · batched inference with vLLM · benchmark construction | early-failure-detection-cot, ChokeBench |
| **Still developing** | LLM fine-tuning beyond lab scale · Redis and caching · multi-node databases · Kubernetes | NLP labs only; not yet in a shipped project |

## Recognition and external work

- 🥇 **Awards:** Winner, CodeX 3.0 Hack Arena, with Abhed (team of five) · Winner, Smart India Hackathon college round (2x) · Winner, Innotech (department)
- 💳 **Hackathon builds:** SELLABLE for the Razorpay AI Buildathon (AI Growth & Agentic Commerce track)
- 📚 **Research:** two first-author preprints (not yet peer-reviewed) · [ChokeBench](https://huggingface.co/datasets/Harsharhs/ChokeBench) dataset on Hugging Face · research repository listed on the [XERJ Corpus Hub](https://hub.xerj.org/corpus/harshdubey23--early-failure-detection-cot) (a curated repository index, not a publication)
- 🧪 **Now:** research intern on MaSecTrace, a security benchmark built from real multi-agent execution traces (Dec 2026)
- 🔧 **Open-source pull requests** (status refreshed daily from GitHub):
<!-- oss:start -->
- **[BerriAI/litellm#48368](https://github.com/BerriAI/litellm/pull/48368)** (open): fix(hosted_vllm): forward provider-specific params in Responses API (closes #48362)
- **[ethz-spylab/agentdojo#232](https://github.com/ethz-spylab/agentdojo/pull/232)** (open): Fix --max-workers > 1 passing wrong arguments to benchmark_suite
<!-- oss:end -->
- ☁️ **Certification:** AWS Certified Cloud Practitioner

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HarshDubey23/HarshDubey23/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/HarshDubey23/HarshDubey23/output/snake-light.svg" width="100%" alt="My contribution graph for the last year, eaten by a snake.">
</picture>

## Let's talk

I'm looking for **AI engineering and GenAI internships**, **research collaborations** on LLM reliability and agent security, **full-stack AI product work**, and **open-source collaboration** on MCP and evaluation tooling. If you're building agents that touch money, data or real users, I'd like to hear what breaks.

<p align="center"><a href="mailto:harshimp123455@gmail.com"><b>harshimp123455@gmail.com</b></a> · <a href="https://www.linkedin.com/in/harsh-dubey-224b08328">LinkedIn</a> · <a href="https://iamharshdubey.vercel.app">Portfolio</a> · <a href="https://iamharshdubey.vercel.app/resume.pdf">Resume</a></p>
