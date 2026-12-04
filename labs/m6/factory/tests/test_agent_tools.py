"""Every agent step in a workflow has only the tools its list names.

--allowedTools only auto-approves: a tool left out of it still exists. --tools decides which tools
exist. Skill stays so that the repository's skills can load. From Module 9 the implementer and the
rework agent start through sandbox/sandbox.sh, which has its own test, and nothing is left here.
"""

import re
from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parents[2] / ".github" / "workflows"


def test_each_agent_step_with_a_tool_list_also_limits_which_tools_exist():
    for name in ("implementer.yml", "rework.yml"):
        path = WORKFLOWS / name
        if not path.exists():
            continue
        text = path.read_text()
        pairs = re.findall(r'--allowedTools "([^"]*)" --tools "([^"]*)"', text)
        assert len(pairs) == len(re.findall(r"uses: anthropics/claude-code-action@", text)), name
        for allowed, tools in pairs:
            names = list(dict.fromkeys(re.sub(r"\([^)]*\)", "", allowed).split(",")))
            assert tools.split(",") == [*names, "Skill"], name
