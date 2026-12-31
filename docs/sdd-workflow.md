# Flujo SDD · v1.1

Adaptación de Hello SDD al software y a la impresión 3D, bajo la [constitución](constitution.md). Trabajar en `specs/NNN-nombre/`. Mantener los identificadores RF desde la especificación hasta la evidencia.

## Elegir el nivel por riesgo

| Nivel | Cuándo | Revisión mínima |
|---|---|---|
| Light | Ajuste documental o menor sin efecto funcional | Registrar alcance, prueba y revisión en el mismo documento. Revisión independiente breve del cambio antes del cierre. |
| Standard | Skills, automatizaciones y diseños habituales | Auditar plan y tareas antes de construir. Revisar cada cambio y hacer una auditoría final independiente de la entrega. |
| Strict | Hardware, piezas críticas, producción comercial o arquitectura | Además de Standard, revisión independiente del plan y de cada cambio crítico. Documentar riesgos, recuperación y autorización de Rodrigo antes de actuar. |

Justificar el nivel en el plan. Si cambia el riesgo, reevaluarlo antes de seguir. Un cambio de alcance exige revisar y aprobar primero la spec. El nivel ajusta la profundidad de la revisión, nunca elimina evidencia ni controles de seguridad.

## Ciclo y responsables

1. **Constitución, especificación y aclaración.** El agente de planificación (planner) entrevista, redacta el qué y el porqué, identifica incertidumbres y obtiene aprobación de Rodrigo.
2. **Plan y tareas.** El arquitecto (architect) propone cómo hacerlo, dependencias, alternativas y pruebas por RF. El planificador divide el trabajo en tareas con criterio de cierre.
3. **Auditoría de plan.** El auditor (auditor) comprueba cobertura RF → tarea → prueba, coherencia, dependencias, permisos y casos límite. Registrar los hallazgos en el [registro de auditoría](../templates/audit.md). Resolver bloqueos antes de construir el alcance afectado.
4. **Pruebas previas.** Definir entradas, resultado esperado y evidencia antes del cambio. En código automatizable, reproducir el fallo, aplicar el cambio mínimo, probar y refactorizar manteniendo las pruebas en verde. Para documentos y piezas definir controles observables y tolerancias acordadas.
5. **Construcción.** El implementador (builder) ejecuta únicamente la tarea autorizada y guarda el resultado y la versión evaluable. Se detiene al terminar. Una tarea implementada puede seguir pendiente de validación.
6. **Auditoría y corrección.** El auditor contrasta resultados con requisitos. El corrector (fixer) resuelve hallazgos dentro del alcance autorizado. Repetir la prueba original y las de regresión afectadas. El auditor verifica la corrección o reabre el hallazgo. No borrar el historial.
7. **Auditoría final.** El auditor final (final-auditor) revisa en contexto independiente la versión candidata completa, reproduce los controles críticos y contrasta el registro de hallazgos. Si hay cambios, volver al ciclo de corrección y renovar el dictamen.
8. **Validación.** Registrar en [validation.md](../templates/validation.md) cada RF, resultado observado y evidencia. Rodrigo realiza las verificaciones físicas. El laminado por sí solo no demuestra el encaje o la resistencia. Si la validación descubre un defecto, reabrir el ciclo.
9. **Entrega y retrospectiva.** Identificar versión y alcance, riesgos residuales y posibilidad de volver a la versión anterior. Publicar, enviar al remoto o producir solo con autorización explícita. El documentalista (documenter) registra en MEMORY.md las decisiones y lecciones reutilizables con fecha, contexto, evidencia y límites. Las mejoras propuestas no cambian automáticamente la constitución.

## Independencia y decisión

Los roles son responsabilidades asignables a personas o agentes. El revisor independiente no debe haber implementado ni corregido el cambio revisado. Usar otra persona o una sesión de agente separada con la spec, artefactos, pruebas y evidencia. Registrar quién revisó y qué versión. Cambiar el nombre del rol en la misma sesión no acredita independencia. Si falta revisor, declarar la revisión pendiente.

| Severidad | Ejemplo | Regla |
|---|---|---|
| Crítica | Riesgo de daño o pérdida de datos | Detener la actividad afectada y bloquear entrega. |
| Alta | Requisito esencial incumplido | Bloquear el alcance afectado y la entrega hasta verificar la corrección. |
| Media | Impacto limitado | Corregir o registrar aceptación explícita de Rodrigo con motivo y seguimiento. |
| Baja | Defecto menor | Registrar seguimiento sin bloquear por sí solo. |
| Sugerencia | Oportunidad de mejora | Proponer para revisión futura. |

Ninguna clasificación permite omitir un RF obligatorio. Para cerrar se requieren auditoría final favorable, ausencia de bloqueos y evidencia satisfactoria de todos los requisitos aplicables. Un control sin ejecutar queda **NO EJECUTADO**. Justificar cualquier caso no aplicable. La aprobación del plan no equivale a validación ni a autorización de publicación.
