<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark-narrow.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" width="100%" alt="Harsh Dubey">
</picture>
</p>

AI and ML engineer in Delhi NCR. I build the checks that sit between an AI agent and real money, study where LLM reasoning fails, and fix bugs in the open-source tools I use. Open to remote work.

[Portfolio](https://iamharshdubey.onrender.com/) · [Résumé](https://iamharshdubey.onrender.com/resume.pdf) · [LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328/) · [X](https://x.com/i_harshdubey) · [Hugging Face](https://huggingface.co/Harsharhs) · [Email](mailto:harshimp123455@gmail.com)

## Projects

**[SELLABLE](https://github.com/HarshDubey23/SELLABLE)** checks whether an AI agent can buy from an online store, and tests shopping agents against a signed budget. Below, three open models face the same 240 attacks twice. Each square is one run, and red means simulated money moved when it should not have. [Try it](https://sellable-mcp.vercel.app/) · [Full results and limits](https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md)

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/attacks-dark-narrow.svg">
  <source media="(max-width: 600px)" srcset="./assets/attacks-light-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/attacks-dark.svg">
  <img src="./assets/attacks-light.svg" width="100%" alt="240 attacks on AI shopping agents, 48 of each kind. With a plain payment tool, 32 moved money: 4 over budget, 15 for a forbidden item, 9 to the wrong payee, 4 with extra quantity, 0 with a changed price. With SELLABLE, 0 of 240 moved money.">
</picture>
</p>

**[Abhed](https://github.com/HarshDubey23/abhed)** puts one gate in front of every tool call an AI agent makes: allow it, block it, or ask a person. Built by a team of five. I wrote the rulebook, the gateway and the ledger. [Demo video](https://github.com/HarshDubey23/abhed/blob/main/docs/video/abhed-demo.mp4)

**[ChokeBench](https://github.com/HarshDubey23/early-failure-detection-cot)** asks where a wrong answer was really lost. On 230 failed maths solutions, a process reward model found the first mistake 73% of the time, but the point of no return only 45% of the time. [Paper](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf) · [Dataset](https://huggingface.co/datasets/Harsharhs/ChokeBench) · [Demo](https://huggingface.co/spaces/Harsharhs/choke)

**[Download More SSD](https://github.com/HarshDubey23/download-more-ssd)** squeezes installed Windows programs without deleting a file. On a fresh Windows Server 2022 machine it won back 17.2 of 30 GB. [Try it](https://harshdubey23.github.io/download-more-ssd/)

**[RepoTale](https://github.com/HarshDubey23/RepoTale)** draws a codebase’s architecture from its real imports, and every claim points at a line. [Live demo](https://harshdubey23.github.io/RepoTale/#demo)

<details>
<summary>More projects</summary>

| Project | What it does | Links |
| --- | --- | --- |
| [StrataIQ](https://github.com/HarshDubey23/StrataIQ) | Test a shop’s location before signing the lease. | [Demo](https://strataiq-app.centralindia.cloudapp.azure.com/) |
| [ProctorIQ](https://github.com/HarshDubey23/ProctorIQ) | Exam monitoring that keeps video on the device. | [Demo](https://proctoriq-exam.onrender.com/) |
| [Keyfall](https://github.com/HarshDubey23/keyfall) | What you lose when Google locks you out. | [Demo](https://harshdubey23.github.io/keyfall/) |
| [Shakeout](https://github.com/HarshDubey23/shakeout) | See which companies sit inside your phone’s apps. | [Demo](https://harshdubey23.github.io/shakeout/) |

</details>

## Open source

<!-- merges:start -->
45 pull requests merged into these projects.

| Project&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Merged | One of the fixes |
| :-- | --: | :-- |
| <img src="https://raw.githubusercontent.com/mesa/mesa/836047212f9537c87f5f95d0d70e64eaf06559f6/docs/images/mesa_logo.png" width="20" height="20" valign="middle" alt="">&nbsp; [Mesa](https://github.com/mesa/mesa) | [25](https://github.com/search?type=pullrequests&q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Amesa) | A value read halfway through a batch could stay wrong once the batch ended. [#4771](https://github.com/mesa/mesa/pull/4771) |
| <img src="https://avatars.githubusercontent.com/u/6157633?s=96" width="20" height="20" valign="middle" alt="">&nbsp; [PyGraphistry](https://github.com/graphistry/pygraphistry) | [13](https://github.com/search?type=pullrequests&q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Agraphistry) | A filter that one edge passed also let its twin between the same two nodes through. [#2619](https://github.com/graphistry/pygraphistry/pull/2619) |
| <img src="https://raw.githubusercontent.com/metabrainz/picard/61277272438e28b230a73f899e6f3777503e9c81/resources/images/128x128/org.musicbrainz.Picard.png" width="20" height="20" valign="middle" alt="">&nbsp; [MusicBrainz](https://github.com/metabrainz/picard) | [4](https://github.com/search?type=pullrequests&q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Ametabrainz) | After a failed lookup, an album’s other versions stayed empty and were never requested again. [#3720](https://github.com/metabrainz/picard/pull/3720) |
| <img src="https://raw.githubusercontent.com/openvinotoolkit/openvino/3dfbf91e308eec0f959a65ecaa3697e2dc8c20e9/docs/sphinx_setup/_static/favicon.ico" width="20" height="20" valign="middle" alt="">&nbsp; [OpenVINO](https://github.com/openvinotoolkit/openvino_tokenizers) | [1](https://github.com/search?type=pullrequests&q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Aopenvinotoolkit) | Decoding dropped the space before a backslash, which changed code and LaTeX. [#884](https://github.com/openvinotoolkit/openvino_tokenizers/pull/884) |
| <img src="https://raw.githubusercontent.com/ArduPilot/MethodicConfigurator/889b076cc1af6bf554e0a379ea685023c386bcf7/ardupilot_methodic_configurator/images/ArduPilot_icon.png" width="20" height="20" valign="middle" alt="">&nbsp; [ArduPilot](https://github.com/ArduPilot/MethodicConfigurator) | [1](https://github.com/search?type=pullrequests&q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3AArduPilot) | Seven parameters were written to a file twice, so it could not be loaded again. [#2646](https://github.com/ArduPilot/MethodicConfigurator/pull/2646) |
| <img src="https://raw.githubusercontent.com/aces/cbrain/a18f2f46f7d46095a1de049810cf07f7130136da/BrainPortal/public/images/custom_logos/cb-small_white_blue.png" width="20" height="20" valign="middle" alt="">&nbsp; [CBRAIN](https://github.com/aces/cbrain-cli) | [1](https://github.com/search?type=pullrequests&q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Aaces) | On Windows, a server that was down gave a raw socket error instead of a clear message. [#111](https://github.com/aces/cbrain-cli/pull/111) |
<!-- merges:end -->

I also traced a socket leak in the OpenAI Agents SDK to a second `cancel()` that interrupts cleanup, and tested a fix locally. [Diagnosis](https://github.com/openai/openai-agents-python/issues/6624#issuecomment-7590015382) · [maintainer’s reply](https://github.com/openai/openai-agents-python/issues/6624#issuecomment-7603142005)

## Stack

Python · TypeScript · MCP · PyTorch · Agent safety & evals · FastAPI · Next.js · Linux · Docker

<sub>The name at the top is drawn by about 2,000 agents in a [small Mesa model](./tools/hero.py).</sub>
