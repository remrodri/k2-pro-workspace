# AGENTS.md — K2 Pro Workspace

## Contexto
Proyecto personal de gestión técnica y comercial de una Creality K2 Pro Combo A. Documentación en español, nombres de archivos en kebab-case. Mantener rutas relativas y compatibilidad con Windows.

## Antes de trabajar
- Leer README.md, MEMORY.md, docs/constitution.md y la spec activa.
- Si la constitución o spec no están aprobadas, redactar propuestas, aclarar y pedir aprobación; no ejecutar su implementación.
- Usar el flujo docs/sdd-workflow.md. Para crear una spec, consultar templates/spec.md o la skill spec-generator.
- Preguntar de una en una (máximo seis preguntas relevantes por entrevista). No asumir datos desconocidos.

## Reglas
- La spec aprobada define qué y por qué; el plan define cómo. No ampliar alcance por iniciativa propia.
- Para cambios relevantes actualizar y aprobar primero la spec. Trabajar una tarea por vez y detenerse al completar.
- Distinguir referencia, hipótesis, medición y resultado validado. Nunca inventar temperaturas, calibraciones, costos ni evidencias.
- Confirmar compatibilidad y límites con documentación del fabricante antes de sugerir acciones que impliquen riesgos. No ejecutar acciones físicas, modificar firmware o desactivar protecciones sin consentimiento.
- No versionar credenciales, datos personales de clientes ni modelos de terceros sin derechos adecuados.
- No publicar, enviar al remoto ni eliminar archivos sin autorización.

## Al terminar
Verificar requisitos mediante evidencias reales o marcar NO EJECUTADO. Actualizar tasks.md, validation.md y MEMORY.md solo si hay novedades. Informar cambios, pendientes y riesgos.

## Revisión v1.1
- Aplicar los roles y niveles de docs/sdd-workflow.md. Antes de construir, verificar dependencias, auditoría del plan y pruebas previstas. Mantener una tarea autorizada por vez.
- Usar templates/audit.md para revisiones Standard y Strict. No confundir la revisión del producto con la auditoría de la implementación. Exigir revisión final independiente y registrar regresiones y controles pendientes.
- Al cerrar, registrar en MEMORY.md solo aprendizajes respaldados por evidencia y decisiones con fecha. No convertir recomendaciones en reglas sin aprobación.
