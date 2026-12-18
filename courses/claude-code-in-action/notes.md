# Claude Code in Action

Curso: <https://academy.claude.com/es/courses/claude-code-in-action> (terminado el 2026-12-17).

## Conceptos clave

- **CLAUDE.md por niveles:** usuario (`~/.claude/CLAUDE.md`), proyecto (`CLAUDE.md`, se sube a Git) y local (`CLAUDE.local.md`, no se sube). Se cargan en todas las sesiones, así que cada línea cuesta contexto.
- **El CLAUDE.md nunca se termina:** se refina con lo que se aprende en cada sesión. Idea del curso: la primera skill propia debería ser la que lo revisa. → lo probé con `claude-md-gardener/`: 10 de 10 ejecuciones sin skill lo hicieron bien, así que la idea queda aparcada.
- **`/init`** genera un primer CLAUDE.md a partir del código; **`#`** añade una regla a la memoria sobre la marcha.
- **Contexto justo:** `@archivo` en vez de dejar que Claude explore; `/clear` entre tareas distintas y `/compact` cuando crece.
- **Plan mode y thinking** antes de las tareas grandes; Escape para interrumpir y corregir a tiempo.
- **Comandos propios** en `.claude/commands/` (con `$ARGUMENTS`) y skills para lo que se repite.
- **MCP** para dar herramientas nuevas (navegador, docs…) y **hooks** (`PreToolUse`, `PostToolUse`) para lo que tiene que pasar siempre: una regla en CLAUDE.md es una sugerencia, un hook se ejecuta.
- **Integración con GitHub** y el **SDK** para usar Claude Code desde scripts y CI.

## Qué cambia en mi forma de trabajar

- [ ] Pedir a Claude que revise mis CLAUDE.md, con lo aprendido, después de cada curso o tras una semana de uso.
- [ ] Pasar a hooks las reglas de CLAUDE.md que se incumplen a menudo y se pueden comprobar con un comando.
- [ ] Usar `/clear` entre tareas y `@archivo` para gastar menos créditos.

## Retro

<!-- Qué funcionó, qué me corrigió Claude, qué regla nueva sale de aquí. -->
