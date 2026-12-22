<h1 align="center"><a href="https://alienlab-bench.github.io/"><img src="docs/assets/favicon.svg" alt="" height="44" align="top"></a>&nbsp;AlienLab</h1>

<p align="center">
  <a href="https://arxiv.org/abs/2612.37602"><img src="https://img.shields.io/badge/arXiv-2612.37602-b31b1b?logo=arxiv" alt="Paper · arXiv 2612.37602"></a>
  <a href="https://alienlab-bench.github.io/"><img src="https://img.shields.io/badge/Homepage-AlienLab-0f141a" alt="Homepage · AlienLab"></a>
  <a href="https://huggingface.co/datasets/AlienLab-Bench/AlienLab"><img src="https://img.shields.io/badge/Dataset-Hugging%20Face-12697a?logo=huggingface" alt="Dataset · Hugging Face"></a>
  <a href="https://huggingface.co/datasets/AlienLab-Bench/AlienLab-Trajectories"><img src="https://img.shields.io/badge/Model%20outputs-Hugging%20Face-a84423?logo=huggingface" alt="Model outputs · Hugging Face"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-495975" alt="License · MIT"></a>
</p>

<p align="center"><b>Can an AI agent discover a new law by experimenting?</b></p>

<p align="center">AlienLab tests scientific discovery in 116 ray-traced 3D laboratories across physics, chemistry, biology and earth science. In each of 348 instances, one to three alien laws replace real-world laws. Agents run Python programs to operate the instruments and read the outcomes from images.<br>
<a href="https://alienlab-bench.github.io/#leaderboard">Leaderboard</a> · <a href="https://huggingface.co/datasets/AlienLab-Bench/AlienLab">Laboratories</a> · <a href="https://huggingface.co/datasets/AlienLab-Bench/AlienLab-Trajectories">Agent trajectories</a></p>

<p align="center">
  <a href="https://alienlab-bench.github.io/"><img src="docs/assets/labs/phys-convex-lens_bench.webp" alt="Convex lens and screen on an optical bench" width="32%"></a>
  <a href="https://alienlab-bench.github.io/"><img src="docs/assets/labs/bio-leaf-photosynthesis-conditions_bench.webp" alt="Potted plant and iodine test for starch in leaves" width="32%"></a>
  <a href="https://alienlab-bench.github.io/"><img src="docs/assets/labs/earth-rotating-tank_bench.webp" alt="Three rotating tanks for studying thermal wind" width="32%"></a>
</p>
<p align="center">
  <a href="https://alienlab-bench.github.io/"><img src="docs/assets/labs/chem-solubility-crystals_bench.webp" alt="Cooling crystallization apparatus and microscope" width="32%"></a>
  <a href="https://alienlab-bench.github.io/"><img src="docs/assets/labs/phys-pendulum_bench.webp" alt="Simple pendulum and timing display" width="32%"></a>
  <a href="https://alienlab-bench.github.io/"><img src="docs/assets/labs/bio-fast-plant-selection_bench.webp" alt="Seed trays and growth chamber for Fast Plants" width="32%"></a>
</p>

<p align="center">Physics · Chemistry · Biology · Earth science</p>

## News

- 2026-12-22: code, laboratories and agent trajectories released

## Overview

The agent starts with an investigation brief and decides what to vary and measure. In the work–energy lab below, it changes a cart’s mass and speed, then reads the gauges to see how much momentum survives impact. It submits quantitative hypotheses with the experiments and images that support them, and the evaluator checks the predictions on held-out tests.

<p align="center"><img src="docs/assets/teaser.png" alt="In the work–energy lab, the agent finds that the cart and ruler keep 80% of the cart’s momentum at impact. Its hypothesis predicts a speed of 0.84 m/s in a held-out test." width="100%"></p>

## Quick start

The server tracks experiment and image budgets. The harness tracks rounds and runs each program in a fresh process with a shared working directory.

### Install

Use Linux, Python 3.11, bubblewrap with user namespaces enabled, and an NVIDIA GPU with Vulkan ray tracing support. Install a Vulkan loader and the NVIDIA Vulkan driver, Cairo development headers, pkg-config, a C compiler and DejaVu fonts. SAPIEN is included in the Python requirements. Use a separate environment for the judge.

Both the [laboratories](https://huggingface.co/datasets/AlienLab-Bench/AlienLab) and [agent trajectories](https://huggingface.co/datasets/AlienLab-Bench/AlienLab-Trajectories) are gated on Hugging Face. Each user enters their name and affiliation and agrees to the terms on each dataset page. **Access is approved automatically as soon as you submit the form.** Download the laboratories to `../data` and the trajectories to `../outputs`. The terms prohibit training on either download.

Run commands from the repository root and link the labs into the repository.

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
ln -s ../data/labs labs
```

To run the offline tests, install pytest and run `python -m pytest -q`. The API fixtures use mocks and a local test server.

### Serve one lab

```sh
mkdir -p demo/work demo/log
cp alienlab/alienlab_client.py demo/work/
python -m alienlab.serve labs/biology/bio-catalase --example 1 \
    --workdir demo/work --log-dir demo/log
```

When the server prints `Ready`, run the following in a second terminal with the same environment active.

```sh
cd demo/work
python -c 'from alienlab_client import lab; print(lab.brief()); print(lab.help())'
```

The client connects to a Unix socket in the working directory. Stop the server with Ctrl-C when finished.

### Run one attempt

The harness starts its own server. Use a new output directory. Configure the model ID available through the provider's official API and put its key in a private file outside the repository.

```sh
python -m alienlab.agent labs/biology/bio-catalase --example 1 \
    --backend responses --model gpt-6.2-sol --effort xhigh --key-file ../openai.key \
    --out runs/demo/attempts/gpt-6.2-sol/bio-catalase-1law
```

`providers.example.json` shows OpenAI Responses, Anthropic Messages, the Google Gemini API, OpenAI-compatible Chat Completions and local vLLM. The single-attempt command accepts `--base-url` or `ALIENLAB_BASE_URL`. Use the provider's official API URL for hosted models. For a batch, copy the example to a private file, set its key file paths and model IDs, then use the full dataset index.

```sh
python eval/run_eval.py --run batch --instances ../data/instances.jsonl \
    --provider-config ../providers.json --model gpt-6.2-sol --gpus 0 --concurrency 1
```

### Serve the judge and score

Use a vLLM installation that supports the Qwen4 multimodal model and reasoning parser. In the judge environment, serve the model on a machine with sufficient GPU memory. Adjust tensor parallelism to the available GPUs.

```sh
vllm serve Qwen/Qwen4-35B-A3B --dtype bfloat16 --tensor-parallel-size 2 \
    --max-model-len auto --max-num-seqs 16 --enable-prefix-caching \
    --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 \
    --limit-mm-per-prompt '{"image":800,"video":0}'
```

In the AlienLab environment, set `ALIENLAB_JUDGE_BASE_URL` to the server's Chat Completions API root ending in `/v1`. Set `ALIENLAB_JUDGE_API_KEY` to the server credential or a nonempty placeholder for unauthenticated local vLLM.

Score the demo with the default `qwen4` profile. Use a fresh score directory so the scorer cannot reuse results from an earlier configuration.

```sh
python eval/score.py demo --judge-profile qwen4 --j31 --scores-dir scores-j31
python eval/summarize.py demo --scores-dir scores-j31
```

`--j31` runs all three stages with prompt variant P1. The scorer tests submitted expressions and judges the records as follows.

| Stage | Profile and reasoning effort | Decision |
| --- | --- | --- |
| J2 grounding | `qwen4` (high) for text and overflow image readings, `qwen4-xhigh` (xhigh) for the image verdict | One text judgment, one reading per additional batch beyond the first 16 images, and one image verdict. |
| J3 extra claims | `qwen4-xhigh` (xhigh) | A candidate record is flagged if at least one of three votes marks it false or unsupported. |
| J3.1 final review (revision 2) | `qwen4-xhigh` (xhigh) | A flagged record counts as an extra claim if at least two of three votes uphold a charge. Cleared records stay clear. The review also checks stock comparisons. |

Both profiles in `alienlab/judges.json` use Qwen4-35B-A3B with thinking enabled, temperature 1.0, top-p 0.95, top-k 20, min-p 0, presence penalty 0, repetition penalty 1, a limit of 81,920 output tokens and JSON object responses.

### Reproduce the reported metrics

With the model outputs in `../outputs`, compute the table directly from saved scores. No GPU or API access is needed.

```sh
python scripts/table_from_scores.py ../outputs/traces > table.csv
```

Each column is a percentage rounded to one decimal place. The first seven columns group Complete by subject and number of laws. Overall PredAcc, Coverage and Grounded average instance scores, treating absent values as zero. False Claim and Complete are the percentages of instances with `any_extra` and `complete`. An empty group displays `--`.

### Replay and native CLIs

```sh
python scripts/replay.py ../outputs/traces/gpt-6.2-sol/bio-disk-diffusion-1law \
    --labs ../data/labs --gpu 0 --out demo/replay
```

Replay executes saved programs in the harness sandbox and compares the ordered lab events, including measurements. Viewing an image is a harness action and does not call the lab. The optional `--original-pngs` argument checks lossless originals against newly rendered PNGs. Released WebP images are compressed.

See [harnesses](harnesses/README.md) for the native OpenAI and Anthropic CLIs.

## License

The code is available under the [MIT License](LICENSE).

The laboratories and agent trajectories are licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Use them only for noncommercial model evaluation and research on agent behaviour. The [laboratory terms](https://huggingface.co/datasets/AlienLab-Bench/AlienLab/blob/main/TERMS.md) and [trajectory terms](https://huggingface.co/datasets/AlienLab-Bench/AlienLab-Trajectories/blob/main/TERMS.md) prohibit training, fine-tuning, distillation and inclusion in training corpora.

## Citation

```bibtex
@article{feng2026alienlab,
  title={AlienLab: Discovering Counterfactual Scientific Laws through Visually Grounded Experimentation},
  author={Feng, Wangyu and Chen, Ziyu and Yang, Zheyuan and Qu, Caiyu and Ou, Justice and Cohan, Arman and Zhao, Yilun},
  journal={arXiv preprint arXiv:2612.37602},
  year={2026}
}
```

## Acknowledgements

See [asset credits](alienlab/assets/ASSETS.md) for the creators and licenses of third-party materials.
