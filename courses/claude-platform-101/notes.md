# Claude Platform 101

Curso: Anthropic Academy (enlace pendiente de añadir). Práctica planificada en [plan.md](plan.md).

## Conceptos clave

Temario: 4 módulos y 13 lecciones, todos hechos.

| Módulo | Lecciones | Qué se aprende |
| --- | --- | --- |
| 01 Primera llamada a la API | 1-3 | Enviar una petición, leer la respuesta y elegir el modelo |
| 02 Construir un agente | 4-6 | Dar herramientas a Claude, ejecutarlo en bucle hasta acabar y controlar cuánto piensa |
| 03 Ampliar tu agente | 7-10 | Buscar en la web, seguir tus procedimientos, usar otras apps y manejar tareas largas |
| 04 Agente gestionado | 11-13 | Ejecutar un agente en los servidores de Anthropic con Claude Managed Agents (beta) y pedir a Claude Code que escriba tus llamadas a la API |

<!-- Detalle de cada módulo: se rellena al hacer su ejercicio. -->

## Qué cambia en mi forma de trabajar

- [ ] Pasar markdownlint en local, con la config del repo, antes de abrir un PR que añade CI: así se ve antes de subir qué archivos lo pondrían en rojo.
- [ ] Encadenar con `&&` la creación de la rama y lo que depende de ella: si `git switch -c` falla, el resto no debe ejecutarse.
- [ ] No lanzar varios comandos de git a la vez en el mismo repo.

## Retro

### Fase 1 (esqueleto y CI, 2026-12-18 a 2026-12-21)

Cuatro PR fusionados: [#6](https://github.com/joseantoniopastorrivera-dev/claude-academy-lab/pull/6) plan y notas, [#7](https://github.com/joseantoniopastorrivera-dev/claude-academy-lab/pull/7) esqueleto, [#9](https://github.com/joseantoniopastorrivera-dev/claude-academy-lab/pull/9) arreglos de lint y [#11](https://github.com/joseantoniopastorrivera-dev/claude-academy-lab/pull/11) CI. Sin gastar créditos de API.

#### Qué funcionó

- Ordenar los PR por dependencia: el test de humo (#7) iba antes del CI (#11), porque pytest sin tests falla.
- Pasar markdownlint en local antes del CI destapó que el CI saldría en rojo por dos archivos antiguos. Se arreglaron en un PR aparte (#9) en vez de esconderlos en la exclusión.
- Los dos workflows pasaron a la primera, copiados de `github-workflow-lab`.

#### Qué corrigió Claude, o falló

- Un `git switch -c` sobre una rama que ya existía dejó dos commits en `main` local. No llegaron a `origin/main` y se movieron a su rama sin perder nada.
- Dos comandos de git en paralelo chocaron por el bloqueo del repo.
- El cuerpo de un PR decía "desde esta rama" donde debía decir "desde `main`".

**Regla nueva:** las tres de «Qué cambia en mi forma de trabajar».

#### Pendiente

- La lista de módulos del curso y su enlace.
- Revisar los CLAUDE.md con estas lecciones, como pide el flujo del repo: la regla de encadenar con `&&` la creación de la rama se añadió a los CLAUDE.md el 2026-12-21 (queda por actualizar en 23 repos más).
