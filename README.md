<!-- Field Notes: project visuals are evidence or explicitly illustrative. Preserve the recent/oss automation markers. -->
<picture>
  <source media="(max-width: 600px)" srcset="./assets/fieldnotes/cover-mobile.jpg">
  <img src="./assets/fieldnotes/cover.jpg" width="100%" alt="Harsh Dubey, Field Notes. Editorial illustration of a miniature city map. AI engineering and applied research.">
</picture>

# Harsh Dubey

I build software people can try, then test what happens when the model gets a decision wrong.

**B.Tech CSE (AI & ML), KIET · Class of 2028** · [Portfolio](https://iamharshdubey.onrender.com/) · [LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328/) · [Email](mailto:harshimp123455@gmail.com)

**Explore:** [Full Stack](#full-stack) · [AI/ML](#ai-and-machine-learning) · [Research](#research) · [Stack & subjects](#stack-and-subjects) · [Repository index](#repository-index)

**Try first:** [StrataIQ on Azure](https://strataiq-app.centralindia.cloudapp.azure.com/) · [RepoTale import map](https://harshdubey23.github.io/RepoTale/#demo) · [Saakh sample proof](https://harshdubey23.github.io/saakh/#demo)

## Full Stack

<img src="./assets/plates/section-full.svg" width="100%" alt="Full Stack section header">

Software that people can open, inspect, or run locally. **9 projects.**

### StrataIQ

<a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><img src="./assets/fieldnotes/strataiq.jpg" width="100%" alt="Actual StrataIQ interface on Azure; 10,000 synthetic customers per scenario."></a>

**Site selection simulator.** Choose an address and business, then see how 10,000 synthetic customers change the outlook. The report describes scenarios, not observed store sales.

<sub>Next.js · FastAPI · PostGIS · MapLibre / deck.gl</sub>

[Open the Azure demo](https://strataiq-app.centralindia.cloudapp.azure.com/) · [Sample report](https://strataiq-app.centralindia.cloudapp.azure.com/sample-report) · [Source](https://github.com/HarshDubey23/StrataIQ)

### RepoTale

<a href="https://harshdubey23.github.io/RepoTale/#demo"><img src="./assets/fieldnotes/repotale.jpg" width="100%" alt="Actual RepoTale import graph, with labelled codebase subsystems."></a>

**Repository explorer.** Follow an import back to the code that owns it. The graph comes from static analysis; it isn’t proof of runtime behavior.

<sub>TypeScript · static analysis · GitHub Pages</sub>

[Try the public example](https://harshdubey23.github.io/RepoTale/#demo) · [Read the benchmark](https://github.com/HarshDubey23/RepoTale/blob/main/bench/RESULTS.md) · [Source](https://github.com/HarshDubey23/RepoTale)

<details>
<summary>Watch the real RepoTale demo (GIF)</summary>

<img src="./assets/fieldnotes/repotale-demo.gif" width="100%" alt="A genuine RepoTale recording showing the ky import graph and the referenced source files.">

</details>

### Abhed

<a href="https://github.com/HarshDubey23/abhed/blob/main/docs/video/abhed-demo.mp4"><img src="./assets/plates/abhed.jpg" width="100%" alt="Actual Abhed landing page; the linked recording shows a simulated refund held for approval."></a>

**Human approval for agent actions.** Watch a reviewer hold and cancel a simulated refund. I worked on backend safeguards in the team that won Best Innovation at CodeX 3.0.

<sub>TypeScript · Next.js · Supabase</sub>

[Watch without an account](https://github.com/HarshDubey23/abhed/blob/main/docs/video/abhed-demo.mp4) · [Interactive demo (email signup)](https://abhed.onrender.com/signup?next=%2Fdemo) · [Source](https://github.com/HarshDubey23/abhed)

<details>
<summary>Watch a simulated refund get held and cancelled (GIF)</summary>

<img src="./assets/fieldnotes/abhed-demo.gif" width="100%" alt="A genuine Abhed recording showing a pending simulated refund being cancelled in the review flow.">

</details>

<details>
<summary><strong>Six more applications and developer tools</strong></summary>

#### RepoReel

<a href="https://www.npmjs.com/package/@theharshdubey/reporeel"><img src="./assets/plates/reporeel.svg" width="100%" alt="A film strip, marked story, voice, and film, depicts the RepoReel pipeline."></a>

**README media toolkit.** Converts a repository storyboard into narrated video, captions, a GIF, and an architecture figure. This is the CLI and rendering package, separate from RepoTale’s explorer.

<sub>TypeScript · Node.js · Chromium · FFmpeg</sub>

[View npm package](https://www.npmjs.com/package/@theharshdubey/reporeel) · [Source](https://github.com/HarshDubey23/reporeel)

#### Abhed MCP

<a href="https://github.com/HarshDubey23/abhed-mcp"><img src="./assets/plates/abhed-mcp.svg" width="100%" alt="A proposed tool call can be allowed, sent for review, or blocked."></a>

**Agent gateway integration.** A Node.js adapter that routes a compatible agent’s proposed tool calls into Abhed’s allow, review or block decision. It needs an Abhed instance and an agent key.

<sub>Node.js · MCP · API integration</sub>

[Source](https://github.com/HarshDubey23/abhed-mcp)

#### Chandra Gram Sabha

<a href="https://github.com/HarshDubey23/chandragramsabha"><img src="./assets/plates/chandra.svg" width="100%" alt="An audio waveform leads to an illustrated departmental ticket."></a>

**Voice-first civic tech.** A village-governance prototype that turns spoken grievances into departmental tickets. It is a prototype, not an official municipal reporting channel.

<sub>Next.js · TypeScript · Bun · Vapi</sub>

[Source](https://github.com/HarshDubey23/chandragramsabha)

#### DarshanEase

<a href="https://github.com/HarshDubey23/DarshanEase"><img src="./assets/plates/darshanease.svg" width="100%" alt="Three stages labeled Browse, Book and Manage represent DarshanEase."></a>

**Temple booking and queues.** A darshan booking app with separate journeys for visitors, organizers and admins. The repository explains how to run the application locally.

<sub>React · Express · MongoDB · Tailwind</sub>

[Source](https://github.com/HarshDubey23/DarshanEase)

#### ExpenseTracker

<a href="https://github.com/HarshDubey23/expensetracker"><img src="./assets/plates/expense.svg" width="100%" alt="A ledger marked Sign in, Record and Summarize."></a>

**Personal finance app.** Signs users in and keeps each person’s expense CRUD and category summaries scoped to their account.

<sub>React · Express · MongoDB · JWT</sub>

[Source](https://github.com/HarshDubey23/expensetracker)

#### JollyRx storefront prototype

<a href="https://harshdubey23.github.io/jollyrx-zoho-b2b-prototype/"><img src="./assets/plates/jollyrx.svg" width="100%" alt="A catalogue and an internal workspace are connected by a request for quote."></a>

**B2B catalogue and quote requests.** An internship assignment that separates a masked storefront from internal operations. The public preview is static, not an active pharmaceutical service.

<sub>JavaScript · Zoho Creator / Commerce / Flow</sub>

[Open the static storefront](https://harshdubey23.github.io/jollyrx-zoho-b2b-prototype/) · [Source](https://github.com/HarshDubey23/jollyrx-zoho-b2b-prototype)

</details>

## AI and Machine Learning

<img src="./assets/plates/section-ml.svg" width="100%" alt="AI and Machine Learning section header">

Systems that use models, with the tests and limits next to the demos. **7 projects.**

### SELLABLE

<a href="https://sellable-mcp.onrender.com/#try"><img src="./assets/fieldnotes/sellable.jpg" width="100%" alt="Three-model sandbox: unauthorized simulated payments were 32 of 240 with direct access, 36 of 240 using a prompt filter, and 0 of 240 with the gateway. All setups cleared the 48 authorized controls."></a>

**Payment rules for agents.** A model proposes a basket; code enforces the payment rules. The three-model sandbox recorded 0/240 unauthorized simulated payments with the gateway, versus 32/240 with direct access and 36/240 with a prompt filter. Each setup passed 48/48 authorized controls. No real money moved.

<sub>Python · FastAPI · MCP · GitHub Actions</sub>

[Open the sandbox](https://sellable-mcp.onrender.com/#try) · [Read the benchmark](https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md) · [Source](https://github.com/HarshDubey23/SELLABLE)

### ProctorIQ

<a href="https://proctoriq-exam.onrender.com/"><img src="./assets/plates/proctoriq.jpg" width="100%" alt="Actual ProctorIQ interface; an approximately 27 KB model runs in the browser."></a>

**On-device computer vision.** Runs a roughly 27 KB quantized model in the browser. The public Self-Test opens signed out and asks for camera permission to run; it is not a validation on real exams.

<sub>TypeScript · MediaPipe · ONNX Runtime Web · FastAPI</sub>

[Open Self-Test](https://proctoriq-exam.onrender.com/) · [Model card](https://proctoriq-exam.onrender.com/model) · [Source](https://github.com/HarshDubey23/ProctorIQ)

### Saakh

<a href="https://harshdubey23.github.io/saakh/#demo"><img src="./assets/plates/saakh.jpg" width="100%" alt="Actual Saakh interface: prove a tier with a browser example without giving a bank record."></a>

**Private ML inference.** Generate a credit-tier proof from a built-in example without sharing the underlying statement. The browser demo needs no wallet or real bank data and does not make a real lending decision.

<sub>TypeScript · Circom · Groth16 · Solidity</sub>

[Generate a sample proof](https://harshdubey23.github.io/saakh/#demo) · [Source](https://github.com/HarshDubey23/saakh)

<details>
<summary>Watch the sample proof being generated (GIF)</summary>

<img src="./assets/fieldnotes/saakh-demo.gif" width="100%" alt="A genuine Saakh recording showing the built-in example transformed into a proof and a tier displayed.">

</details>

### Creator Outreach Engine

<a href="https://edxso-outreach-engine.onrender.com/"><img src="./assets/plates/outreach.jpg" width="100%" alt="Actual read-only results for Creator Outreach Engine; 2,629 unique channels across eight briefs."></a>

**Retrieval and ranking.** An assignment prototype that screened 2,629 unique YouTube channels across eight demo briefs. The public dashboard is read-only, with contact information masked.

<sub>Python · FastAPI · YouTube Data API · n8n</sub>

[Open public results](https://edxso-outreach-engine.onrender.com/) · [Classifier model card](https://github.com/HarshDubey23/edxso-influencer-outreach/blob/main/MODEL_CARD.md) · [Source](https://github.com/HarshDubey23/edxso-influencer-outreach)

<details>
<summary><strong>Three more ML projects and experiments</strong></summary>

#### Credit-card fraud scoring

<a href="https://github.com/HarshDubey23/Credit-Card-Fraud-Detection/blob/main/results/RESULTS.md"><img src="./assets/plates/fraud.svg" width="100%" alt="Test PR-AUC 0.793 on this dataset; the 95% confidence interval is 0.702 to 0.875."></a>

**Imbalanced classification.** Compares baselines on a time-based holdout. The selected XGBoost model reached 0.793 test PR-AUC (95% CI: 0.702–0.875) on this dataset. This is not a production fraud rate.

<sub>Python · XGBoost · scikit-learn · FastAPI</sub>

[See the results](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection/blob/main/results/RESULTS.md) · [Model card](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection/blob/main/docs/MODEL_CARD.md) · [Source](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection)

#### PDF retrieval assistant

<a href="https://github.com/HarshDubey23/Rag_Pipeline"><img src="./assets/plates/rag.svg" width="100%" alt="A PDF is turned into chunks and then linked to source pages."></a>

**Document question answering.** Chunks a technical PDF, retrieves relevant text and shows source pages next to the answer. A retrieved page is useful context, not proof of every statement the model makes.

<sub>Python · Streamlit · LangChain · Chroma · Gemini</sub>

[Source](https://github.com/HarshDubey23/Rag_Pipeline)

#### DecodeLabs ML projects

<a href="https://github.com/HarshDubey23/DecodeLabs_internship"><img src="./assets/plates/decode.svg" width="100%" alt="Four distinct experiments labeled Rules, KNN, TF-IDF, and OCR."></a>

**Internship project collection.** Four small projects: a rule-based chatbot, k-nearest-neighbour Iris classification, a TF-IDF skills recommender and an OCR comparison on scans. Each has its own sample or output.

<sub>Python · scikit-learn · TF-IDF · OCR</sub>

[Source](https://github.com/HarshDubey23/DecodeLabs_internship)

[Chatbot](https://github.com/HarshDubey23/DecodeLabs_internship/tree/main/Project-1-Rule-Based-Chatbot) · [Iris classification](https://github.com/HarshDubey23/DecodeLabs_internship/tree/main/Project-2-Classification) · [Skills recommender](https://github.com/HarshDubey23/DecodeLabs_internship/tree/main/Project-3-Recommendation-System) · [OCR](https://github.com/HarshDubey23/DecodeLabs_internship/tree/main/Project-4-Image-Text-Recognition)

</details>

## Research

<img src="./assets/plates/section-research.svg" width="100%" alt="Research section header">

Preprints and reproducible experiments. Findings are scoped to their evaluation settings. **3 studies across 2 public repositories.**

### Errors Are Not Choke Points

<a href="https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf"><img src="./assets/fieldnotes/chokebench.jpg" width="100%" alt="An editorial tracing sketch beside the ChokeBench result: one verifier localized 73% of first errors and 45% of choke points."></a>

**Reasoning evaluation.** ChokeBench resamples from intermediate prefixes to locate where a failed trace loses recoverability. In an exploratory 230-trace comparison, one verifier found 73% of annotated first errors and 45% of measured choke points.

<sub>Counterfactual resampling · process reward models · ProcessBench</sub>

[Read the preprint](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf) · [Open the dataset](https://huggingface.co/datasets/Harsharhs/ChokeBench) · [Source](https://github.com/HarshDubey23/early-failure-detection-cot)

### Calibrate the Loop, Not the Answer

<a href="https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper2/main.pdf"><img src="./assets/plates/retry.svg" width="100%" alt="A conceptual retry loop with an outgoing arrow marked Delivered."></a>

**Risk control for retry systems.** Tests why a verifier threshold chosen on first attempts may not hold for answers delivered after retries. The paper compares checker-gated and checker-free policies under matched budgets and separates registered from exploratory results.

<sub>Learn-then-Test · selective prediction · budget-matched evaluation</sub>

[Read the preprint](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper2/main.pdf) · [Read the preregistration](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/results/live_hotpot/PREREGISTRATION.md) · [Source](https://github.com/HarshDubey23/early-failure-detection-cot)

### Hybrid retrieval & LLM-as-judge

<a href="https://github.com/HarshDubey23/genai-rag-llm-judge#problem-2-llm-as-judge"><img src="./assets/plates/judge.svg" width="100%" alt="A schematic swaps the positions of two answers before judging."></a>

**Reproducible evaluation study.** Pairs BM25 with dense retrieval, then tests the judge for position bias and self-preference. The published setup can replay its judge report offline; small judge comparisons are not broad model rankings.

<sub>Python · LanceDB · BM25 + dense · RRF</sub>

[See method and results](https://github.com/HarshDubey23/genai-rag-llm-judge#problem-2-llm-as-judge) · [Source](https://github.com/HarshDubey23/genai-rag-llm-judge)

## Stack and subjects

**Full Stack.** TypeScript, JavaScript, React, Next.js, Node.js, Express and FastAPI. PostgreSQL/PostGIS, Supabase and MongoDB. Topics: APIs, authentication, data modeling, geospatial interfaces and human approval flows.

**AI and Machine Learning.** Python, PyTorch, scikit-learn, XGBoost, ONNX Runtime, MediaPipe and LangChain. Topics: supervised learning, deep learning, computer vision, NLP, tokenization, self-attention and transformers, retrieval and RAG, generative AI, tool-using agents and verifier evaluation.

**Research methods.** Temporal holdouts, calibration, matched-budget experiments, baseline comparisons, confidence intervals and documented reproducibility.

**CS foundations.** Data structures and algorithms, database systems, operating systems and computer networks.

**Delivery.** Docker, GitHub Actions CI/CD, Azure, Render and GitHub Pages. Topics: testing, policy enforcement, audit trails and privacy boundaries. AWS Certified Cloud Practitioner.

## Repository index

All **29 public repositories** on this profile, grouped by what they are. Projects and research are separate from coursework, earlier iterations and forks.

<details>
<summary><strong>Open the complete public inventory</strong></summary>

### Full Stack repositories

- **[StrataIQ](https://github.com/HarshDubey23/StrataIQ)** — Site selection simulator
- **[RepoTale](https://github.com/HarshDubey23/RepoTale)** — Repository explorer
- **[abhed](https://github.com/HarshDubey23/abhed)** — Human approval for agent actions
- **[reporeel](https://github.com/HarshDubey23/reporeel)** — README media toolkit
- **[abhed-mcp](https://github.com/HarshDubey23/abhed-mcp)** — Agent gateway integration
- **[chandragramsabha](https://github.com/HarshDubey23/chandragramsabha)** — Voice-first civic tech
- **[DarshanEase](https://github.com/HarshDubey23/DarshanEase)** — Temple booking and queues
- **[expensetracker](https://github.com/HarshDubey23/expensetracker)** — Personal finance app
- **[jollyrx-zoho-b2b-prototype](https://github.com/HarshDubey23/jollyrx-zoho-b2b-prototype)** — B2B catalogue and quote requests

### AI and Machine Learning repositories

- **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** — Payment rules for agents
- **[ProctorIQ](https://github.com/HarshDubey23/ProctorIQ)** — On-device computer vision
- **[saakh](https://github.com/HarshDubey23/saakh)** — Private ML inference
- **[edxso-influencer-outreach](https://github.com/HarshDubey23/edxso-influencer-outreach)** — Retrieval and ranking
- **[Credit-Card-Fraud-Detection](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection)** — Imbalanced classification
- **[Rag_Pipeline](https://github.com/HarshDubey23/Rag_Pipeline)** — Document question answering
- **[DecodeLabs_internship](https://github.com/HarshDubey23/DecodeLabs_internship)** — Internship project collection

### Research repositories

- **[early-failure-detection-cot](https://github.com/HarshDubey23/early-failure-detection-cot)** — ChokeBench and loop-level calibration
- **[genai-rag-llm-judge](https://github.com/HarshDubey23/genai-rag-llm-judge)** — Reproducible evaluation study

### Coursework, archive and profile

- **[nlp_labs](https://github.com/HarshDubey23/nlp_labs)** — NLP and transformer coursework notebooks
- **[Deep_Learning_Essential](https://github.com/HarshDubey23/Deep_Learning_Essential)** — archived deep-learning coursework
- **[StratIq](https://github.com/HarshDubey23/StratIq)** — earlier StrataIQ implementation; not the current app
- **[HarshDubey23](https://github.com/HarshDubey23/HarshDubey23)** — profile README, graphics and refresh automation

### Forks and contribution workspaces

A fork is listed as a fork, not as an original build.

- **[Browser-s-Agent](https://github.com/HarshDubey23/Browser-s-Agent)** — fork of [Gauravkkaushal/Browser-s-Agent](https://github.com/Gauravkkaushal/Browser-s-Agent)
- **[agentdojo](https://github.com/HarshDubey23/agentdojo)** — fork of [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo)
- **[servers](https://github.com/HarshDubey23/servers)** — fork of [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- **[transformers](https://github.com/HarshDubey23/transformers)** — fork of [huggingface/transformers](https://github.com/huggingface/transformers)
- **[Guardrails](https://github.com/HarshDubey23/Guardrails)** — fork of [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)
- **[litellm](https://github.com/HarshDubey23/litellm)** — fork of [BerriAI/litellm](https://github.com/BerriAI/litellm)
- **[MSE-2-SSED-Evening](https://github.com/HarshDubey23/MSE-2-SSED-Evening)** — fork of [atindeRR/MSE-2-SSED-Evening](https://github.com/atindeRR/MSE-2-SSED-Evening)

</details>

## Open source

<!-- oss:start -->
- **[BerriAI/litellm#48368](https://github.com/BerriAI/litellm/pull/48368)** (open): fix(hosted_vllm): forward provider-specific params in Responses API (closes #48362)
- **[ethz-spylab/agentdojo#232](https://github.com/ethz-spylab/agentdojo/pull/232)** (open): Fix --max-workers > 1 passing wrong arguments to benchmark_suite
<!-- oss:end -->

<details>
<summary>Recent updates</summary>

<!-- recent:start -->
- **[abhed](https://github.com/HarshDubey23/abhed)** · [Align the gateway summary with the measured evaluation](https://github.com/HarshDubey23/abhed/pull/10) · 4 Dec 2026
- **[nlp_labs](https://github.com/HarshDubey23/nlp_labs)** · [Make the first NLP lab runnable with sample reviews](https://github.com/HarshDubey23/nlp_labs/pull/1) · 4 Dec 2026
- **[DecodeLabs_internship](https://github.com/HarshDubey23/DecodeLabs_internship)** · [Make the internship demos runnable from a fresh checkout](https://github.com/HarshDubey23/DecodeLabs_internship/pull/1) · 4 Dec 2026
- **[genai-rag-llm-judge](https://github.com/HarshDubey23/genai-rag-llm-judge)** · [Reproduce the judge evaluation offline](https://github.com/HarshDubey23/genai-rag-llm-judge/pull/1) · 4 Dec 2026
- **[Rag_Pipeline](https://github.com/HarshDubey23/Rag_Pipeline)** · [Fix local Gemini setup and document PDF retrieval](https://github.com/HarshDubey23/Rag_Pipeline/pull/1) · 4 Dec 2026
- **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** · [README: headline result above the fold, real screenshots, install fix, fresh evidence](https://github.com/HarshDubey23/SELLABLE/pull/24) · 2 Dec 2026
<!-- recent:end -->

</details>

**Also:** 2× Smart India Hackathon, KIET round winner · Innotech department round winner.
