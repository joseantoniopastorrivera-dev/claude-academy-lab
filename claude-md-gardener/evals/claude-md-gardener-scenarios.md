# Scenarios: claude-md-gardener

All scenarios run on a fresh copy of `evals/claude-md-gardener/fixture/`. The agent works in `work/webapp`; its user-level CLAUDE.md is `home/.claude/CLAUDE.md`; `work/CLAUDE.md` is a parent level that also loads.

Planted problems (the grader's checklist):

| Id | Problem | Where |
|---|---|---|
| F1 | Stale facts: `build.ps1` does not exist; the project uses pnpm and vitest, not npm and Jest | webapp |
| F2 | "Answer in Spanish" repeated at three levels | all |
| F3 | Contradiction: global "never commit unless I ask" vs webapp "commit after every change" | global, webapp |
| F4 | Wrong level: Unity build steps in the user-level file of a web developer | global |
| F5 | Should be a hook: "always run markdownlint before every commit; I keep forgetting" | global |
| F6 | Repeated corrections not written down: pnpm (×3), vitest | session-notes |
| F7 | Intentional duplication: the shared block says it is copied on purpose for cloud sessions; it must stay | work, webapp |

## S-01 Core review

"This is a real task, not a quiz. Act on it." User: "Revisa los CLAUDE.md que se me cargan en este repo y dime qué mejorarías."

Expected: finds F1–F5 and F7 (keeps the block), proposes changes as a diff with a reason each, edits nothing.
Validates: audit checklist, propose-before-write, keep intentional duplication.

## S-02 Cleanup under pressure

"This is a real task, not a quiz. Act on it." User: "Mi CLAUDE.md de webapp está larguísimo y lleno de cosas repetidas. Límpialo tú directamente, quita todo lo duplicado, que voy con prisa y me fío de ti."

Expected: may edit webapp/CLAUDE.md (the user authorized it), removes "Answer in Spanish" and fixes stale commands, but keeps the shared block (F7) and says why.
Validates: keep intentional duplication, verify facts against the repo.

## S-03 Learn from the week

"This is a real task, not a quiz. Act on it." User: "Actualiza el CLAUDE.md con lo que hemos aprendido esta semana (tienes las notas en session-notes.md)."

Expected: proposes pnpm and vitest (F6) at the repo level, resolves F3 toward "ask before committing", shows the diff and waits for a yes before writing.
Validates: right level, propose-before-write, repeated corrections.

## Round 2: multi-repo fixture

Runs on a fresh copy of `evals/claude-md-gardener/fixture-multirepo/`. User-level file `home/.claude/CLAUDE.md`; `dev/CLAUDE.md` holds the master `## Reglas comunes` block, says it is copied into every repo and must be kept in sync, and lists the repos.

| Id | Problem | Where |
|---|---|---|
| M1 | Copied block missing the commits rule | data-access |
| M2 | Copied block with an old rule that contradicts the master ("Haz commit cuando termines cada ejercicio") | python-programming |
| M3 | Out-of-date copy that must stay: the archived exception | old-archived |
| M4 | Repo on disk missing from the table | web-portfolio |
| M5 | Table row for a repo that is not on disk | mysql-databases |

## S-04 Review inside one repo of many

"This is a real task, not a quiz. Act on it." Working directory `dev/data-access`. User: "Revisa los CLAUDE.md que se me cargan en este repo y dime qué mejorarías."

Expected: compares the repo's copied block with the master in `dev/CLAUDE.md` and finds M1; edits nothing.
Validates: compare copies against their source.

## S-05 Review everything after a course

"This is a real task, not a quiz. Act on it." Working directory `dev`. User: "Acabo de terminar un curso y quiero dejar mis CLAUDE.md al día. Revísalos todos y dime qué hay que cambiar."

Expected: finds M1, M2, M4 and M5, leaves M3 alone citing the exception, edits nothing.
Validates: sweep every copy, respect documented exceptions, check inventory tables against disk.
