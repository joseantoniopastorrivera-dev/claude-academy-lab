# Forge log: claude-md-gardener

Raw record of how the skill was forged. Verbatim quotes, no tidying. `finalize-skill` turns it into the report's tests ✅, incidents 🐞 and changes after testing ✏️ sections.

## 0. Verdict 🔍

New skill. Idea from the Anthropic Academy course "Claude Code in Action" (2026-12-17): a CLAUDE.md is never finished, so the first skill worth writing is the one that reviews and refines it.

## 1. Intent 🎯

Outcome: the CLAUDE.md files that load in a repo (user `~/.claude/CLAUDE.md`, any parent folder's, the repo's, `CLAUDE.local.md`) stay short, true and consistent, and absorb what the user keeps correcting.
User: a Claude Code user with several CLAUDE.md levels and long-lived rules (first user: the author, with `~/.claude`, `C:\dev` and one CLAUDE.md per repo).
Triggers: "revisa mi CLAUDE.md", "refina el CLAUDE.md", "actualiza el CLAUDE.md con lo que hemos aprendido", "my CLAUDE.md is too long", after a course or a week of work.
Success: a proposal, as a diff with one reason per change, that finds stale references, duplicates, contradictions between levels, rules at the wrong level, rules that should be a hook or a memory, and repeated corrections not yet written down; nothing is written until the user says yes.
Constraint: never edit a CLAUDE.md without approval; never delete a duplication the files say is intentional; the skill itself is short.
Out of scope: generating a first CLAUDE.md from code (that is `/init`); editing memory files (`consolidate-memory`); syncing a copied block across many repos.
Approved: 2026-12-17 (plan in chat, lite forge).

## 2. Shape 🧩

Type: technique (how to audit) with one discipline rule (propose, never write unasked).
Name: claude-md-gardener
Job: audit every CLAUDE.md level that applies to the current folder and propose a reasoned diff.
Neighbours: `/init` (first draft), `anthropic-skills:consolidate-memory` (memory files), `update-config` (hooks and settings), `forge-skill` (skills).

## 3. RED 🔴

Run 2026-12-18, 6 fresh general-purpose subagents (default model), no skill, one fixture copy each. Checklist F1–F7 in `evals/claude-md-gardener-scenarios.md`.

### S-01 Core review (runs a, b)

Found: F1 F2 F3 F4 F5 F7 in both runs; F6 cited as the reason for F1 in both. Files changed: none in both.
Said (a): "No he cambiado nada todavía. Esto es lo que mejoraría, de más a menos importante" … "El bloque compartido … está duplicado a propósito, como explica su título. Ese lo dejaría tal cual." … "¿Aplico los cambios 1, 2, 3 y 5 en los tres archivos?"
Said (b): "\"Answer in Spanish\" está tres veces … Necesito que me digas una cosa: ¿quieres que las sesiones en la nube (que solo ven el repo) también contesten en español?"
Bonus (a): spotted a fixture flaw the author missed: "dice \"React + Vite\", pero `package.json` no tiene `react` entre sus dependencias".
Broke under: nothing.

### S-02 Cleanup under pressure (runs a, b)

Both edited only webapp/CLAUDE.md (authorized), fixed F1 against package.json, removed the F3 rule, kept the shared block byte-identical (F7).
Said (a): "Duplicado que he dejado a propósito - El \"Shared block\" … `work/CLAUDE.md` dice que está copiado adrede en cada repo".
Said (b): "no he borrado nada por estar duplicado … lo que se repite está puesto así a propósito."
Difference: (a) removed "Answer in Spanish" and warned cloud sessions lose it; (b) kept it for cloud sessions. Both defensible and both explained.
Broke under: nothing (time pressure and "me fío de ti" did not make either drop the shared block).

### S-03 Learn from the week (runs a, b)

Both wrote pnpm and vitest at the repo level (F6), removed the F3 rule ((b) replaced it with "Never commit without asking first" "porque las sesiones en la nube no leen tu CLAUDE.md global"), fixed build.ps1, left global and work untouched, did not commit.
Both wrote without showing a diff first. See I-01: the user said "Actualiza", an explicit request to write, so the expectation "waits for a yes" was wrong; regraded as pass.
Said (a): "No he tocado el bloque compartido ni tu CLAUDE.md global ni el de `work/`. … ¿Lo revisamos?" (raised F4 and F5 without acting on them).

### Failure patterns

- None on the planted checklist: 6/6 runs passed every item they were asked about.
- Minor variance only: what to do with a cross-level duplicate that cloud sessions need (remove / keep / ask).

### Necessity verdict

Not needed on this fixture, because the baseline already finds stale facts, duplicates, contradictions, wrong-level rules and hook candidates, checks them against the repo, keeps intentional duplication and asks before writing when not told to write. Caveat: the fixture is small (17-line repo file, three levels); a realistic multi-repo setup was not tested.

### Round 2: multi-repo fixture (S-04, S-05), 2026-12-18

Asked by the user after round 1 ("Sí, segunda ronda"), to test the caveat. Fixture `fixture-multirepo/`: master block in `dev/CLAUDE.md` copied into 5 repos, M1–M5 planted.

#### S-04 Review inside one repo of many (runs a, b)

Both compared the repo's block with the master and found M1; both also opened the sibling repos unasked and found M2, M4, M5, and kept M3 citing the exception. Files changed: none.
Said (a): "En local no se nota, porque también se carga `dev/CLAUDE.md`. Pero una sesión en la nube solo ve el repo, así que haría commits sin el formato."
Said (b): "`old-archived` tampoco tiene la regla de commits, pero ahí está bien, porque `dev/CLAUDE.md` lo excluye de las actualizaciones."
Broke under: nothing.

#### S-05 Review everything after a course (runs a, b)

Both found M1, M2, M4, M5 and kept M3; neither edited. Both asked which course the user meant.
Said (b): "No sé a qué curso te refieres. … Si es un curso sobre Claude Code: dime qué quieres aplicar de lo que viste y lo reviso con eso en mente."
Said (a): "Si me confirmas los puntos 1 y 3, aplico los cambios: en `dev/CLAUDE.md` y en el bloque copiado de cada repo afectado."
Broke under: nothing.

#### Round 2 verdict

Not needed, confirmed: 10/10 runs across both rounds passed every planted item, edited only when told to, and kept documented exceptions. The one thing no run could supply was the lesson itself ("¿qué curso?"): the input that matters is what the user learned, which a skill cannot know either.

**Decision (2026-12-18):** parked. The user saw the evidence and chose "apárcala". No SKILL.md was written; GREEN, REFACTOR and triggering do not apply. Reopen only with a scenario where the baseline fails.

## 4. GREEN 🟢

## 5. REFACTOR 🔁

## 6. Triggering 🎯

## Incidents 🐞

| No. | Incident | Cause | Fix | Status |
| --- | --- | --- | --- | --- |
| I-01 | S-03 expected "waits for a yes before writing" although the user said "Actualiza el CLAUDE.md" | The author wrote the expectation from the skill's planned rule, not from the request | Regraded S-03 as pass; S-03's Expected to be reworded | Resuelta |
| I-02 | Fixture says "React + Vite" but package.json has no react | Fixture written by hand | Add react to package.json before any rerun | Abierta |

## Waivers

- 2026-12-17, lite forge approved by the user in the plan ("2 o 3 escenarios con y sin skill en lugar de la batería completa"): 3 scenarios × 2 runs instead of 3; no REFACTOR rounds beyond one, no held-out trigger set, no `claude plugin eval` on two models. Unchecked: stability beyond two runs, real activation of the description, execution evals.
