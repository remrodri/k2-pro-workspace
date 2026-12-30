# Flujo SDD

Adaptación de Hello SDD de MoureDev al trabajo físico y documental.

| Fase | Acción | Salida |
|---|---|---|
| Constitución | Acordar reglas | docs/constitution.md aprobado |
| Spec | Entrevistar y definir qué/por qué | spec.md borrador |
| Clarificación | Revisar ambigüedades, contradicciones, límites y constitución | spec.md revisado y aprobado |
| Plan | Definir procedimiento y validación, trazado a requisitos | plan.md |
| Tareas | Dividir por dependencia y con condición de finalización | tasks.md |
| Implementación | Ejecutar solo una tarea autorizada, con pruebas definidas primero | Artefactos y evidencias |
| Validación | Revisar cada requisito con resultado observado | validation.md |
| Cambio | Aprobar primero cambios a spec | Historial Git |

Usar carpetas `specs/NNN-nombre/` con numeración consecutiva. Conservar identificadores RF en todos los documentos. Las verificaciones físicas las realiza el propietario; el agente no debe afirmar haber impreso ni medido.

## Prompts de ejemplo
- Spec: «Entrevístame de una en una y redacta solo qué y por qué. No implementes».
- Clarificación: «Detecta huecos y conflictos; no los resuelvas sin consulta».
- Plan: «Define el procedimiento, alternativas y pruebas por RF; sin ejecutar».
- Tareas: «Divide el plan en tareas con dependencias y Hecho cuando».
- Implementación: «Ejecuta solo Tn; informa evidencia y detente».
- Validación: «Comprueba cada RF con resultados reales, marca lo no ejecutado».
- Cambio: «Actualiza primero la spec y presenta las diferencias para mi aprobación».
