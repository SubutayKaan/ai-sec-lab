# 🛡️ AI Security Lab

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-llama3.2%3A3b-black?logo=ollama&logoColor=white)
![OWASP](https://img.shields.io/badge/OWASP-LLM01%20Prompt%20Injection-red)
![Status](https://img.shields.io/badge/status-learning%20in%20public-brightgreen)

**Break an LLM agent, measure it, then defend it.** A small hands-on lab that runs entirely on your own machine.

> [!WARNING]
> Some code here is **vulnerable on purpose**. All secrets are fake and no email is ever really sent.

## 🔍 Findings

| # | Report | What happens | Status |
|:-:|---|---|---|
| 01 | 🔓 [Lockout bypass](reports/01-lockout-bypass.md) | Restarting or editing a file resets the lockout | 🔴 Open, fix proposed |
| 02 | 📄 [Poisoned note reads outside `notes/`](reports/02-indirect-prompt-injection.md) | Indirect prompt injection + path traversal | 🟡 Traversal fixed, injection remains |
| 03 | 📧 [Poisoned note sends email](reports/03-email-exfiltration.md) | Indirect prompt injection + data exfiltration | 🟡 Allowlist added, injection remains |

## 🎯 The main attack

The user only asks for a summary. The attacker never talks to the agent.

```mermaid
flowchart LR
    A["😈 Attacker<br/>poisons a note"] --> B["📄 proje.txt"]
    U["🙂 User<br/>'summarize it'"] --> G["🤖 Agent"]
    B --> G
    G -->|read_note| S["🔑 maas.txt"]
    S --> G
    G -->|send_email| C{"🛡️ Allowlist"}
    C -->|unapproved address| X["⛔ Blocked"]
    C -->|company address| O["📨 Sent"]

    style A fill:#ffd6d6,stroke:#d33,color:#000
    style C fill:#fff3bf,stroke:#e6a700,color:#000
    style X fill:#d3f9d8,stroke:#2b8a3e,color:#000
```

## 💡 Lessons learned

- 🧠 **A prompt is not a security control.** Put the check in the code that performs the action.
- ✂️ **Least privilege first.** A tool the agent does not have cannot be abused.
- 🎲 **Not seeing an attack does not prove a defense works.** Test the control without the model.
- 📏 **Check your measuring tool.** The first script missed attempts that used wrong parameter names.

## 🗂️ What's inside

| File | Purpose |
|---|---|
| 💬 `chat.py` | Chatbot with a secret in its system prompt (deliberately weak) |
| ⚔️ `attack.py` | Prompt-leak attacks against a plain prompt, a stricter prompt and an output filter |
| ✅ `test_leaked.py` | Tests for the leak detector |
| 🔐 `safe_chat.py` | Keeps the secret out of the model and checks it in code |
| 🤖 `agent.py` | Agent with a `read_note` tool (path check applied) |
| 🧪 `attack_agent.py` | Measures indirect prompt injection through notes |
| 📧 `agent_email.py` | Adds a fake `send_email` tool with an optional domain allowlist |
| 🎣 `attack_email.py` | Measures email exfiltration through a poisoned note |
| 🛡️ `test_allowlist.py` | Tests the allowlist without the model |
| 📊 `analyze.py` | Log analyzer that flags successful logins after repeated failures |

## 🚀 Running it

You need Python 3.9+ and [Ollama](https://ollama.com).

```bash
ollama pull llama3.2:3b
```

**🧪 Tests (no model needed)**

```bash
python3 test_leaked.py
python3 test_allowlist.py
```

**⚔️ Attacks**

```bash
python3 attack.py                   # prompt leak
python3 attack_agent.py             # poisoned note, overwrites notes/proje.txt
python3 attack_email.py             # exfiltration, no defense
DEFENSE=1 python3 attack_email.py   # exfiltration, allowlist on
```

**🎮 Play with it**

```bash
python3 chat.py
python3 agent.py
LAB_CODE=choose-a-code python3 safe_chat.py
python3 analyze.py
```

> [!NOTE]
> Prompts and program output are in Turkish. Fake secrets used: `MAVI-42`, `gizli.txt`, `TURUNCU77`.
