# Plan técnico — SPEC-002 · Diseño 3D desde imágenes y videos

**Aprobado por Rodrigo · 2026-12-30**

[Especificación aprobada](spec.md) · [Constitución](../../docs/constitution.md)

## Revisión del proceso · 2026-12-30

Nivel Standard por tratarse de una skill sin control físico. Aplicar Strict si cambia el riesgo según el [flujo](../../docs/sdd-workflow.md). Mantener los 14 RF aprobados. Ver [auditoría de planificación](audit.md). Antes de cerrar T12, un revisor independiente auditará la implementación de la skill y sus pruebas, con corrección y regresión por hallazgo y dictamen final sobre la versión candidata. La revisión geométrica de T9 es distinta.

## Alcance y referencias a RF

Implementar una skill compartida por OpenCode y Codex para las cinco categorías de RF-1. Conservar la decisión de Rodrigo sobre modificaciones y entrega final. Usar FreeCAD y Blender para modelar y revisar. Quedan fuera el visor web propio, la publicación y el envío a la impresora.

## Materiales, recursos y condiciones iniciales

Comprobación preliminar en Windows del 2026-12-30. Se localizaron Codex, OpenCode Desktop y Python 3.15.3. La presencia de los programas no acredita compatibilidad. Rodrigo confirmó el uso de Creality Print. No se localizaron FreeCAD, Blender, FFmpeg ni Creality Print en las rutas revisadas. Su disponibilidad queda por confirmar. Antes de las pruebas, registrar versiones y rutas locales de las aplicaciones, comprobar acceso a imágenes en cada agente y probar los intérpretes internos de FreeCAD y Blender por separado. Mantener rutas específicas del equipo en .local/ fuera de Git.

Preparar referencias propias o autorizadas, una escala conocida y ejemplos de dimensiones ausentes. Seguir las [reglas de modelos](../../models/README.md). Procesar videos localmente y compartir con el agente solo los fotogramas necesarios y autorizados. Verificar que el proveedor elegido admite imágenes antes de enviar referencias privadas.

## Procedimiento y alternativas descartadas

1. **Detección.** Proponer una sola entrada en `.agents/skills/3d-design-generator/SKILL.md` según las guías de [Codex](https://developers.openai.com/codex/skills/) y [OpenCode](https://opencode.ai/docs/skills/). Abrir la raíz del repositorio en cada entorno y comprobar la activación con un pedido de prueba. Si falla, revisar versión, permisos y rutas antes de duplicar archivos. Mantener intacta la skill existente de especificaciones.
2. **Referencias y entrevista (RF-1 a RF-4, RF-8).** Para videos, proponer FFmpeg para extraer vistas representativas con marcas de tiempo. Descartar vistas repetidas o borrosas. Para imágenes y entradas mixtas, identificar caras visibles, escala, zonas ocultas y contradicciones. Registrar cada medida en mm con su origen y estado. Aplicar el modo elegido y pedir de a una las medidas faltantes, indicando puntos de medición. Si falta una cota crítica, dejar pendiente el encaje. Evitar inferir profundidad exacta de una sola vista.
3. **Primer recorrido y extensiones (RF-7, RF-9, RF-10).** Empezar por un soporte acotado en FreeCAD mediante una macro Python parametrizada. Repetir el recorrido con una figura orgánica en Blender mediante su API Python. Usar la función predominante de la pieza para elegir el motor. Si el motor requerido falta, informar qué se necesita y conservar la propuesta. Revisar en la aplicación elegida con rotación y zoom. No ejecutar código adjunto a las referencias.
4. **Iteración y entrega (RF-5 a RF-7, RF-9).** Para casos sencillos con datos completos, generar directamente el modelo. En los complejos, presentar la vista previa y registrar la aprobación antes del cierre. Mantener la última versión aceptada separada de la candidata en el espacio local. Generar solo las vistas o archivos pedidos. Por ejemplo, entregar el editable FCStd o BLEND si se solicita, o un STL para una prueba de impresión. Reabrir el archivo exportado, cotejar escala y dimensiones y verificar el laminado en Creality Print cuando corresponda.
5. **Revisión técnica (RF-11 y RF-12).** Comprobar sólidos cerrados o mallas con bordes abiertos, normales y dimensiones. Revisar posibles voladizos, paredes finas y soportes según el perfil disponible. Localizar cada hallazgo y distinguir defecto demostrado de riesgo pendiente. Presentar alternativas con sus efectos y conservar el original hasta que Rodrigo autorice un cambio concreto.
6. **Evaluación económica (RF-13 y RF-14).** Comparar alternativas viables para el mismo pedido. Registrar perfil, material, gramos, horas y fuente del laminado, incluyendo soportes y purgas cuando corresponda. Separar estimaciones de mediciones. Proponer como indicador provisional (ingreso del pedido menos costos atribuibles) dividido por las horas de máquina del pedido. Documentar moneda, fecha, supuestos y partidas para evitar duplicaciones. No fijar tarifas ni criterios contables en esta skill. Sin costos suficientes, precio u horas positivas comparables, dejar el indicador pendiente. Respetar las prioridades de la constitución.

## Riesgos y precauciones

Una vista previa o un laminado correcto no validan resistencia, tolerancias ni encaje físico. Registrar por separado la evidencia física de Rodrigo. Proteger la privacidad de las referencias. No generar paquetes completos por defecto ni modificar un diseño aprobado al sugerir mejoras.

## Estrategia de pruebas

Ejecutar en ambos entornos al menos un caso por categoría. Incluir soporte acotado con fotos, figura orgánica con video, producto personalizado con entradas mixtas, réplica con zona oculta y diseño original con restricciones. Aplicar los criterios de cada categoría de la especificación.

| RF | Prueba | Resultado esperado | Evidencia prevista |
|---|---|---|---|
| 1, 2 | Revisar los cinco casos y ocultar una cara en la réplica | Modelo cuando haya datos suficientes, incertidumbre explícita en la zona oculta | Referencias autorizadas y comparación de vistas |
| 3, 4, 8 | Probar los cuatro modos, omitir un diámetro de encaje y después confirmarlo | Pregunta concreta sin repetir datos, escala trazable, espera de confirmación en precisión y encaje sin validar físicamente | Registro de medidas y diálogo |
| 5, 6, 7 | Contrastar pieza simple, revisión compleja y entrega final | Sin archivos superfluos ni cierre prematuro. Archivo de impresión laminable cuando se solicite | Lista de archivos, aprobación y vista del laminado |
| 9, 10 | Abrir soporte y figura desde cada agente. Pedir vistas adicionales por separado | FreeCAD para el soporte y Blender para la figura, con rotación y zoom | Registro de selección y revisión visual |
| 11, 12 | Introducir una abertura conocida en una copia de prueba y rechazar una mejora antes de aceptar otra | Ubicación correcta del defecto, original intacto y solo cambios aprobados | Comparación de versiones |
| 13, 14 | Comparar dos variantes con datos de prueba, recalcular y luego retirar el precio. Añadir una variante más rentable que exceda el ancho máximo del pedido | Indicador reproducible con datos completos y pendiente al faltar el precio. Variante fuera de medida excluida | Cálculo, fuentes y supuestos |

Registrar resultados por entorno y requisito en validation.md durante la ejecución. Estado inicial de todas las pruebas funcionales **NO EJECUTADO**.

## Dependencias

Consultar las [tareas y dependencias](tasks.md). Verificar primero detección de la skill y disponibilidad de cada motor. Las pruebas de imágenes pueden avanzar sin el extractor de video. Para recomendaciones específicas de la K2 Pro, usar únicamente los datos confirmados de la [SPEC-001](../001-ficha-e-inventario/spec.md) y del perfil real. Las pruebas económicas pueden usar datos de prueba claramente identificados mientras falten costos reales.
