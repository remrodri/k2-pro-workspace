# Memoria del proyecto

Última actualización: 2026-12-30.

## Confirmado por Rodrigo
- Modelo de impresora: Creality K2 Pro Combo A. El 2026-12-30 Rodrigo confirmó que está operativa y que ya realizó varias impresiones.
- Laminador actual confirmado por Rodrigo el 2026-12-30: Creality Print con perfiles originales de fábrica sin modificaciones.
- El 2026-12-30 Rodrigo confirmó que el CFS está instalado y operativo y que ya realizó impresiones multicolor. También confirmó que utilizó PLA y que solo realizó las calibraciones automáticas de la impresora. Los resultados aún no se documentaron.
- Nombre del repositorio: k2-pro-workspace (según ruta solicitada).
- Ruta local deseada: C:\Users\remrodri\Github\k2-pro-workspace.
- Metodología de referencia: Hello SDD de MoureDev, proporcionado como hello-sdd-main.zip.
- Alcance: gestión técnica y comercial de la impresión 3D.
- Preferencia por Markdown, agentes de IA, OpenCode y Git/GitHub.

## Entrevista constitucional completada (B, E, E con énfasis en B, D, D, D)
- Objetivo principal de construir un emprendimiento rentable.
- Modelo mixto de impresión bajo demanda, productos propios, modelos con licencia comercial y soluciones técnicas.
- Prioridades según producto y cliente, con énfasis en rentabilidad por hora de máquina.
- Control económico integral por etapas.
- Automatización avanzada con supervisión humana.
- Gobernanza estricta y evolutiva con memoria, decisiones registradas, agentes especializados y revisión periódica.

## Por confirmar

- Revisión del plan técnico de la SPEC-001.
- Configuración real del equipo, firmware, boquillas, versión de Creality Print, materiales disponibles y resultados de las calibraciones automáticas.
- Estrategia para archivos voluminosos y respaldo remoto.

## Estado y próxima acción
Rodrigo aprobó expresamente la [Constitución v1.0](docs/constitution.md) el 2026-12-30 para establecer las reglas del proyecto tras la entrevista. La v1.1 la sucedió el mismo día. Entrevista completada el 2026-12-30. Rodrigo aprobó la [SPEC-001](specs/001-ficha-e-inventario/spec.md) el 2026-12-30 para documentar la configuración real. El [plan técnico](specs/001-ficha-e-inventario/plan.md) está listo para revisión antes de definir tareas. No hay resultados técnicos recuperados del repositorio perdido.

El 2026-12-30 Rodrigo eligió las cinco categorías de la [SPEC-002](specs/002-3d-design-generator/spec.md) para OpenCode y Codex. En la segunda respuesta eligió cuatro modos seleccionables (automático, proporcional, precisión y creativo). En la tercera respuesta pidió entregas mínimas durante las pruebas y archivos según el caso al pasar en limpio o por pedido específico. En la cuarta respuesta eligió un flujo adaptable con entrevista sobre medidas y otros datos faltantes, generación directa para piezas sencillas bien definidas y revisión iterativa con aprobación final para diseños complejos. Al revisar la quinta respuesta, Rodrigo eligió la selección automática entre FreeCAD y Blender según el diseño, con revisión en la propia aplicación. Se mantienen los renders, vistas acotadas y comparación con referencias según el caso. El visor web propio queda como posible mejora futura. En la sexta respuesta eligió asistencia integral, con revisión de geometría e imprimibilidad, alternativas técnicas, optimización y evaluación comercial. Rodrigo aprueba las modificaciones antes de aplicarlas.

Rodrigo aprobó la SPEC-002 el 2026-12-30 para integrar el diseño desde referencias en OpenCode y Codex. El [plan técnico de la SPEC-002](specs/002-3d-design-generator/plan.md) fue aprobado por Rodrigo el 2026-12-30. Se definieron [12 tareas](specs/002-3d-design-generator/tasks.md) para implementar y verificar los 14 requisitos. El diagnóstico de T1 se registra más abajo. No se inició la implementación. El plan de la SPEC-001 sigue pendiente de revisión.

## Gobernanza · 2026-12-30

Rodrigo eligió la opción D para formalizar su ciclo de planificación, construcción, auditoría, corrección y auditoría final. La [constitución v1.1](docs/constitution.md) y el [flujo](docs/sdd-workflow.md) establecen roles, niveles y retrospectiva. SPEC-001 queda en Light por su alcance documental. SPEC-002 queda en Standard. Consultar su [auditoría de planificación](specs/002-3d-design-generator/audit.md).

Por indicación de Rodrigo, RF-13 y T11 evalúan viabilidad económica y técnica sin control de licencias por la skill. Se prueba la exclusión de una variante rentable fuera de las dimensiones solicitadas. T1 se diagnosticó el 2026-12-30. Véase el registro siguiente.

## Diagnóstico de T1 · 2026-12-30

[Resultados de T1](specs/002-3d-design-generator/validation.md). Blender, FreeCAD y FFmpeg respondieron. Codex leyó el fotograma. La prueba visual de OpenCode se omitió por decisión de Rodrigo para T1. T2 completada el 2026-12-30. Entrada compartida detectada por Codex y cargada expresamente en OpenCode con proveedor local simulado. T3 completada el 2026-12-30 con imágenes sintéticas y tres fotos aportadas por Rodrigo. Altura declarada de 100 mm y grosor de 20 mm para este caso. Diámetro de varilla pendiente. T4 completada con el video de la repisa modular. Se confirman seis varillas a los 4,5 s. Próxima tarea T5.

## Repisa modular · 2026-12-30

Rodrigo eligió un encaje ajustado y desmontable para las seis varillas, para poder retirar y volver a colocar cada una a mano. La lectura de la foto del calibre se estima en 21,3 mm. Falta confirmar el diámetro exterior en la zona de inserción y validar la holgura antes de definir los alojamientos.

### Repisa modular · Separación provisional

Rodrigo eligió estimar la separación según el video. A 4,5 s los centros aparentes de las primeras varillas distan unos 125–130 px y el diámetro aparente ronda 85–90 px. A 14 s, cerca de la unión, el paso aparente ronda 190–200 px para un diámetro de unos 120–125 px. La perspectiva impide obtener una cota exacta. Se propone un paso cercano a 1,56 diámetros. Para Ø 21,3 mm provisional, usar 12 mm libres, paso 33,3 mm y ancho ocupado 187,8 mm sin márgenes. Revisar al confirmar diámetro y márgenes. La holgura de encaje es independiente.

Rodrigo eligió la opción A para el lateral de la repisa. Dimensiones exteriores de diseño de 200 mm de ancho × 100 mm de alto × 20 mm de espesor. Con seis varillas de diámetro provisional 21,3 mm y 12 mm libres, quedan 6,1 mm por extremo hasta la superficie de la varilla. Primer y último centro a 16,75 mm de su borde respectivo. Recalcular el material restante al definir el diámetro real de los alojamientos.

### Repisa modular · Prototipo anterior y fijación de accesorios · 2026-12-30

- Rodrigo eligió alojamientos ciegos de 17 mm en la cara interior. El panel de 20 mm deja 3 mm nominales de fondo. Mantener lisa la franja posterior de los alojamientos, sin rieles ni rebajes. Esta cota es de diseño y no acredita resistencia.
- Rodrigo confirmó que las ranuras son rieles funcionales para seguros de accesorios. Las fotos 1 a 3 del prototipo azul muestran seis niveles de rieles en ambas caras debajo de la franja superior. La muestra tiene dos alojamientos visibles. El lateral completo previsto conserva seis varillas.
- La foto 4 muestra un seguro con dos pestañas en rieles contiguos. Según Rodrigo el ajuste se hace por presión al apretar la tuerca. El paso entre rieles debe coincidir con la separación de las pestañas. No confundirlo con el paso de las varillas.
- Pendientes de medición en el prototipo el paso, sección y profundidad de los rieles, espesor central entre canales opuestos, geometría del seguro y rosca. Se ven hilos en varias aberturas. Comprobar el deslizamiento y el bloqueo físico antes de validar el conjunto.
- Rodrigo informó 3 mm al consultar el paso de los rieles. La proporción visual del prototipo sugiere verificar si midió la abertura de un riel o el paso entre dos. No fijar la cota en el modelo hasta aclarar los extremos.
- Rodrigo pidió radios concéntricos en ambas esquinas superiores del perfil frontal. Radio exterior = diámetro del alojamiento / 2 + margen común superior y lateral. Centrar cada arco en su alojamiento extremo. Ejemplo provisional con Ø 21,3 mm y margen de 3 mm, R 13,65 mm y paso 34,54 mm. Sustituye la distribución anterior si se adopta ese margen. Recalcular al definir la holgura. La pared posterior es independiente.
- Rodrigo confirmó que el seguro entra por el extremo lateral y se desliza por dos rieles contiguos antes de fijarlo por presión con la tuerca. Ambos canales necesitan una entrada libre en el mismo extremo. Pendiente definir si el extremo opuesto queda abierto o lleva tope. La lectura anterior de 3 mm del riel fue descartada por Rodrigo.
- Rodrigo confirmó que los dos ganchos en L apuntan hacia abajo. Se corrige la interpretación inicial del croquis. Cada gancho debe enganchar detrás del labio inferior de su propio riel. El ajuste central queda entre ambos. En la segunda vista los seis rieles abren a la izquierda y terminan antes del canto derecho. Falta confirmar la orientación respecto del frente del escritorio. Croquis conceptual sin escala.
- Foto 587c3301 del prototipo anterior, seguro desmontado junto al canto. Se observa una perilla estriada azul y un vástago central. El material de la rosca interna no es visible. Evaluar un canal con retención inferior. El perfil y las holguras quedan pendientes de medición y prueba.
- Rodrigo priorizó el soporte lateral y dejó el seguro para después. Eligió 0,20 mm de holgura diametral (0,10 mm por lado). Con varilla provisional de 21,30 mm resulta un alojamiento de Ø 21,50 mm. Si se adoptan márgenes superior y laterales de 3 mm, el radio exterior concéntrico será 13,75 mm, el paso 34,50 mm y el material entre perforaciones 13 mm. Pendiente comprobar el encaje físico.
- Rodrigo eligió transiciones interiores de 45° para los rieles. Si la rampa empieza detrás del labio de 1,5 mm y ocupa la profundidad restante de los 4 mm propuestos, hay 2,5 mm de recorrido y de desnivel. Para pasar de 3 a 6 mm con una sola rampa de 45° se requieren al menos 4,5 mm de profundidad total. Pendiente definir la sección y validar la impresión.
- Rodrigo confirmó rieles de 5 mm de profundidad por cara, abiertos por detrás y cerrados por delante con un tope de 3 mm. Se reemplaza la propuesta de 4 mm. Sobre 200 mm de longitud, cada canal mide 197 mm. En 20 mm de espesor quedan 10 mm entre canales opuestos. Con labio de 1,5 mm y rampa de 45° para ampliar de 3 a 6 mm, quedan 0,5 mm a altura completa. Verificar la sección en probeta.
- [Repisa modular v0.1](projects/repisa-modular/README.md). Para la primera probeta se eligió el perfil recto de 90° con los canales verticales y el tope cerrado sobre la cama. La variante a 45° queda para comparar. Validación física pendiente.
- Lateral completo v0.2 guardado en projects/repisa-modular. Rieles elevados 2,5 mm para conservar 3 mm de base. Parámetros provisionales y controles en README.md del proyecto. Pendiente validación física.
- Rodrigo solicitó planos con cotas ocultables bajo demanda. Se agregó scripts/planos.py a la skill 3d-design-generator y un ejemplo de dos cortes STEP en projects/repisa-modular. Avance parcial de T8, sin cambiar la secuencia de tareas pendientes.
