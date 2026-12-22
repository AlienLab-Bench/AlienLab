"""Build a fresh bwrap namespace and the native command for one external harness."""
import json
import os
from pathlib import Path
import shutil

ANTHROPIC_MAX_TOKENS = 64000

API = "http://127.0.0.1:8111"
MCP = {"command": "/usr/bin/socat", "args": ["STDIO", "UNIX-CONNECT:/bridge/lab.sock"]}


def command(harness, model, effort, task, rounds, private):
    env = {"HOME": "/home/agent", "LANG": "C.UTF-8", "PATH": "/opt/bin:/usr/bin:/bin",
           "USER": "agent", "SHELL": "/bin/bash", "TERM": "dumb"}
    cmd = ["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--clearenv",
           "--ro-bind", "/usr", "/usr", "--dev", "/dev", "--proc", "/proc",
           "--tmpfs", "/tmp", "--dir", "/home/agent", "--dir", "/work", "--chdir", "/work"]
    for name in ("bin", "lib", "lib64", "sbin"):
        path = Path("/") / name
        if path.is_symlink():
            cmd += ["--symlink", os.readlink(path), str(path)]
        elif path.is_dir():
            cmd += ["--ro-bind", str(path), str(path)]
    for sock in ("api.sock", "lab.sock"):
        cmd += ["--ro-bind", str(private / sock), "/bridge/" + sock]

    if harness == "codex":
        vendor = os.environ.get("ALIENLAB_CODEX_VENDOR")
        if not vendor:
            node = Path(shutil.which("node")).resolve()
            package = node.parents[1] / "lib/node_modules/@openai/codex"
            vendor, = package.glob("node_modules/@openai/codex-linux-x64/vendor/*")
        cmd += ["--ro-bind", str(vendor), "/opt/codex", "--dir", "/home/agent/.codex"]
        env.update(CODEX_HOME="/home/agent/.codex", PATH="/opt/codex/bin:/opt/codex/codex-path:" + env["PATH"])
        args = ["codex", "--no-daemon", "exec", "--skip-git-repo-check", "--ephemeral", "--json",
                "--dangerously-bypass-approvals-and-sandbox", "--model", model]
        conf = {"model_reasoning_effort": effort, "web_search": "disabled",
                "mcp_servers.lab.command": MCP["command"], "mcp_servers.lab.args": MCP["args"],
                "mcp_servers.lab.required": True, "mcp_servers.lab.tool_timeout_sec": 180,
                "model_provider": "alienlab", "model_providers.alienlab.name": "AlienLab",
                "model_providers.alienlab.base_url": API + "/v1", "model_providers.alienlab.wire_api": "responses",
                "model_providers.alienlab.requires_openai_auth": False}
        for key, val in conf.items():
            args += ["-c", key + "=" + json.dumps(val)]
        args += [task]
    elif harness == "claude":
        claude = os.environ.get("ALIENLAB_CLAUDE_BIN") or Path(shutil.which("claude")).resolve()
        cmd += ["--ro-bind", str(claude), "/opt/bin/claude"]
        env.update(ANTHROPIC_BASE_URL=API, ANTHROPIC_AUTH_TOKEN="bridge",
                   CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1",
                   ANTHROPIC_DEFAULT_HAIKU_MODEL=model, ANTHROPIC_DEFAULT_SONNET_MODEL=model,
                   ANTHROPIC_DEFAULT_OPUS_MODEL=model, CLAUDE_CODE_SUBAGENT_MODEL=model)
        env["CLAUDE_CODE_MAX_OUTPUT_TOKENS"] = str(ANTHROPIC_MAX_TOKENS)
        args = ["claude", "-p", "--verbose", "--output-format", "stream-json", "--no-session-persistence",
                "--dangerously-skip-permissions", "--model", model, "--effort", effort, "--max-turns", str(rounds),
                "--strict-mcp-config", "--mcp-config", json.dumps({"mcpServers": {"lab": MCP}}), "--", task]
    else:
        raise ValueError(harness)
    for name, value in env.items():
        cmd += ["--setenv", name, value]
    # Loopback is private to this namespace. Only the two individual Unix sockets cross it.
    return cmd + ["--", "/bin/sh", "-c",
                  "socat TCP4-LISTEN:8111,bind=127.0.0.1,reuseaddr,fork UNIX-CONNECT:/bridge/api.sock & "
                  'exec "$@"', "sh", *args]
