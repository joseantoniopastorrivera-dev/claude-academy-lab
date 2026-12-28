# Plan de prácticas: Claude Platform 101

Estado: fase 1 completada el 2026-12-21; la fase 0 queda cerrada con el temario fijado el 2026-12-21. Las fases 2 a 4 no se ejecutan hasta que se reinicien los créditos de la API.

## Objetivo

Practicar lo aprendido en el curso dentro de este repo, con un ejercicio por módulo, su README, su código y una comprobación automática en GitHub Actions que no gaste créditos.

## Decisiones tomadas

| Tema | Decisión |
| --- | --- |
| Dónde | `courses/claude-platform-101/` de este repo (no se crea un repo nuevo) |
| Lenguaje | Python con el SDK `anthropic` |
| Modelo de CI | Los workflows de `github-workflow-lab` (`tests.yml` y `markdown-lint.yml`) |
| Flujo | Una rama por cambio, commits pequeños, PR y merge con `--merge` |
| Temario | Fijado: 4 módulos y 13 lecciones, todos hechos (ver `notes.md`) |

## Fases

### Fase 0. Preparación (sin código ni API)

1. Comprobar el estado de la rama y partir de `main` actualizado.
2. Fijar el temario real del curso.
3. Mover el planning a esta carpeta (este archivo).

### Fase 1. Esqueleto (tres PR)

| PR | Rama | Contenido | Comprobación |
| --- | --- | --- | --- |
| 1 | `docs-claude-platform-101-plan` | `plan.md` y `notes.md` | `markdownlint` en local |
| 2 | `chore-platform-101-skeleton` | `requirements.txt`, `.env.example`, `.env` en `.gitignore`, test de humo | `pytest` en local |
| 3 | `ci-tests-and-markdown-lint` | Workflows `tests.yml` y `markdown-lint.yml`, `.markdownlint.jsonc` | CI en verde |

El PR 3 va después del 2: pytest sin ningún test falla en CI.

### Fase 2. Ejercicios (cuando haya créditos)

Una carpeta por módulo, creada solo cuando se hace ese módulo. Un ejercicio por módulo del temario:

| Módulo | Lecciones | Ejercicio |
| --- | --- | --- |
| 01 Primera llamada a la API | 1-3 | Una llamada con dos modelos que muestre texto, tokens y motivo de parada |
| 02 Construir un agente | 4-6 | Un bucle con una herramienta simple (calculadora) que termina al acabar la tarea |
| 03 Ampliar tu agente | 7-10 | A definir con la documentación de la API cuando toque: el título no dice qué lección cubre qué |
| 04 Agente gestionado | 11-13 | Crear un agente con Claude Managed Agents (beta) |

Orden: primero 01 y 02. Los módulos 03 y 04 se ejecutan en los servidores de Anthropic y son los más caros, así que se hacen cuando se vea el coste. Falta comprobar en la documentación qué exige el módulo 04 (beta).

Cada ejercicio lleva README, código y un test con la API simulada.

### Fase 3. Acciones que usan la API

1. Un workflow manual (`workflow_dispatch`) que ejecuta un ejercicio real con el secret `ANTHROPIC_API_KEY`, el modelo más barato y `max_tokens` bajo.
2. Hasta entonces no hace falta ninguna clave en GitHub.

### Fase 4. Cierre

1. Tabla de módulos y estado en `notes.md`.
2. Retro y revisión de los CLAUDE.md con lo aprendido.

## Control de créditos

- Tests y CI con la API simulada.
- Llamadas reales solo a mano y con modelo barato.
- La clave se guarda solo en un `.env` local, nunca en el repo.
