# Harsh Dubey

**AI and ML engineer. I build safety checks for AI agents and study where language models go wrong.**

Third-year B.Tech in AI and ML at KIET, class of 2028. Based in Delhi NCR, India, and open to paid remote work.

[Portfolio](https://iamharshdubey.onrender.com/) · [Résumé](https://iamharshdubey.onrender.com/resume.pdf) · [LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328/) · [Hugging Face](https://huggingface.co/Harsharhs) · [Email](mailto:harshimp123455@gmail.com)

## Open source

<!-- merges:start -->
**36 pull requests merged** into 7 projects I don’t own. Most are in [Mesa](https://github.com/mesa/mesa) and [PyGraphistry](https://github.com/graphistry/pygraphistry).
<!-- merges:end -->

<!-- logos:start -->
<p>
<a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Amesa" title="Mesa · 16 merged PRs"><img src="./assets/merged-mesa.svg" width="84" alt="Mesa · 16 merged PRs"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Agraphistry" title="Graphistry · 12 merged PRs"><img src="./assets/merged-graphistry.svg" width="84" alt="Graphistry · 12 merged PRs"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Aopenvinotoolkit" title="OpenVINO · 1 merged PR"><img src="./assets/merged-openvinotoolkit.svg" width="84" alt="OpenVINO · 1 merged PR"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Ametabrainz" title="MetaBrainz · 4 merged PRs"><img src="./assets/merged-metabrainz.svg" width="84" alt="MetaBrainz · 4 merged PRs"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Aup-for-grabs" title="Up For Grabs · 1 merged PR"><img src="./assets/merged-up-for-grabs.svg" width="84" alt="Up For Grabs · 1 merged PR"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3AChain-Love" title="Chain Love · 1 merged PR"><img src="./assets/merged-chain-love.svg" width="84" alt="Chain Love · 1 merged PR"></a>
</p>
<!-- logos:end -->

- [Mesa #4771](https://github.com/mesa/mesa/pull/4771): reading a value halfway through a batch could leave it stuck there. Now the cache clears as soon as an input changes.
- [PyGraphistry #2619](https://github.com/graphistry/pygraphistry/pull/2619): two edges connected the same nodes. Only one passed the filter, but both showed up. Now each edge has to pass.
- [OpenVINO Tokenizers #884](https://github.com/openvinotoolkit/openvino_tokenizers/pull/884): decoding could quietly remove a space before a backslash in code or LaTeX. I narrowed the punctuation rule.
- OpenAI Agents SDK: I traced a socket leak to a second `cancel()` interrupting cleanup and tested a fix locally. [My diagnosis](https://github.com/openai/openai-agents-python/issues/6624#issuecomment-7590015382), [the maintainer’s reply](https://github.com/openai/openai-agents-python/issues/6624#issuecomment-7603142005).

## Projects

<table>
<tr>
<td width="50%">
<a href="https://iamharshdubey.onrender.com/work/sellable/"><img src="./assets/projects/sellable.jpg" width="100%" alt="SELLABLE: Spending rules an AI agent can’t talk its way past"></a><br>
<b>SELLABLE</b>: Spending rules an AI agent can’t talk its way past.<br>
<a href="https://iamharshdubey.onrender.com/work/sellable/">Story</a> · <a href="https://github.com/HarshDubey23/SELLABLE">Code</a> · <a href="https://sellable-mcp.vercel.app/#studio">Demo</a>
</td>
<td width="50%">
<a href="https://iamharshdubey.onrender.com/work/abhed/"><img src="./assets/projects/abhed.jpg" width="100%" alt="Abhed: Every action an agent takes passes one gate"></a><br>
<b>Abhed</b>: Every action an agent takes passes one gate.<br>
<a href="https://iamharshdubey.onrender.com/work/abhed/">Story</a> · <a href="https://github.com/HarshDubey23/abhed">Code</a> · <a href="https://github.com/HarshDubey23/abhed/blob/main/docs/video/abhed-demo.mp4">Video</a>
</td>
</tr>
<tr>
<td width="50%">
<a href="https://iamharshdubey.onrender.com/work/strataiq/"><img src="./assets/projects/strataiq.jpg" width="100%" alt="StrataIQ: Test a shop’s location before signing the lease"></a><br>
<b>StrataIQ</b>: Test a shop’s location before signing the lease.<br>
<a href="https://iamharshdubey.onrender.com/work/strataiq/">Story</a> · <a href="https://github.com/HarshDubey23/StrataIQ">Code</a> · <a href="https://strataiq-app.centralindia.cloudapp.azure.com/">Demo</a>
</td>
<td width="50%">
<a href="https://iamharshdubey.onrender.com/work/repotale/"><img src="./assets/projects/repotale.jpg" width="100%" alt="RepoTale: Understand a codebase you didn’t write"></a><br>
<b>RepoTale</b>: Understand a codebase you didn’t write.<br>
<a href="https://iamharshdubey.onrender.com/work/repotale/">Story</a> · <a href="https://github.com/HarshDubey23/RepoTale">Code</a> · <a href="https://harshdubey23.github.io/RepoTale/#demo">Demo</a>
</td>
</tr>
<tr>
<td width="50%">
<a href="https://iamharshdubey.onrender.com/work/keyfall/"><img src="./assets/projects/keyfall.jpg" width="100%" alt="Keyfall: What you lose when Google locks you out"></a><br>
<b>Keyfall</b>: What you lose when Google locks you out.<br>
<a href="https://iamharshdubey.onrender.com/work/keyfall/">Story</a> · <a href="https://github.com/HarshDubey23/keyfall">Code</a> · <a href="https://harshdubey23.github.io/keyfall/">Demo</a>
</td>
<td width="50%">
<a href="https://iamharshdubey.onrender.com/work/proctoriq/"><img src="./assets/projects/proctoriq.jpg" width="100%" alt="ProctorIQ: Exam monitoring that keeps your video at home"></a><br>
<b>ProctorIQ</b>: Exam monitoring that keeps your video at home.<br>
<a href="https://iamharshdubey.onrender.com/work/proctoriq/">Story</a> · <a href="https://github.com/HarshDubey23/ProctorIQ">Code</a> · <a href="https://proctoriq-exam.onrender.com/">Demo</a>
</td>
</tr>
</table>

In [240 simulated attacks per setup](https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md), agents broke the payment rules 32 times with direct payment access and 0 times with SELLABLE.

All ten projects have a page on [my site](https://iamharshdubey.onrender.com/). The full list of repositories is in [PORTFOLIO.md](./PORTFOLIO.md).

## Research

<a href="https://iamharshdubey.onrender.com/work/research/"><img src="./assets/projects/research.jpg" width="100%" alt="Chokepoints: the first mistake is often not where an AI fails"></a>

A model can make a mistake and still get the answer right. I study how far back you need to rewind before it has a good chance of getting back on track, using 469 wrong solutions by four language models.

[Paper](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf) · [ChokeBench dataset](https://huggingface.co/datasets/Harsharhs/ChokeBench) · [Try it in your browser](https://huggingface.co/spaces/Harsharhs/choke) · [Experiments](https://github.com/HarshDubey23/early-failure-detection-cot/tree/main/research/prefix-recoverability)
