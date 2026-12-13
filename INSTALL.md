# Installation

KISS is distributed as plain Agent Skills directories.

1. Clone or download this repository at a reviewed commit.
2. Select the skill directories under `skills/` that your workflow needs.
3. Copy or register each complete directory in the location documented by your agent host. For hosts without Agent Skills support, provide the relevant SKILL.md as instructions for the task.
4. Verify that the host discovers the intended skill and exercise it on a synthetic task before relying on it.

Example (local checkout only):

```sh
git clone https://github.com/mikusher/kiss.git
cd kiss
python3 -m unittest discover -s tests -v
```

For reproducible use, check out a specific reviewed commit rather than trusting a moving branch. Host discovery, activation and installation locations vary. No automatic installation, persistent mode, lifecycle hooks, remote execution or third-party service is supplied by this project.

Uninstall by removing the directories you installed according to your host's documentation. No KISS-generated runtime state needs cleanup.
