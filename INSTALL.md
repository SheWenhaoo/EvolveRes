# Install EvolveRes

## 1. Clone

```bash
git clone <your-repo-url> EvolveRes
cd EvolveRes
```

## 2. Install

Recommended:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

No package install:

```bash
python3 -m evolveres init --project "/path/to/project" --field "your field"
```

## 3. Create A Research Project

Optional: preview field parsing first.

```bash
evolveres field --field "large language model reasoning, test-time scaling, verifier-guided search, process supervision"
```

```bash
evolveres init \
  --project "/Users/you/Documents/Obsidian Vault/my-research" \
  --field "large language model reasoning, test-time scaling, verifier-guided search, process supervision"
```

## 4. Connect Your Agent

Use one of:

- `prompts/universal-agent.md`
- `prompts/codex-skill/SKILL.md`
- `prompts/claude/project-instructions.md`
- `prompts/openclaw/agent.md`

Paste the relevant prompt into your agent, then provide the project path.

## 5. Daily Use

```bash
evolveres report --project "/path/to/project" --cadence daily
evolveres canvas --project "/path/to/project"
evolveres doctor --project "/path/to/project"
```

For real literature updates, ask your agent to run the daily EvolveRes workflow. The CLI creates structure and indexes; the agent performs the scholarly reading, judgment, and synthesis.
