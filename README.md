<p align="center">
  <img src="docs/assets/header.svg" alt="Claude Academy Lab: notes, exercises and skill experiments from Anthropic Academy courses" width="100%">
</p>

<p align="center"><b>A lab for turning each Anthropic Academy course into notes, practice and better <code>CLAUDE.md</code> files.</b></p>

```text
  COURSE       NOTES       PRACTICE      RETRO      CLAUDE.md
 +------+    +-------+    +-------+    +-------+    +--------+
 | take | -> | ideas | -> | test  | -> | what  | -> | review |
 | it   |    | + how |    | here  |    | stuck |    | rules  |
 +------+    +-------+    +-------+    +-------+    +--------+
```

---

## Getting started

```powershell
gh repo clone joseantoniopastorrivera-dev/claude-academy-lab
cd claude-academy-lab
```

Each course lives in `courses/<course-name>/`. Start with its `notes.md`.

---

## Courses

| Course | What is here | Key idea |
| --- | --- | --- |
| [Claude Code in Action](courses/claude-code-in-action/notes.md) | Notes, plus a test-first trial of a `CLAUDE.md` review skill | A `CLAUDE.md` is never finished; test whether a skill adds anything before writing it |
| [Introduction to Claude Tag](courses/introduction-to-claude-tag/notes.md) | Notes, a practice plan and the `tasklist` practice app | Describe the task in an issue, receive a pull request, then review it |
| [Claude Platform 101](courses/claude-platform-101/notes.md) | Notes, a practice plan and four Python SDK exercises with tests | Practice the API one module at a time; tests make no API calls, so they spend no credits |

---

## Skill experiments

Skills are forged test-first: scenarios run without the skill before any `SKILL.md` exists.

| Skill | Result | Evidence |
| --- | --- | --- |
| `claude-md-gardener` | Parked: ten baseline runs across two rounds found every planted problem without the skill | [Forge log](courses/claude-code-in-action/claude-md-gardener/docs/forge/claude-md-gardener-log.md) |

<details>
<summary><b>How a skill is tested here</b></summary>

1. Write scenarios with planted problems and a fixture to run them on.
2. Run each scenario in fresh agents without the skill (RED) and log the answers verbatim.
3. Write the skill only for what the baseline gets wrong; park the idea when it gets nothing wrong.

</details>

---

## Repository layout

<details>
<summary><b>Files and folders</b></summary>

| Path | Purpose |
| --- | --- |
| `courses/claude-code-in-action/notes.md` | Course notes and what changes in daily work |
| `courses/claude-code-in-action/claude-md-gardener/` | Scenarios, fixtures and forge log of the parked skill |
| `courses/introduction-to-claude-tag/notes.md` | Claude Tag course notes and practice plan |
| `courses/introduction-to-claude-tag/tasklist/` | Command-line to-do app and tests for the course exercises |
| `courses/claude-platform-101/notes.md` | Claude Platform 101 course notes |
| `courses/claude-platform-101/plan.md` | Practice plan, phases and decisions |
| `courses/claude-platform-101/01-first-api-call/` | Send one request to two models and compare their answers |
| `courses/claude-platform-101/02-build-an-agent/` | Run a calculator tool in an agent loop |
| `courses/claude-platform-101/03-extend-your-agent/` | Search the web with the server-side tool |
| `courses/claude-platform-101/04-managed-agent/` | Run an agent on Anthropic's servers with Claude Managed Agents (beta) |
| `courses/claude-platform-101/requirements.txt` | Python dependencies: `anthropic`, `python-dotenv`, `pytest` |
| `courses/claude-platform-101/.env.example` | Environment template; copy to `.env` and add the API key |
| `courses/claude-platform-101/test_smoke.py` | Smoke test that makes no API calls |
| `docs/assets/header.svg` | README header image |
| `CLAUDE.md` | Rules for Claude Code sessions in this repo |
| `.gitignore` | Files that are never committed |
| `LICENSE` | MIT licence |

</details>

---

## Maintainer

| | Name | GitHub | Role |
| --- | --- | --- | --- |
| <img src="https://github.com/joseantoniopastorrivera-dev.png?size=120" width="60" height="60" alt="José Antonio Pastor Rivera"> | **José Antonio Pastor Rivera** | [@joseantoniopastorrivera-dev](https://github.com/joseantoniopastorrivera-dev) | Creator |

---

## License

MIT. See [LICENSE](LICENSE).
