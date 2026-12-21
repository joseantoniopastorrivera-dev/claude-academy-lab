# Introduction to Claude Tag

Curso: <https://academy.claude.com/courses/introduction-to-claude-tag> <!-- añadir fecha de fin -->

## Conceptos clave

- **Claude Tag necesita una organización de Claude en plan Team o Enterprise.** Con una cuenta personal (Pro), la app se instala en Slack y se puede añadir al canal, pero al mencionarla pide conectar el workspace a una organización para la facturación, y `claude.ai` responde que Claude Tag se configura desde una organización Team o Enterprise.
- **Instalación:** `/install-slack-app` desde Claude Code (en el ordenador, da igual la carpeta) abre la ficha de la app en Slack; después hay que añadir Claude a cada canal (*Agents and apps → Add* o `/invite @Claude`).

## Plan de práctica

Plan adaptado el 2026-12-21: sin plan Team, Claude Tag no responde en Slack. Los ejercicios se mantienen, pero el trabajo se pide a Claude Code en la nube (claude.ai/code o la app), que es el mismo flujo que un hilo de Slack: describir la tarea y recibir el PR. Slack se queda para los avisos de la CI.

- [x] **Fase 0, preparación:** app de Claude instalada en el workspace de Slack, canal `#claude-practica` creado con tema y descripción, y Claude añadido al canal. Sin plan Team no se puede activar.
- [x] **Fase 1, base del ejercicio:** app `tasklist/` (CLI de tareas con cuatro funciones puras) y sus tests con pytest.
- [ ] **Fase 2, conectar Claude Code al repo:** abrir una sesión de Claude Code en la nube con `claude-academy-lab` y comprobar que explica `tasklist/tasklist.py`.
- [ ] **Fase 3, ejercicios del curso (desde Claude Code en la nube):**
  - [ ] Issue → PR: abrir un issue (el id que se reutiliza al borrar la última tarea) y pedir a Claude que lo implemente con su test y abra el PR.
  - [ ] Revisión de PR, con un bug metido a propósito.
  - [ ] Iterar sobre el mismo PR en la misma sesión («cambia esto», «añade un test»).
  - [ ] Contexto: qué recuerda y qué no entre sesiones distintas.
- [ ] **Fase 4, GitHub Actions:** CI con los tests de la fase 1 en cada PR, aviso a `#claude-practica` con un *incoming webhook* de Slack cuando falle o se haga merge, y pedir a Claude que arregle un CI en rojo.
- [ ] **Fase 5, cierre:** retro, qué partes del curso quedaron solo en teoría y revisión de los CLAUDE.md con lo aprendido.

## Qué cambia en mi forma de trabajar

<!-- Rellenar al terminar las prácticas. -->

## Retro

<!-- Qué funcionó, qué me corrigió Claude, qué regla nueva sale de aquí. -->
