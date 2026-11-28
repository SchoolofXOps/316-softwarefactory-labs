# Building an AI Software Factory: labs

Lab materials for **Building an AI Software Factory** (School of DevOps & AI).

- **Course site:** https://schoolofxops.github.io/316-softwarefactory-site/
- Follow the setup pages on the site first. They install the tools and end with the probe in this repository.

## Layout

Keep two clones side by side in one folder:

```text
~/factory/
├── 316-softwarefactory-labs/   # this repository: probe, worksheets, checks, recorded runs (read-only reference)
└── courseflow-factory/         # your own repository, made from the template in the Module 1 lab
```

```bash
mkdir -p ~/factory && cd ~/factory
git clone https://github.com/SchoolofXOps/316-softwarefactory-labs.git
bash 316-softwarefactory-labs/labs/tools/probe.sh
```

Lab commands run from `~/factory/courseflow-factory` unless a step says otherwise. The folder `labs/courseflow-factory/` in this repository is the source of the template your repository is made from. You do not work in it.
