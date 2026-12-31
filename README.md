# K2 Pro Workspace

Espacio de trabajo de Rodrigo Tucumán para la impresora **Creality K2 Pro Combo A**. Centraliza aprendizaje, operación, experimentación, producción y gestión comercial mediante Spec-Driven Development (SDD).

## Cómo empezar
1. Leer [AGENTS.md](AGENTS.md), [MEMORY.md](MEMORY.md) y [constitución](docs/constitution.md).
2. Aplicar la Constitución v1.1, vigente desde el 2026-12-30.
3. Elegir la siguiente iniciativa en [roadmap](docs/roadmap.md).
4. Crear una especificación con [la plantilla](templates/spec.md) y seguir el [flujo SDD](docs/sdd-workflow.md).

## Estructura
| Ruta | Propósito |
|---|---|
| `docs/` | Constitución, referencia de equipo, decisiones y conocimiento técnico |
| `specs/` | Contratos de trabajo: spec, plan, tareas y validación |
| `templates/` | Plantillas reutilizables |
| `profiles/` | Perfiles versionados de impresión y material |
| `models/` | Diseños y modelos con procedencia y licencia |
| `calibration/` | Calibraciones verificadas |
| `experiments/` | Hipótesis, ensayos y resultados |
| `projects/` | Proyectos de impresión y producción |
| `business/` | Inventario, costos, cotizaciones y ventas |
| `.opencode/skill/` | Skill SDD para OpenCode, siguiendo la convención del ejemplo |

## Estado
Repositorio inicial reconstruido a partir de la referencia Hello SDD de MoureDev; no es una copia recuperada del repositorio anterior. No hay parámetros de impresión, mediciones ni perfiles validados todavía. No se ha creado un remoto ni publicado el proyecto.

## Git
Desde la raíz, ejecutar `git init -b main` si aún no existe el repositorio. Revisar `git status` antes del primer commit. Crear un repositorio privado en GitHub y configurar su remoto cuando el propietario lo decida.
