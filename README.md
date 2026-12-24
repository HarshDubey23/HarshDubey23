<img align="left" width="148" src="./assets/upstream-fox.png" alt="A fox in a teal scarf above a Merged upstream sign">

**Hey, I’m Harsh.** I study AI & ML at KIET, class of 2028.

If you give a shopping agent ₹500 for groceries, what stops it from spending ₹700? I built [SELLABLE](https://github.com/HarshDubey23/SELLABLE) to check the cart before the agent can pay.

<!-- merges:start -->
I’ve had **35 PRs merged** across these six projects. Most of my work is in [Mesa](https://github.com/mesa/mesa) and [Graphistry](https://github.com/graphistry/pygraphistry).
<!-- merges:end -->

[Portfolio](https://iamharshdubey.onrender.com/) &nbsp; [Research](#when-can-a-model-still-recover) &nbsp; [LinkedIn](https://www.linkedin.com/in/harsh-dubey-224b08328/) &nbsp; [Résumé](./assets/Harsh_Dubey_Resume.pdf) &nbsp; [Email](mailto:harshimp123455@gmail.com)

<br clear="left">

<!-- logos:start -->
<p>
<a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Amesa" title="Mesa · 16 merged PRs"><img src="./assets/merged-mesa.svg" width="84" alt="Mesa · 16 merged PRs"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Agraphistry" title="Graphistry · 12 merged PRs"><img src="./assets/merged-graphistry.svg" width="84" alt="Graphistry · 12 merged PRs"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Aopenvinotoolkit" title="OpenVINO · 1 merged PR"><img src="./assets/merged-openvinotoolkit.svg" width="84" alt="OpenVINO · 1 merged PR"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Ametabrainz" title="MetaBrainz · 4 merged PRs"><img src="./assets/merged-metabrainz.svg" width="84" alt="MetaBrainz · 4 merged PRs"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3Aup-for-grabs" title="Up For Grabs · 1 merged PR"><img src="./assets/merged-up-for-grabs.svg" width="84" alt="Up For Grabs · 1 merged PR"></a><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apublic%20is%3Apr%20is%3Amerged%20author%3AHarshDubey23%20org%3AChain-Love" title="Chain Love · 1 merged PR"><img src="./assets/merged-chain-love.svg" width="84" alt="Chain Love · 1 merged PR"></a>
</p>
<!-- logos:end -->

<img align="left" src="./assets/agents-sdk.svg" width="44" alt="OpenAI">

**OpenAI Agents SDK** · [My diagnosis](https://github.com/openai/openai-agents-python/issues/6624#issuecomment-7590015382) · [Maintainer’s reply](https://github.com/openai/openai-agents-python/issues/6624#issuecomment-7603142005)  
I traced a socket leak to a second `cancel()` interrupting cleanup and tested a fix locally.

<br clear="left">

<details>
<summary>Three bugs I fixed upstream</summary>

- [Mesa #4771](https://github.com/mesa/mesa/pull/4771) · Reading a value halfway through a batch could leave it stuck there. Now the cache clears as soon as an input changes.
- [Graphistry #2619](https://github.com/graphistry/pygraphistry/pull/2619) · Two edges connected the same nodes. Only one passed the filter, but both showed up. Now each edge has to pass.
- [OpenVINO #884](https://github.com/openvinotoolkit/openvino_tokenizers/pull/884) · Decoding could quietly remove a space before a backslash in code or LaTeX. I narrowed the punctuation rule.

</details>

### A few things I’ve built

<table>
<tr>
<td colspan="2" align="center">
<a href="https://harshdubey23.github.io/keyfall/"><img src="./assets/cards/keyfall.gif" width="100%" alt="Keyfall · Pulling the Google hook out of a wall of keys and watching 39 of 50 fall"></a><br>
<a href="https://github.com/HarshDubey23/keyfall">Keyfall</a> &nbsp;·&nbsp; <a href="https://harshdubey23.github.io/keyfall/">Demo</a>
</td>
</tr>
<tr>
<td width="50%" align="center">
<a href="https://sellable-mcp.vercel.app/#studio"><img src="./assets/cards/sellable.gif" width="100%" alt="SELLABLE · Testing a shopping agent’s spending limits"></a><br>
<a href="https://github.com/HarshDubey23/SELLABLE">SELLABLE</a> &nbsp;·&nbsp; <a href="https://sellable-mcp.vercel.app/#studio">Demo</a>
</td>
<td width="50%" align="center">
<a href="https://abhed.onrender.com/"><img src="./assets/cards/abhed.gif" width="100%" alt="Abhed · Cancelling a simulated refund"></a><br>
<a href="https://github.com/HarshDubey23/abhed">Abhed</a> &nbsp;·&nbsp; <a href="https://abhed.onrender.com/">Demo</a>
</td>
</tr>
<tr>
<td width="50%" align="center">
<a href="https://strataiq-app.centralindia.cloudapp.azure.com/"><img src="./assets/cards/strataiq.gif" width="100%" alt="StrataIQ · Comparing locations for a gym"></a><br>
<a href="https://github.com/HarshDubey23/StrataIQ">StrataIQ</a> &nbsp;·&nbsp; <a href="https://strataiq-app.centralindia.cloudapp.azure.com/">Demo</a>
</td>
<td width="50%" align="center">
<a href="https://harshdubey23.github.io/RepoTale/#demo"><img src="./assets/cards/repotale.gif" width="100%" alt="RepoTale · Mapping imports in a repository"></a><br>
<a href="https://github.com/HarshDubey23/RepoTale">RepoTale</a> &nbsp;·&nbsp; <a href="https://harshdubey23.github.io/RepoTale/#demo">Demo</a>
</td>
</tr>
</table>

In [240 simulated attacks per setup](https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md), agents broke the payment rules 32 times with direct payment access and 0 times with SELLABLE.

### When can a model still recover?

<a href="https://github.com/HarshDubey23/early-failure-detection-cot"><img src="./assets/branching-paths.jpg" width="100%" alt="A fox with a lantern looks down several branching paths through a moonlit valley"></a>

A model can make a mistake and still get the answer right. I’m studying how far back you need to rewind before it has a good chance of getting back on track.

[Read the paper](https://github.com/HarshDubey23/early-failure-detection-cot/blob/main/paper/main.pdf) &nbsp; [ChokeBench](https://huggingface.co/datasets/Harsharhs/ChokeBench) &nbsp; [Experiments](https://github.com/HarshDubey23/early-failure-detection-cot/tree/main/research/prefix-recoverability) &nbsp; [More projects →](./PORTFOLIO.md)
