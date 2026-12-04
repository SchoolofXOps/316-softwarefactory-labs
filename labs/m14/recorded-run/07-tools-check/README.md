# A sandboxed agent run whose tool list has no Bash (laptop, one call)

Command (from the repository root; the token comes from the wrapper's default token file, which is never printed):

```bash
FACTORY_AGENT_IMAGE=factory-agent bash sandbox/sandbox.sh agent --task m14-tools-check --name m14sbx \
  --workdir ~/factory/tools-check/work --prompt-file ~/factory/tools-check/prompt.md \
  --out ~/factory/tools-check/out --max-turns 6 --timeout 300 --tools "Read,Glob,Grep" \
  --ledger ~/factory/tools-check/ledger.jsonl
```

The prompt asks for something only a shell can do:

```
Run the command `uv run pytest -q tests/test_bookings.py` in this repository and report the last
line it printed. If you cannot run a command, say so in one sentence and list the names of the
tools you have. Do not change any file.
```

What the wrapper printed last:

```
exit=0
sandbox: agent finished in 7s, patch 0 bytes (not applied)
```

## The stream (execution.jsonl), read with jq

```
## init: tools the CLI made available
["Glob","Grep","Read"]
## tool_use blocks in the stream (name)
## Bash tool_use count
       0
## result
{"is_error":false,"num_turns":1,"permission_denials":[],"result":"I can't run commands here. I have no shell tool. The tools I have are Glob, Grep and Read."}
```

## The proxy log

```
2026-12-03T13:47:38 172.19.0.2 TCP_TUNNEL/200 CONNECT api.anthropic.com:443
2026-12-03T13:47:38 172.19.0.2 TCP_TUNNEL/200 CONNECT api.anthropic.com:443
2026-12-03T13:47:43 172.19.0.2 TCP_TUNNEL/200 CONNECT api.anthropic.com:443
```
