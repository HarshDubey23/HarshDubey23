<a href="https://iamharshdubey.vercel.app"><img src="./assets/banner.svg" width="100%" alt="Harsh Dubey · AI engineering"></a>

# Harsh Dubey

I’m a B.Tech student in computer science at KIET, specialising in AI and machine learning. I build tools that sit between a model’s suggestion and a decision someone has to trust. In my shopping agent, for example, the model can propose a cart. Only the buyer can approve what gets paid.

I’m looking for **AI engineering internships** and **research collaborations on LLM reliability**. [Portfolio](https://iamharshdubey.vercel.app) · [Résumé (PDF)](https://iamharshdubey.vercel.app/resume.pdf) · [LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328) · [Email](mailto:harshimp123455@gmail.com)

## Three projects to try

### SELLABLE · Who gets to approve a purchase?

The model selects an item and quantity. The server prices the cart and binds the buyer’s approval to that exact order. In a sandbox evaluation across three open-weight models, **0 of 240** injected listings led to a payment through the gateway. The same benchmark recorded **32 of 240** with a direct payment tool. [Try the sandbox](https://sellable-mcp.onrender.com) · [Benchmark and limitations](https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md) · [Code](https://github.com/HarshDubey23/SELLABLE)

### ProctorIQ · What can a browser infer from a webcam?

Open **Self-Test** to see a 27 KB ONNX model classify attention on your device. Video stays in the browser. The model scored **99.22% across 384 windows from 30 held-out acted clips** recorded on one webcam. Accuracy across people and real exams is unmeasured. The hosted site runs Self-Test. The local API adds exam sessions and signed reports. [Try Self-Test](https://proctoriq-exam.onrender.com) · [Read the benchmark](https://github.com/HarshDubey23/ProctorIQ/blob/main/docs/BENCHMARK.md) · [Run the full app](https://github.com/HarshDubey23/ProctorIQ#run-it-locally)

### StrataIQ · Would a café work on this street?

Pick a location, change the price or rent, and see how the estimated break-even point moves. A discrete-choice model simulates 10,000 synthetic customers choosing between the shop, nearby competitors, and making no purchase. The methodology documents how those assumptions affect the result. [Try the simulation](https://strataiq-app.centralindia.cloudapp.azure.com/) · [Read the model](https://github.com/HarshDubey23/StrataIQ/blob/main/docs/MODEL.md) · [Code](https://github.com/HarshDubey23/StrataIQ)

## Research on LLM reliability

I’m first author on two preprints with Harshit Saini, Prashant Jain, Himanshu Kumar, Gaurav Kaushal, and Rohit Chaudhary at KIET.

- **Calibrate the Loop, Not the Answer.** If a model retries until a checker accepts, how often is the delivered answer wrong? On MATH-500, a threshold calibrated on first answers exceeded a 20% error budget in 54% of calibration draws. Calibrating on the answers the loop delivered held the budget in the reported runs. [Paper](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper2/main.pdf) · [Preregistration](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/results/live_hotpot/PREREGISTRATION.md)
- **Errors Are Not Choke Points.** We resampled failed reasoning traces to find the steps where the chance of recovery changed most. On ChokeBench v1, a process reward model located 73% of human-labelled first errors and 45% of those decisive steps. [Paper](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf) · [ChokeBench dataset](https://huggingface.co/datasets/Harsharhs/ChokeBench)

## More work

| Project | Where to start |
| --- | --- |
| **Abhed** · CodeX 3.0 winning team | I built the backend and agent policy checks on a team of five. Follow a tool call from a rule decision to human approval and a signed audit record. [Demo](https://abhed.onrender.com) · [Evaluation](https://github.com/HarshDubey23/abhed/blob/main/eval/RESULTS.md) · [MCP adapter](https://github.com/HarshDubey23/abhed-mcp) |
| **Saakh** · Private credit scoring | Generate a credit-tier proof in the browser and verify it on a local EVM. The integer model preserved the tier on all 4,500 held-out records. [Demo](https://harshdubey23.github.io/saakh/) · [Code and setup assumptions](https://github.com/HarshDubey23/saakh) |
| **RAG and LLM-as-judge** · Evaluation | Compare hybrid and dense retrieval on the same questions, then inspect what happens when a judge sees the same answer pair in reverse order. [Retrieval results](https://github.com/HarshDubey23/genai-rag-llm-judge/blob/main/results/rag_eval.json) · [Judge experiment](https://github.com/HarshDubey23/genai-rag-llm-judge) |
| **RepoTale** · Developer tools | Explore a repository’s import graph and follow the architecture back to source. [Interactive demo](https://harshdubey23.github.io/RepoTale/) · [CLI and MCP server](https://github.com/HarshDubey23/RepoTale) |
| **Fraud scoring** · Applied ML | Compare XGBoost with logistic regression on a later transaction window. The model card documents the operating threshold. [Results](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection/blob/main/results/RESULTS.md) · [Model card](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection/blob/main/docs/MODEL_CARD.md) |
| **Creator Outreach Engine** · Applied ML | Explore a dashboard built from 2,629 YouTube channels, with niche classification and a human review step for outreach. [Dashboard](https://edxso-outreach-engine.onrender.com/app.html) · [Code](https://github.com/HarshDubey23/edxso-influencer-outreach) |

<details>
<summary>Open-source contributions and recent pull requests</summary>

### Contributions to other projects

<!-- oss:start -->
- **[BerriAI/litellm#48368](https://github.com/BerriAI/litellm/pull/48368)** (open): fix(hosted_vllm): forward provider-specific params in Responses API (closes #48362)
- **[ethz-spylab/agentdojo#232](https://github.com/ethz-spylab/agentdojo/pull/232)** (open): Fix --max-workers > 1 passing wrong arguments to benchmark_suite
<!-- oss:end -->

### Recently merged in my repositories

<!-- recent:start -->
- **[Rag_Pipeline](https://github.com/HarshDubey23/Rag_Pipeline)** · [Fix local Gemini setup and document PDF retrieval](https://github.com/HarshDubey23/Rag_Pipeline/pull/1) · 4 Dec 2026
- **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** · [README: headline result above the fold, real screenshots, install fix, fresh evidence](https://github.com/HarshDubey23/SELLABLE/pull/24) · 2 Dec 2026
- **[ProctorIQ](https://github.com/HarshDubey23/ProctorIQ)** · [README: screenshot, design rationale, pipeline diagram, confusion matrix](https://github.com/HarshDubey23/ProctorIQ/pull/8) · 2 Dec 2026
- **[abhed-mcp](https://github.com/HarshDubey23/abhed-mcp)** · [README: point the core link at abhed](https://github.com/HarshDubey23/abhed-mcp/pull/6) · 2 Dec 2026
- **[early-failure-detection-cot](https://github.com/HarshDubey23/early-failure-detection-cot)** · [Feat/risk controlled restart app e9j5wt](https://github.com/HarshDubey23/early-failure-detection-cot/pull/21) · 2 Dec 2026
- **[abhed](https://github.com/HarshDubey23/abhed)** · [docs: autoplaying highlight loops at the top of the README](https://github.com/HarshDubey23/abhed/pull/9) · 14 Nov 2026
<!-- recent:end -->

</details>

<details>
<summary>Background and recognition</summary>

- Research intern on MaSecTrace, a security benchmark built from multi-agent execution traces (December 2026).
- Winner, CodeX 3.0 Hack Arena with Abhed. Two college-round wins at Smart India Hackathon and a department win at Innotech.
- Built SELLABLE for the Razorpay AI Buildathon. AWS Certified Cloud Practitioner.

</details>
