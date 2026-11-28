# Deep dive working files: the same pipeline two other ways

Nothing here runs an agent. Each folder holds what could be built and checked without a new account or a paid service, and the output of that check.

## `gh-aw/`: GitHub Agentic Workflows

- Install: `gh extension install github/gh-aw` (version 1.2.2 was the newest stable release; later ones are marked pre-release).
- `implementer-aw.md` is the pipeline's shape as an agentic workflow: a trigger on the `factory:build` label, an agent with read-only repository permissions, and two **safe outputs** (`create-pull-request` as a draft, `add-comment`). `gh aw compile` turns it into a standard workflow file.
- `compile-output.txt` is what the compiler printed.
- What the compiled workflow looks like:

| Job | Permissions | What it does |
|---|---|---|
| `pre_activation`, `activation` | `issues: write` on activation | role and label checks; the trigger |
| `agent` | `contents`, `issues`, `pull-requests`: read only | the agent runs in a firewall sandbox; it cannot write to GitHub |
| `detection` | `contents: read` | a second model call that scans the agent's proposed output before anything is applied |
| `safe_outputs` | `contents`, `issues`, `pull-requests`: write | the only job that writes: it applies the pull request and the comment the agent asked for, after validation |
| `conclusion` | write | reports the result |

  The pull-request safe output carries a list of protected files (dependency manifests, lock files, `AGENTS.md`, `CLAUDE.md`, `README.md`) whose changes need review, and a size limit on the patch.
- **What stopped it at compile:** the `claude` engine needs an `ANTHROPIC_API_KEY` (or Anthropic workload identity); the documentation says "Subscription OAuth tokens are unsupported". The course's subscription token cannot run it, so no agent was run through it. The compiler also warned that this secret is new and needs an explicit approval.
- `timeout-minutes` in the front matter limited the agent step; the `agent` job kept its own 60-minute limit.

## `fabro/`: Fabro

- Source: `github.com/fabro-sh/fabro`, MIT licence, repository active in the week this was written. The newest tagged release is 0.254.0 (June); nightly builds are published every few days, so the stable line moves slowly.
- `implementer.fabro` is the same plan, build, test, review pipeline as a Graphviz graph: a plan stage, a human approval node (`hexagon`), a build stage, a command node that runs the checks, a repair stage limited by `max_visits="2"`, a review stage and a hand-to-a-person node.
- `validate-output.txt`: `fabro validate` accepts the graph. The first draft was rejected because two nodes had only conditional edges; each now has an unconditional fallback.
- `preflight-output.txt`: `fabro preflight` and `fabro run --dry-run` both stopped with the same message: they need a Fabro server and a settings file, created by `fabro install` (a terminal wizard that sets up model providers, certificates and GitHub) or `fabro server start` (a browser wizard). That is setup with credentials for a model provider, so no run was made. What a learner would need: the binary, that setup, a model provider key, and for cloud sandboxes a Daytona account. The documentation also lists a `local` sandbox provider, which was not tried.
