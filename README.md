<!-- Banner: tools/banner.py. Screenshots in assets/shots are taken from the live apps. -->

<a href="https://iamharshdubey.vercel.app"><img src="./assets/banner.svg" width="100%" alt="Harsh Dubey, full-stack and agentic AI engineer. I ship full-stack products, and AI agents that can't go off the rails: a policy gate blocks an over-budget payment and a prompt injection, allows a read-only search, and holds a refund for human approval."></a>

<p align="center">
  <a href="https://iamharshdubey.vercel.app"><img src="https://img.shields.io/badge/Portfolio-iamharshdubey-0b0f14?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/harsh-dubey-224b08328"><img src="https://img.shields.io/badge/LinkedIn-Harsh_Dubey-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:harshimp123455@gmail.com"><img src="https://img.shields.io/badge/Email-Hire_me-d29922?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://iamharshdubey.vercel.app/resume.pdf"><img src="https://img.shields.io/badge/Resume-PDF-444?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resume PDF"></a>
  <a href="https://huggingface.co/datasets/Harsharhs/ChokeBench"><img src="https://img.shields.io/badge/Dataset-ChokeBench-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="ChokeBench on Hugging Face"></a>
</p>

### I build the layer that decides whether an AI agent's action is allowed, and I measure it with real attacks.

I build whole products: the **frontend** people use, the **backend** and database behind it, the **deployment** that keeps it running, and the **guardrails** that stop an AI agent from doing something it shouldn't. Every project below has a live demo, CI, and its numbers published with the caveat next to them.

- 🧱 **Full stack**: 7 apps live today, from Next.js and React frontends to FastAPI and Express backends on PostgreSQL, deployed on Azure and Render
- 🛡️ **Guardrails**: 0 of 240 prompt-injection attacks moved money through SELLABLE's deterministic gate
- 🔬 **Research**: first author of two preregistered LLM-reliability studies, *Calibrate the Loop, Not the Answer* and *Errors Are Not Choke Points* (dataset [ChokeBench](https://huggingface.co/datasets/Harsharhs/ChokeBench))
- 🔐 **Zero-knowledge**: a neural credit model compiled into a 15,219-constraint circuit, verified on-chain for ~309k gas ([Saakh](https://github.com/HarshDubey23/saakh))
- 🧪 **Now**: research intern on MaSecTrace, a public security benchmark built from real multi-agent execution traces (Dec 2026)
- 🏆 **Winner**, CodeX 3.0 Hack Arena · 2x Smart India Hackathon (college round)
- 🎓 B.Tech CSE (AI & ML), KIET Group of Institutions, 2028 · open to **paid remote work on agent security, LLM evaluation and MCP infrastructure**

## What I do end to end

| Layer | What I build | Where you can see it |
| --- | --- | --- |
| 🎨 **Frontend** | Next.js 15 and React apps with 3D maps (MapLibre, deck.gl), a voice-driven UI, and ML that runs in the browser (ONNX, MediaPipe WASM) | [StrataIQ](https://strataiq-app.centralindia.cloudapp.azure.com/) · [ProctorIQ](https://proctoriq-exam.onrender.com) · [Abhed](https://abhed.onrender.com) |
| ⚙️ **Backend** | FastAPI and Express services, REST APIs, JWT auth, crash-safe payment state machines, PostgreSQL/PostGIS, Supabase, SQLite, MongoDB | [SELLABLE](https://github.com/HarshDubey23/SELLABLE) · [StrataIQ](https://github.com/HarshDubey23/StratIq) · [ExpenseTracker](https://github.com/HarshDubey23/expensetracker) |
| 🚀 **Deployment & ops** | Docker Compose on an Azure Ubuntu VM behind Caddy (automatic HTTPS, security headers, zero-error restarts), Render services, GitHub Actions CI, end-to-end and live smoke tests, database backups, load tests | [StrataIQ on Azure](https://strataiq-app.centralindia.cloudapp.azure.com/) · [SELLABLE CI](https://github.com/HarshDubey23/SELLABLE/actions) |
| 🛡️ **Guardrails** | Deterministic policy gates for agent tool calls, prompt-injection defence, human approval bound to a hash of the exact action, signed tamper-evident ledgers | [SELLABLE](https://sellable-mcp.onrender.com) · [Abhed](https://abhed.onrender.com) |
| 🤖 **AI & agents** | Remote MCP servers, tool calling, voice agents, RAG, LLM evaluation, where the LLM proposes and tested code decides | [SELLABLE MCP](https://sellable-mcp.onrender.com) · [RepoTale MCP](https://github.com/HarshDubey23/RepoTale) · [Research](https://github.com/HarshDubey23/early-failure-detection-cot) |
| 🔐 **Applied crypto** | Zero-knowledge circuits (Circom, Groth16), Solidity verifiers, EdDSA signatures, nullifiers, hash-chained Ed25519 ledgers | [Saakh](https://github.com/HarshDubey23/saakh) · [Abhed](https://github.com/HarshDubey23/abhed) |

## Featured work

<table>
<tr>
<td width="50%" valign="top">
<a href="https://sellable-mcp.onrender.com"><img src="./assets/shots/sellable.jpg" alt="SELLABLE MCP landing page: give your agent a wallet it can't open."></a>
<h3>SELLABLE</h3>
<p>A shopping agent that <b>structurally cannot spend your money</b>. The LLM may only propose a SKU and a quantity; a 12-rule deterministic, fail-closed gateway decides whether money moves, at p95 &lt; 5 ms. Remote MCP server for Claude, ChatGPT, Cursor and VS Code.</p>
<p><code>0 / 240 attacks moved money</code> <code>622 tests</code> <code>PyPI</code></p>
<p><a href="https://sellable-mcp.onrender.com"><b>Live MCP server</b></a> · <a href="https://github.com/HarshDubey23/SELLABLE">Code</a> · <a href="https://pypi.org/project/sellable-mcp/">PyPI</a></p>
</td>
<td width="50%" valign="top">
<a href="https://abhed.onrender.com"><img src="./assets/shots/abhed.jpg" alt="Abhed landing page: the accountability layer for AI agents."></a>
<h3>Abhed · CodeX 3.0 winner</h3>
<p>One gate for every action an AI agent takes. A rulebook checks each tool call, risky ones go to a person's phone, and every decision lands on a hash-chained, Ed25519-signed ledger. I owned AI security and backend in a team of five.</p>
<p><code>1 / 47 attacks through</code> <code>0 / 18 false blocks</code> <code>MCP</code></p>
<p><a href="https://abhed.onrender.com"><b>Live app</b></a> · <a href="https://github.com/HarshDubey23/abhed">Code</a> · <a href="https://github.com/HarshDubey23/abhed-mcp">MCP server</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><img src="./assets/shots/strataiq.jpg" alt="StrataIQ: know your numbers before you sign the lease, with a 3D map of a neighbourhood."></a>
<h3>StrataIQ</h3>
<p>Test a shop location before you sign the lease. <b>10,000 synthetic customers</b>, each with a 615-parameter genome grounded in official census data, choose between you, real competitors and not buying. A voice agent drives the app; the LLM never makes a number.</p>
<p><code>multinomial logit</code> <code>Monte Carlo P(loss)</code> <code>Azure</code></p>
<p><a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><b>Live app</b></a> · <a href="https://github.com/HarshDubey23/StratIq">Code</a></p>
</td>
<td width="50%" valign="top">
<a href="https://proctoriq-exam.onrender.com"><img src="./assets/shots/proctoriq.jpg" alt="ProctorIQ: browser-first, privacy-preserving exam integrity."></a>
<h3>ProctorIQ</h3>
<p>Exam-integrity analytics where <b>video never leaves the device</b>. MediaPipe finds 478 face landmarks in the browser, a 27 KB ONNX model classifies attention in under 15 ms, and the server only sees signed events.</p>
<p><code>27 KB model</code> <code>99.2% held-out</code> <code>on-device</code></p>
<p><a href="https://proctoriq-exam.onrender.com"><b>Live site</b></a> · <a href="https://github.com/HarshDubey23/ProctorIQ">Code</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/HarshDubey23/early-failure-detection-cot"><img src="./assets/shots/research.jpg" alt="Charts from the research: errors are not choke points, and restart is hard to beat."></a>
<h3>LLM reliability research · 2 papers</h3>
<p><b>Calibrate the Loop, Not the Answer:</b> a checker tuned on first answers breaks its error budget inside a retry loop (54% of draws at ε = 0.2); calibrating the loop holds it in every run. <b>Errors Are Not Choke Points:</b> a verifier finds 73% of human-labelled errors but only <b>45% of decisive steps</b>, and restart beats repair at matched compute. Released as <b>ChokeBench</b>.</p>
<p><code>preregistered</code> <code>failed hypotheses reported</code> <code>XERJ Corpus Hub</code></p>
<p><a href="https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper2/main.pdf"><b>Paper 2</b></a> · <a href="https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf"><b>Paper 1</b></a> · <a href="https://huggingface.co/datasets/Harsharhs/ChokeBench">Dataset</a> · <a href="https://github.com/HarshDubey23/early-failure-detection-cot">Code</a></p>
</td>
<td width="50%" valign="top">
<a href="https://edxso-outreach-engine.onrender.com/app.html"><img src="./assets/shots/outreach.jpg" alt="Outreach engine dashboard: from 2,629 real YouTube channels to personalised, reviewed outreach."></a>
<h3>Creator Outreach Engine</h3>
<p>From 2,629 real YouTube channels to personalised, <b>human-reviewed</b> outreach: explainable filters, a trained niche classifier, an authenticity score, Gemini-written messages and n8n + Gmail sending with crash-safe dedupe.</p>
<p><code>ML classifier</code> <code>Gemini</code> <code>human-in-the-loop</code></p>
<p><a href="https://edxso-outreach-engine.onrender.com/app.html"><b>Live dashboard</b></a> · <a href="https://github.com/HarshDubey23/edxso-influencer-outreach">Code</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/HarshDubey23/saakh"><img src="./assets/shots/saakh.jpg" alt="Saakh: prove you're good for it, show nothing. A bank signs 19 numbers, your device proves a credit tier, the lending pool sees only the tier."></a>
<h3>Saakh · zero-knowledge credit</h3>
<p>Borrow on-chain <b>without showing your bank statement</b>. A neural credit model is compiled into a Circom circuit; your browser proves your tier from a bank-signed statement in about a second, and a Solidity contract learns one letter. 7 of 7 cheating attacks are stopped, each as a test.</p>
<p><code>15,219 constraints</code> <code>256-byte proof</code> <code>~309k gas</code></p>
<p><a href="https://github.com/HarshDubey23/saakh/blob/main/media/saakh-tour.mp4"><b>97-second tour</b></a> · <a href="https://github.com/HarshDubey23/saakh">Code</a></p>
</td>
<td width="50%" valign="top">
<a href="https://harshdubey23.github.io/RepoTale/"><img src="./assets/shots/repotale.jpg" alt="RepoTale drawing the architecture of a real repository from its import graph, with narration."></a>
<h3>RepoTale</h3>
<p>Understand any codebase and <b>trust what you are told</b>. Architecture from the real import graph, a reading order, pull-request impact, and an MCP server so coding agents ask <i>"what breaks if I change this?"</i> instead of grepping. Every claim points at a file and line.</p>
<p><code>MCP server</code> <code>npm</code> <code>narrated films</code></p>
<p><a href="https://harshdubey23.github.io/RepoTale/"><b>Live site</b></a> · <a href="https://github.com/HarshDubey23/RepoTale">Code</a> · <a href="https://www.npmjs.com/package/@theharshdubey/reporeel">npm</a></p>
</td>
</tr>
</table>

<details>
<summary><b>More projects</b></summary>
<br>

| Project | What it is | Links |
| --- | --- | --- |
| **Fraud scoring API** | XGBoost on a leakage-safe temporal split: PR-AUC 0.793 on unseen future transactions, and an honest note that it doesn't beat logistic regression | [Live API](https://fraud-scoring-api-jl0v.onrender.com/docs) · [Code](https://github.com/HarshDubey23/Credit-Card-Fraud-Detection) |
| **RAG + LLM-as-judge** | Hybrid BM25 + dense retrieval on LanceDB, and a judge pipeline checked for position and self-preference bias; 991 judge calls for $0 | [Code](https://github.com/HarshDubey23/genai-rag-llm-judge) |
| **abhed-mcp** | Zero-dependency MCP server that puts any agent's tool calls behind Abhed's gate | [Code](https://github.com/HarshDubey23/abhed-mcp) |
| **RAG pipeline** | Medical document RAG with hybrid search, reranking and page-level citations | [Code](https://github.com/HarshDubey23/Rag_Pipeline) |
| **ExpenseTracker** | React 19 + Express 5 + MongoDB finance tracker with JWT auth, bcrypt, Helmet and user-scoped CRUD | [Code](https://github.com/HarshDubey23/expensetracker) |
| **DarshanEase** | React + Express + MongoDB temple booking platform with user, organiser and admin flows | [Code](https://github.com/HarshDubey23/DarshanEase) |
| **NLP labs** | Self-attention, tokenisation and transformer fine-tuning from scratch | [Code](https://github.com/HarshDubey23/nlp_labs) |
| **Deep learning essentials** | CNNs, RNNs, backprop and optimisers implemented in PyTorch | [Code](https://github.com/HarshDubey23/Deep_Learning_Essential) |

</details>

## Numbers, with the caveat next to them

| Number | What it measures | Caveat |
| ---: | --- | --- |
| **0 / 240** | attacks that moved money through SELLABLE, vs 13% with a standard pay tool | three open-weight models, 864 calls, 95% CI 0–2% |
| **622** | passing automated tests in SELLABLE (invariants, security, chaos, concurrency) | concurrency is still single-node SQLite |
| **1 / 47** | attacks that got through Abhed without a human (24/26 blocked on the SDK path, 0/18 false blocks) | stand-in model; the no-code gateway relies on human holds for 10 of 21 |
| **45% vs 73%** | decisive reasoning steps vs human-labelled errors a verifier finds | ChokeBench v1, 230 failed traces, exploratory |
| **0 / 4,500** | held-out people whose Saakh credit tier changes when the model is compiled into the circuit | data is UCI Taiwan 2005; single-party trusted setup |
| **27 KB** | ProctorIQ's attention model, running in the browser | 99.2% on 30 acted clips from one webcam |
| **0.793** | fraud PR-AUC on a temporal test split | not better than logistic regression |

## Toolbox

<p>
  <img src="https://skillicons.dev/icons?i=ts,js,react,nextjs,tailwind,nodejs,express,py,fastapi,postgres,supabase,mongodb,sqlite,docker,githubactions,azure,aws,linux,pytorch,sklearn&perline=10" alt="TypeScript, JavaScript, React, Next.js, Tailwind, Node.js, Express, Python, FastAPI, PostgreSQL, Supabase, MongoDB, SQLite, Docker, GitHub Actions, Azure, AWS, Linux, PyTorch, scikit-learn">
</p>

**Frontend:** Next.js · React · TypeScript · Tailwind · MapLibre / deck.gl · ONNX Runtime Web  
**Backend:** FastAPI · Express · REST · JWT auth · PostgreSQL / PostGIS · Supabase · MongoDB  
**Deploy:** Docker · Caddy · Azure VM · Render · GitHub Actions · Playwright end-to-end tests  
**Guardrails & agents:** MCP servers · tool calling · guardrails · prompt-injection defence · human-in-the-loop approval · OpenAI / Gemini / Groq APIs  
**Zero-knowledge:** Circom · Groth16 · snarkjs · Solidity · EdDSA-Poseidon  
**ML:** PyTorch · XGBoost · ONNX · MediaPipe · process reward models · calibration · bootstrap CIs · adversarial red-teaming

## Recognition

- 🥇 **Winner**, CodeX 3.0 Hack Arena, with Abhed (team of five)
- 🥇 **Winner**, Smart India Hackathon, college round (2x) · **Winner**, Innotech (department)
- 📚 Research repo listed on the XERJ Corpus Hub
- 💳 Built SELLABLE for the **Razorpay AI Buildathon** · ☁️ **AWS Certified Cloud Practitioner**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HarshDubey23/HarshDubey23/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/HarshDubey23/HarshDubey23/output/snake-light.svg" width="100%" alt="My contribution graph for the last year, eaten by a snake.">
</picture>

<p align="center"><b>Need someone to test or build your agent guardrails?</b> <a href="mailto:harshimp123455@gmail.com">harshimp123455@gmail.com</a> · <a href="https://www.linkedin.com/in/harsh-dubey-224b08328">LinkedIn</a> · <a href="https://iamharshdubey.vercel.app">Portfolio</a> · <a href="https://iamharshdubey.vercel.app/resume.pdf">Resume</a></p>
