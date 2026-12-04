# The retro on GitHub Actions: a tool list with no Bash

The merge of #141 was the 13th merged pull request since the last retro (the throttle is one in ten), so the retro workflow ran one model call on its own. Its tool list is `Read,Edit,Glob,Grep`; the sandbox wrapper passes `--tools Read,Edit,Glob,Grep` next to `--allowedTools`. In Module 12 the same workflow, before the wrapper passed `--tools`, made three Bash calls.

```
47123547160 retro after efb283f4696a0105a122646a3f79f63ab1b1d2b2 push success 2026-12-03T14:09:51Z -> 2026-12-03T14:11:57Z
  gate: success
  build: success
  publish: skipped
```

The gate's decision (job log):

```
{"go": true, "since": [115, 116, 117, 119, 123, 126, 127, 128, 129, 130, 132, 135, 141], "read": [119, 123, 126, 127, 128, 129, 130, 132, 135, 141], "reason": "13 merged pull requests since the last retro (every 10)"}
```

The wrapper's command line in the build job (job log):

```
  --max-turns "$MAX_TURNS" --timeout "$AGENT_TIMEOUT" --tools "$AGENT_TOOLS" \
  AGENT_TOOLS: Read,Edit,Glob,Grep
```

## Telemetry from the retro-run artifact

```
{"llm_requests":3,"tool_calls":3,"tool_calls_by_name":{"Read":1,"Glob":1,"Grep":1},"tool_errors":0}
```

## The result (exec-0.json in the artifact)

```
{"num_turns":4,"is_error":false,"permission_denials":[]}
outcome: no_change
```

## Egress

```
2026-12-03T14:11:36 172.18.0.3 TCP_TUNNEL/200 CONNECT api.anthropic.com:443
2026-12-03T14:11:36 172.18.0.3 TCP_TUNNEL/200 CONNECT api.anthropic.com:443
2026-12-03T14:11:48 172.18.0.3 TCP_TUNNEL/200 CONNECT api.anthropic.com:443
```

What this shows and what it does not: no Bash call and no refused call in the whole run. The artifact keeps a summary of the stream, not its first `init` line, so it does not list the tools the CLI made available. The laptop run in `README.md` here does: that list is `Glob`, `Grep`, `Read`.
