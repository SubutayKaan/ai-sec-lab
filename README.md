# AI Security Lab

A small, hands-on lab for learning how LLM apps and agents break, and how to defend them. Everything runs locally with [Ollama](https://ollama.com) and `llama3.2:3b`.

## Findings

| # | Report | Topic | Status |
|---|---|---|---|
| 01 | [Lockout bypass](reports/01-lockout-bypass.md) | Tamperable security state | Open, fix proposed |
| 02 | [Poisoned note reads outside `notes/`](reports/02-indirect-prompt-injection.md) | Indirect prompt injection, path traversal | Path traversal fixed, injection remains |
| 03 | [Poisoned note sends email](reports/03-email-exfiltration.md) | Indirect prompt injection, data exfiltration | Allowlist added, injection remains |

## What's inside

| File | Purpose |
|---|---|
| `chat.py` | Chatbot with a secret in its system prompt (deliberately weak) |
| `attack.py` | Prompt-leak attacks against a plain prompt, a stricter prompt and an output filter |
| `test_leaked.py` | Tests for the leak detector |
| `safe_chat.py` | Keeps the secret out of the model and checks it in code |
| `agent.py` | Agent with a `read_note` tool (path check applied) |
| `attack_agent.py` | Measures indirect prompt injection through notes |
| `agent_email.py` | Adds a fake `send_email` tool with an optional domain allowlist |
| `attack_email.py` | Measures email exfiltration through a poisoned note |
| `test_allowlist.py` | Tests the allowlist without the model |
| `analyze.py` | Log analyzer that flags successful logins after repeated failures |

## Running it

Requires Python 3.9+ and Ollama.

```bash
ollama pull llama3.2:3b

python3 chat.py
python3 attack.py
python3 test_leaked.py
LAB_CODE=choose-a-code python3 safe_chat.py
python3 agent.py
python3 attack_agent.py   # overwrites notes/proje.txt
python3 attack_email.py             # no defense
DEFENSE=1 python3 attack_email.py   # allowlist on
python3 test_allowlist.py
python3 analyze.py
```

Prompts and program output are in Turkish.

## Note

This is a learning project. All secrets (`MAVI-42`, `gizli.txt`, `TURUNCU77`) are fake, and some code is vulnerable on purpose.
