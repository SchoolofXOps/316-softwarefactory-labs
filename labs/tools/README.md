# labs/tools/

`probe.sh` checks that the tools the course needs are installed and answering.

```bash
bash 316-softwarefactory-labs/labs/tools/probe.sh            # git, gh, docker, claude, uv
bash 316-softwarefactory-labs/labs/tools/probe.sh --cluster  # also kind and kubectl, for Modules 10 and 11
```

Run it from `~/factory`, next to your clones. Exit code 0 means every required tool answered.
The setup pages on the course site show the expected output.
