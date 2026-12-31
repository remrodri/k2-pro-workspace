# Tareas — SPEC-002 · Diseño 3D desde imágenes y videos

[Especificación](spec.md) y [plan técnico](plan.md) aprobados el 2026-12-30. T1 completada. T2 completada. T3 completada. T4 completada. T5 a T12 pendientes.

Ejecutar una tarea autorizada por vez. Antes de comenzar, confirmar sus dependencias y preparar la prueba indicada. Registrar en validation.md el identificador de tarea, los RF, el entorno, la fecha, el resultado observado y la evidencia. Marcar **NO EJECUTADO** si falta una prueba y documentar el bloqueo. Evitar datos privados y archivos voluminosos en Git.

T1 termina con el diagnóstico, aunque falte una herramienta. Para cada tarea posterior comprobar que sus recursos estén disponibles. T5 puede avanzar sin video y T11 puede usar datos de prueba sin esperar un laminado real.

- [x] T1. Verificar el entorno local. RF: RF-1, RF-9, RF-10. Depende de: ninguna.
  - Prueba: Consultar versiones y disponibilidad de Codex, OpenCode, Python, FreeCAD, Blender, FFmpeg y Creality Print. Comprobar los intérpretes de ambos motores y la entrada visual de Codex con una imagen de prueba autorizada. Rodrigo excluyó la prueba visual de OpenCode de T1.
  - Hecho cuando: Cada comprobación tiene resultado o bloqueo reproducible. Identificar qué tareas pueden avanzar. No instalar durante el diagnóstico.
  - Evidencia: [Validación de T1](validation.md). Inventario sin rutas personales y resultados por agente y motor.

- [x] T2. Crear la entrada compartida. RF: RF-1, RF-10. Depende de: T1.
  - Prueba: Abrir la raíz del proyecto en ambos agentes y solicitar un diseño desde una referencia.
  - Hecho cuando: Ambos detectan la misma entrada .agents/skills/3d-design-generator/SKILL.md sin duplicarla ni alterar spec-generator.
  - Evidencia: validation.md, apartado T2. Ruta relativa y registro de activación por agente.

- [x] T3. Analizar imágenes. RF: RF-1, RF-2. Depende de: T2.
  - Prueba: Usar fotos autorizadas con una cara oculta, una escala conocida y dos vistas contradictorias.
  - Hecho cuando: Se identifican vistas, origen, escala, zonas desconocidas y discrepancias sin inventar medidas.
  - Evidencia: [Validación de T3](validation.md). Tabla de referencias y observaciones.

- [x] T4. Procesar video y entradas mixtas. RF: RF-1, RF-2. Depende de: T3.
  - Prueba: Usar FFmpeg localmente con un video que contenga cuadros borrosos y repetidos. Repetir con una foto adicional.
  - Hecho cuando: Las vistas útiles conservan marcas temporales y se contrastan con la foto. Solo se comparten referencias autorizadas.
  - Evidencia: validation.md, apartado T4. Selección de fotogramas y motivos de descarte.

- [ ] T5. Aplicar los cuatro modos y la entrevista. RF: RF-2, RF-3, RF-4, RF-8. Depende de: T3.
  - Prueba: Probar los modos automático, proporcional, precisión y creativo con un diámetro de encaje ausente y luego confirmado.
  - Hecho cuando: Se recomienda un modo y se permite elegir otro. Cada pregunta explica qué medir, dónde y para qué. En automático se declaran supuestos, en proporcional se solicita una referencia con unidad, en precisión se espera la confirmación de la cota crítica antes de modelar y en creativo se respetan las medidas indicadas. Se pregunta de a una, sin repetir datos. Se distinguen cotas en mm, estimaciones y encajes sin verificar.
  - Evidencia: validation.md, apartado T5. Diálogo y tabla de cotas por modo.

- [ ] T6. Modelar un soporte paramétrico con FreeCAD. RF: RF-1, RF-7, RF-9, RF-10. Depende de: T5.
  - Prueba: Solicitar desde cada agente un soporte sencillo con taladros acotados. Probar también la ausencia del motor mediante una ruta de prueba.
  - Hecho cuando: La skill selecciona FreeCAD sin entrevista redundante. La macro genera un sólido editable cuyas cotas cumplen las tolerancias acordadas. Se puede girar y ampliar. Si falta el motor, se informa el bloqueo.
  - Evidencia: validation.md, apartado T6. Medidas, selección y vista del soporte.

- [ ] T7. Modelar una figura orgánica con Blender. RF: RF-1, RF-7, RF-9, RF-10. Depende de: T5.
  - Prueba: Solicitar una figura desde ambos agentes y comprobar la silueta frente a las referencias.
  - Hecho cuando: La skill selecciona Blender, genera una figura editable mediante su API Python y permite girar y ampliar la vista. La revisión identifica los detalles pendientes.
  - Evidencia: validation.md, apartado T7. Selección, vista y comparación con referencias.

- [ ] T8. Gestionar revisiones y entregas mínimas. RF: RF-5, RF-6, RF-7, RF-9. Depende de: T6, T7.
  - Prueba: Pedir por separado una vista previa, un render, una vista acotada, una comparación y una entrega editable. Corregir un caso complejo antes del cierre.
  - Hecho cuando: Cada etapa entrega solo lo pedido. El diseño complejo conserva la última versión aceptada y espera aprobación antes de la entrega final.
  - Evidencia: validation.md, apartado T8. Lista de entregables, versiones y decisión de Rodrigo.

- [ ] T9. Detectar defectos y controlar cambios. RF: RF-11, RF-12. Depende de: T8.
  - Prueba: Introducir una abertura conocida en una copia. Rechazar una mejora y autorizar otra.
  - Hecho cuando: Se localiza el defecto y se distinguen riesgos de impresión de fallos comprobados. Las alternativas explican ventajas y costos. El rechazo conserva el original y solo se aplica el cambio autorizado.
  - Evidencia: validation.md, apartado T9. Hallazgos y comparación antes y después.

- [ ] T10. Verificar la exportación para impresión. RF: RF-5, RF-6, RF-11. Depende de: T9.
  - Prueba: Exportar un modelo de cada motor en el formato solicitado, reabrirlo y laminarlo en Creality Print con el perfil identificado.
  - Hecho cuando: Se conservan escala y dimensiones. Se documentan soportes, purgas cuando correspondan y limitaciones. El laminado no acredita resistencia ni encaje físico.
  - Evidencia: validation.md, apartado T10. Cotas y resumen del laminado por motor.

- [ ] T11. Comparar alternativas técnicas y económicas. RF: RF-12, RF-13, RF-14. Depende de: T5.
  - Prueba: Recalcular dos variantes del mismo pedido con datos de prueba. Repetir sin precio, sin costos suficientes y con cero horas. Agregar una variante de mayor beneficio por hora que exceda el ancho máximo del pedido y verificar que quede excluida de la recomendación.
  - Hecho cuando: Solo se priorizan opciones viables según seguridad y requisitos del pedido. El beneficio por hora se reproduce con fuentes, fecha, moneda, unidades y supuestos. Con datos insuficientes queda pendiente.
  - Evidencia: validation.md, apartado T11. Comparación reproducible y casos incompletos.

- [ ] T12. Validar el flujo completo en ambos agentes. RF: RF-1, RF-2, RF-3, RF-4, RF-5, RF-6, RF-7, RF-8, RF-9, RF-10, RF-11, RF-12, RF-13, RF-14. Depende de: T4, T10, T11.
  - Prueba: Ejecutar en cada entorno los cinco casos de la especificación con fotos, video y entradas mixtas. Reutilizar evidencias anteriores cuando correspondan a la misma versión. Someter la implementación de la skill a revisión independiente, registrar hallazgos en audit.md, corregirlos y repetir las pruebas afectadas antes de la auditoría final.
  - Hecho cuando: Un auditor final independiente emite un dictamen favorable sobre la versión candidata, sin bloqueos abiertos y con regresiones comprobadas. Los diez recorridos cumplen los criterios por categoría y cada RF cuenta con evidencia en ambos entornos. Los fallos o pruebas pendientes impiden cerrar la tarea.
  - Evidencia: validation.md, apartado T12. Matriz por agente, categoría y RF con resultados observados y revisión de Rodrigo.
