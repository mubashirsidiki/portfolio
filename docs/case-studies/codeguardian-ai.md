[← Back to Projects](../projects/index.md)

# CodeGuardian AI

An autonomous multi-agent engineering crew built to modernize legacy codebases. Instead of one giant prompt, five specialized AI assistants collaborate to scan a repo, plan upgrades, rewrite outdated code, review quality, and open pull requests for human sign-off.

<p style="text-align:center;">
  <img src="https://pub-592b63f1aa3141a791c3816d156128bb.r2.dev/case-studies/codeguardian-main-preview.png" alt="CodeGuardian AI preview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## What It Does

- **5-Agent Virtual Crew:** Lead Manager, Code Inspector, Software Architect, Quality Reviewer, and Delivery Specialist coordinate in a shared event mesh.
- **Automated Refactoring & Security Fixes:** Finds outdated packages, dead code, and security flaws, then writes modernized replacement code.
- **Loop Guards & Stability:** Uses message-depth caps and automatic room cleanup to prevent runaway agent ping-pong loops.
- **Human-in-the-Loop Delivery:** Opens organized GitHub Pull Requests with summaries so developers review and approve every change.

---

## How It Works

1. The Lead Manager assigns modernization goals across the team inside a live agent chatroom.
2. The Code Inspector scans the target repository for vulnerabilities and outdated dependencies.
3. The Software Architect refactors legacy modules and writes updated code.
4. The Quality Reviewer runs safety and quality checks before the Delivery Specialist prepares a GitHub PR.

---

## Architecture

```text
Target Repository
  ↓
[Lead Manager Agent]
  ↓
[Code Inspector] → [Software Architect] → [Quality Reviewer]
  ↓
[Delivery Specialist]
  ↓
[Ready-to-Merge Pull Request for Human Review]
```

---

## Tech Stack

- **Backend:** Python 3.11, FastAPI
- **Agent Orchestration:** Band.ai SDK, PydanticAI, LangGraph, CrewAI
- **Models:** OpenAI, Anthropic Claude, DeepSeek, Google Gemini
- **Deployment & Logs:** Docker Compose, Nginx, Azure VMs, Dozzle
