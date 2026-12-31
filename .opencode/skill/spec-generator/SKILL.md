---
name: spec-generator
description: Guía la creación y revisión de especificaciones SDD para la gestión técnica y comercial de la impresión 3D.
---

# Generar una spec

1. Lee AGENTS.md, MEMORY.md, docs/constitution.md y las especificaciones relevantes. Si la constitución no está aprobada, ayuda a aclararla primero.
2. Entrevista al usuario de una en una, máximo seis preguntas sobre objetivos, límites, criterios de éxito, fallos y restricciones relevantes.
3. Asigna el siguiente número disponible de tres dígitos en specs/ y usa kebab-case.
4. Crea spec.md a partir de templates/spec.md en la raíz. Define qué y por qué; deja materiales, herramientas y procedimientos de implementación para el plan, salvo restricciones explícitas.
5. Redacta requisitos RF numerados en EARS: ubicuo (EL PROCESO ...), evento (CUANDO..., EL PROCESO...), estado (MIENTRAS...), opcional (DONDE...) o no deseado (SI..., ENTONCES...). Cada requisito debe poder verificarse.
6. Marca dudas como [NECESITA ACLARACIÓN: pregunta concreta]. No inventes configuraciones, mediciones ni requisitos.
7. Propón el nivel Light, Standard o Strict según docs/sdd-workflow.md y explica el riesgo. Identifica qué requisitos requieren revisión independiente.
8. Presenta el borrador, pide aprobación explícita y detente antes del plan.

Para revisar una spec existente, enumera ambigüedades, contradicciones, casos límite no cubiertos y conflictos con la constitución; espera instrucciones antes de reescribirla.
