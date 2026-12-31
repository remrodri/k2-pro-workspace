# SPEC-002 — Diseños 3D a partir de imágenes y videos

Aprobada · 2026-12-30 · Entrevista completada (6 de 6)

## Contexto y objetivo
Reconstruir la capacidad de generar modelos para impresión 3D desde referencias visuales en OpenCode y Codex. Nombre propuesto de la skill: 3d-design-generator.

## Usuarios / actores
Rodrigo, diseñador y operador de la Creality K2 Pro Combo A.

## Historias de usuario
- H1. Como operador quiero obtener un modelo tridimensional a partir de imágenes, videos o ambos para preparar su impresión.

## Requisitos verificables (EARS)
- RF-1. CUANDO el operador aporte referencias suficientes, la skill generará un modelo 3D para la categoría solicitada. Las cinco categorías confirmadas son piezas mecánicas y repuestos, objetos decorativos y figuras, productos personalizados, réplicas de objetos físicos y diseños originales inspirados en referencias.
- RF-2. SI las referencias no permiten determinar una dimensión o una zona oculta, la skill identificará la incertidumbre y distinguirá las estimaciones de las medidas confirmadas.

- RF-3. CUANDO falten medidas, la skill recomendará un modo según el uso de la pieza y permitirá elegir entre los cuatro modos siguientes.

| Modo | Comportamiento |
|---|---|
| Automático | Estimar las dimensiones y declarar los supuestos del prototipo. |
| Proporcional | Solicitar una medida de referencia con unidad y estimar las demás dimensiones que permita inferir la perspectiva. |
| Precisión | Solicitar las cotas necesarias antes de modelar y esperar la confirmación de las medidas críticas para el encaje. |
| Creativo | Permitir cambios de forma y proporción, respetando las medidas indicadas por el operador. |

- RF-4. SI falta una cota crítica de una pieza funcional, la skill la solicitará y evitará presentar el encaje como verificado en cualquier modo.

- RF-5. CUANDO se revise un borrador, la skill generará solo lo necesario para la prueba o decisión actual. Una vista previa puede bastar para revisar la forma.
- RF-6. CUANDO se pase en limpio el diseño o se solicite una entrega específica en cualquier etapa, la skill generará los archivos necesarios para ese uso. Los formatos adicionales, planos, renders y documentación dependerán del pedido. No habrá un paquete completo obligatorio.

- RF-7. CUANDO una pieza sencilla esté suficientemente definida, la skill podrá generar el diseño directamente. Para diseños complejos, presentará una vista previa, incorporará las correcciones y esperará la aprobación del operador antes de pasar en limpio.
- RF-8. SI faltan datos necesarios para avanzar, la skill hará una entrevista breve, de una pregunta por vez, sin repetir información confirmada. Según el caso, consultará el uso, las medidas con sus unidades, los puntos de referencia, los encajes, las holguras o el material. Al pedir una medida indicará entre qué puntos tomarla y para qué se necesita.

- RF-9. CUANDO se revise un modelo 3D, la skill permitirá inspeccionarlo con rotación y zoom en la aplicación de diseño seleccionada. Según la necesidad, ofrecerá renders, vistas técnicas con medidas o comparación con las referencias originales.

- RF-10. CUANDO se genere un diseño desde OpenCode o Codex, la skill seleccionará automáticamente FreeCAD si predominan las cotas, los encajes o las relaciones paramétricas, o Blender si predomina el modelado orgánico o artístico.

- RF-11. CUANDO se evalúe un diseño, la skill revisará la geometría y los posibles problemas de impresión. Identificará la zona afectada y distinguirá los defectos comprobados de los riesgos que requieren pruebas.
- RF-12. CUANDO detecte oportunidades de mejora, la skill propondrá alternativas de diseño, resistencia, material, orientación o soportes según corresponda. Explicará las ventajas y desventajas y esperará la aprobación de Rodrigo antes de modificar el diseño.
- RF-13. CUANDO se comparen alternativas de producción, la skill evaluará consumo, tiempo de máquina, costo y viabilidad comercial. Entre opciones que respeten la seguridad y los requisitos del pedido, priorizará el beneficio por hora de máquina.
- RF-14. SI faltan datos para la comparación, la skill identificará los faltantes y limitará sus conclusiones a lo justificable. Indicará fuentes, unidades, fechas y supuestos de cada estimación. Sin precio de venta, costos y tiempo suficientes, dejará pendiente el beneficio por hora.

## Requisitos no funcionales
El flujo debe poder utilizarse en OpenCode y Codex. Respetar la privacidad de las referencias.

## Casos límite
Una fotografía sin escala puede aportar proporciones sin determinar las medidas reales. Una vista exterior puede ocultar encajes internos.

## Fuera de alcance
Quedan fuera de esta versión el envío automático a la impresora y el desarrollo de un visor web propio. El visor podrá evaluarse en una fase posterior.

## Criterios de finalización

Probar las cinco categorías en OpenCode y Codex. Incluir imágenes, videos y entradas mixtas. Para cada caso, acordar las condiciones concretas antes de evaluarlo.

| Categoría | Qué comprobar |
|---|---|
| Piezas mecánicas | Las cotas críticas coinciden con las confirmadas dentro de las tolerancias acordadas. El encaje físico requiere prueba aparte. |
| Objetos decorativos | Rodrigo acepta la silueta y los detalles en la vista previa. |
| Productos personalizados | El contenido, tamaño y ubicación de cada personalización coinciden con el pedido. |
| Réplicas | Comparar vistas equivalentes e identificar las zonas reconstruidas por estimación. |
| Diseños originales | Revisar con Rodrigo los rasgos solicitados y las variaciones propuestas. |

- **RF-1 a RF-4.** Probar los cuatro modos con medidas incompletas y verificar que se distingan estimaciones y cotas críticas pendientes.
- **RF-5 a RF-8.** Comparar entregas de revisión, prueba y cierre con lo solicitado. Una pieza sencilla con datos completos debe avanzar sin preguntas redundantes. Un encaje desconocido exige pedir la medida. Un diseño complejo requiere aprobación antes del cierre.
- **RF-9 y RF-10.** Desde ambos entornos, revisar un soporte con taladros acotados en FreeCAD y una figura orgánica en Blender. Probar rotación, zoom y vistas opcionales por separado.
- **RF-11 y RF-12.** Introducir un defecto conocido en un modelo de prueba, localizarlo y verificar que rechazar una propuesta conserve el diseño. Al aprobarla, comprobar que solo se apliquen los cambios autorizados.
- **RF-13 y RF-14.** Comparar dos variantes con datos de prueba identificados y reproducir los cálculos con los mismos supuestos. Retirar el precio de venta y comprobar que la rentabilidad quede pendiente.
- Para entregas de impresión, abrir y laminar el modelo en Creality Print. Registrar por separado las pruebas físicas y marcar las que no se hayan ejecutado.

## Dudas abiertas
Las cotas, tolerancias y condiciones comerciales dependerán de cada pedido. El operador deberá confirmarlas cuando correspondan.

## Aprobación
Rodrigo aprobó la SPEC-002 el 2026-12-30 y autorizó preparar el [plan técnico](plan.md).

Ajuste del 2026-12-30 solicitado por Rodrigo. La skill compara la viabilidad técnica y económica sin evaluar licencias. Se mantienen las reglas generales del proyecto.
