<!-- Build feature media from real project footage or a clearly labelled still.
Keep the recent and oss markers for the existing refresh workflow. -->

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/reel/selected-mobile.jpg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/reel/selected-desktop.jpg">
  <source media="(max-width: 600px)" srcset="./assets/reel/selected-mobile.gif">
  <img src="./assets/reel/selected-desktop.gif" width="100%" alt="Harsh Dubey's project reel: StrataIQ's deployed location simulator, RepoTale drawing an import graph, and Abhed cancelling a simulated refund. KIET, class of 2028.">
</picture>

[**Open StrataIQ**](https://strataiq-app.centralindia.cloudapp.azure.com/) &nbsp; | &nbsp; [Try RepoTale](https://harshdubey23.github.io/RepoTale/#demo) &nbsp; | &nbsp; [Portfolio](https://iamharshdubey.onrender.com/) &nbsp; | &nbsp; [Contact](mailto:harshimp123455@gmail.com)

I build applied AI products people can inspect and test. I’m a B.Tech AI & ML student at KIET, graduating in 2028, and open to AI engineering internships.

## Selected projects

### StrataIQ — would this location work for your business?

Start with the **Downtown Austin** demo. Compare a proposed site with nearby competitors, then see how your own prices and costs change the modeled outcome. The simulator uses **10,000 synthetic customers** per scenario; forecasts aren't observed sales.

[Live Azure app](https://strataiq-app.centralindia.cloudapp.azure.com/) · [Sample report](https://strataiq-app.centralindia.cloudapp.azure.com/sample-report) · [Code and methodology](https://github.com/HarshDubey23/StrataIQ)

### SELLABLE — who decides whether an agent can pay?

The agent proposes the cart. A deterministic gateway checks it before a payment can go through. Across three open-weight models, **0 of 240** attack episodes caused unauthorized simulated payments through the gateway, against **32 of 240** with direct tool access. That's a sandbox result, not a production guarantee.

[**See the benchmark**](https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md) · [Try the sandbox](https://sellable-mcp.onrender.com/) · [Code](https://github.com/HarshDubey23/SELLABLE)

### RepoTale — what might this change break?

Paste a public repo or PR and follow imports back to code. RepoTale gives you a map, a reading order, and likely places to inspect. It doesn't execute the repo or prove what will happen at runtime.

[**Open the demo**](https://harshdubey23.github.io/RepoTale/#demo) · [Code](https://github.com/HarshDubey23/RepoTale) · [Benchmark on 20 public repos](https://github.com/HarshDubey23/RepoTale/blob/main/bench/RESULTS.md)

### Abhed — a person can still say no

I worked on the backend and agent safeguards in a five-person team. The reel shows a reviewer cancelling a **simulated** refund before money moves. **Best Innovation, CodeX 3.0.** [Full demo recording](https://github.com/HarshDubey23/abhed/blob/main/docs/video/abhed-demo.mp4) · [Code](https://github.com/HarshDubey23/abhed)

## Research

- **[ChokeBench](https://huggingface.co/datasets/Harsharhs/ChokeBench):** In an exploratory analysis of 230 failed reasoning traces, a verifier identified **73%** of human-marked first errors, but **45%** of decisive steps. [Preprint](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf)
- **[Calibrate the Loop, Not the Answer](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper2/main.pdf):** Tests whether a verifier calibrated for first answers still controls error once a system retries. First-author preprint, not peer-reviewed.

<details>
<summary><strong>Open source and recent work</strong></summary>

### Upstream pull requests

<!-- oss:start -->
- **[BerriAI/litellm#48368](https://github.com/BerriAI/litellm/pull/48368)** (open): fix(hosted_vllm): forward provider-specific params in Responses API (closes #48362)
- **[ethz-spylab/agentdojo#232](https://github.com/ethz-spylab/agentdojo/pull/232)** (open): Fix --max-workers > 1 passing wrong arguments to benchmark_suite
<!-- oss:end -->

### Recently shipped

<!-- recent:start -->
- **[abhed](https://github.com/HarshDubey23/abhed)** · [Align the gateway summary with the measured evaluation](https://github.com/HarshDubey23/abhed/pull/10) · 4 Dec 2026
- **[nlp_labs](https://github.com/HarshDubey23/nlp_labs)** · [Make the first NLP lab runnable with sample reviews](https://github.com/HarshDubey23/nlp_labs/pull/1) · 4 Dec 2026
- **[DecodeLabs_internship](https://github.com/HarshDubey23/DecodeLabs_internship)** · [Make the internship demos runnable from a fresh checkout](https://github.com/HarshDubey23/DecodeLabs_internship/pull/1) · 4 Dec 2026
- **[genai-rag-llm-judge](https://github.com/HarshDubey23/genai-rag-llm-judge)** · [Reproduce the judge evaluation offline](https://github.com/HarshDubey23/genai-rag-llm-judge/pull/1) · 4 Dec 2026
- **[Rag_Pipeline](https://github.com/HarshDubey23/Rag_Pipeline)** · [Fix local Gemini setup and document PDF retrieval](https://github.com/HarshDubey23/Rag_Pipeline/pull/1) · 4 Dec 2026
- **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** · [README: headline result above the fold, real screenshots, install fix, fresh evidence](https://github.com/HarshDubey23/SELLABLE/pull/24) · 2 Dec 2026
<!-- recent:end -->

</details>

[LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328/) · AWS Certified Cloud Practitioner · 2× Smart India Hackathon winner, KIET round
