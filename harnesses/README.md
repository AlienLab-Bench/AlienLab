# Native CLI harnesses

Install the OpenAI CLI (`@openai/codex` **0.175.0**) or Claude Code **2.1.337** separately. The Linux bridge also needs bubblewrap, socat and zstd. The OpenAI CLI uses the global npm package layout and Node.js. For a custom installation, set `ALIENLAB_CODEX_VENDOR` to the directory containing `bin/codex` and `codex-path`, or set `ALIENLAB_CLAUDE_BIN` to the standalone Claude executable.

From the repository root, configure the relevant model and key file in a private copy of `providers.example.json`. The OpenAI CLI uses the official OpenAI Responses API. Claude Code uses the official Anthropic Messages API.

```sh
printf 'bio-catalase 1-Law\n' > demo.txt
python harnesses/run_harness.py --run openai --harness codex --model gpt-6.2-sol \
    --provider-config ../providers.json --instances demo.txt --gpus 0
python harnesses/run_harness.py --run claude --harness claude --model claude-opus-5-5 \
    --provider-config ../providers.json --instances demo.txt --gpus 0
```

The CLI has a private filesystem and network namespace. Only the API and lab sockets cross the boundary. The MCP tools expose `execute` and `view_image`. The bridge enforces a step budget and allows one lab tool call per step. The lab server enforces experiment and image budgets. Submitted programs run separately from the CLI and cannot read lab source files.
