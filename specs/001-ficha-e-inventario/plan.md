# Plan técnico — SPEC-001 · Ficha e inventario técnico

Borrador del 2026-12-30 para la [especificación aprobada](spec.md). Verificaciones de la ficha pendientes de ejecución.

## Alcance y referencias a RF

Ampliar la [ficha existente](../../docs/printer/README.md) en español. Mantener un único inventario con los campos de RF-1, la procedencia de RF-2 y los pendientes de RF-3. Registrar las comprobaciones posteriores en validation.md junto a esta especificación.

## Materiales, recursos y condiciones iniciales

Partir de las seis respuestas fechadas en la entrevista. Usar la documentación oficial de Creality aplicable al modelo y los datos visibles del equipo y de Creality Print. Rodrigo realiza las verificaciones físicas. Basta una transcripción fechada si no se dispone de capturas.

## Procedimiento y alternativas descartadas

1. **Preparar la ficha (RF-1 y RF-2).** Conservar el contenido existente. Incluir por campo el valor, unidad cuando corresponda, estado, fecha, tipo de fuente y referencia. Trasladar lo declarado en la entrevista con su fecha original.
2. **Identificar equipo y software (RF-1 y RF-2).** Registrar por separado el modelo, estado operativo, firmware, boquilla, cama, volumen de impresión, CFS y accesorios. Consultar la versión instalada de Creality Print y los nombres de los perfiles empleados cuando haya registros disponibles. Distinguir un perfil seleccionado hoy de uno utilizado en una impresión anterior.
3. **Documentar el uso (RF-1 y RF-2).** Registrar materiales utilizados, calibraciones realizadas y resultados disponibles por separado. Conservar el PLA como material declarado. Si faltan resultados, dejar pendiente ese campo aunque conste la ejecución de la calibración.
4. **Contrastar fuentes (RF-2 y RF-3).** Para referencias del fabricante anotar enlace, modelo aplicable y fecha de consulta. Para mediciones existentes incluir método, unidad y fecha. Si dos fuentes discrepan, conservar ambas y señalar qué falta comprobar. Si no hay datos, marcar el campo como pendiente e indicar qué fuente permitiría resolverlo.
5. **Revisar con Rodrigo (RF-1 a RF-3).** Presentar la ficha y los pendientes juntos. Registrar fecha, observaciones y resultado de la revisión. Mantener visibles los campos sin resolver.

Se descarta completar la configuración instalada a partir de un catálogo. El contenido de un paquete puede diferir del equipo en uso. Se reutiliza la ficha actual para evitar mantener dos inventarios.

## Riesgos y precauciones

Trabajar en modo de consulta. Excluir cambios de configuración, calibraciones nuevas y certificaciones de calidad. Omitir credenciales e identificadores privados al transcribir datos y revisar cualquier captura antes de incorporarla.

## Estrategia de pruebas

| RF | Prueba | Resultado esperado | Evidencia prevista |
|---|---|---|---|
| RF-1 | Cotejar la ficha campo por campo con la especificación. | Todos los campos tienen valor o estado pendiente, incluidos los resultados de calibración. | Lista de campos revisados y enlace a la ficha. |
| RF-2 | Rastrear cada valor hasta su origen. | Cada dato tiene fecha, tipo de fuente y referencia. Los valores nominales se distinguen de las mediciones. | Relación entre filas y fuentes fechadas. |
| RF-3 | Revisar los datos ausentes y las discrepancias. Si no hay conflictos reales, ensayar un caso hipotético fuera de la ficha. | Los datos faltantes quedan pendientes. Ante conflicto se conservan ambas fuentes sin elegir un valor arbitrario. | Lista de pendientes y registro del caso, identificado como hipotético si corresponde. |
| Transversal | Revisar idioma, privacidad y conformidad de Rodrigo. | Ficha en español, sin datos privados y con revisión del propietario registrada. | Registro fechado de revisión. |

Para cada prueba anotar resultado observado y evidencia. Marcar **NO EJECUTADO** cuando no se haya comprobado. Una ficha revisada puede contener pendientes explícitos sin que esos valores se consideren validados.

## Dependencias

La preparación puede comenzar con la entrevista una vez definida la tarea correspondiente. La comprobación de la configuración depende de las fuentes disponibles. El cierre requiere revisar la cobertura de los tres requisitos y registrar la revisión de Rodrigo conforme a la [constitución](../../docs/constitution.md).

## Revisión preliminar v1.1

Nivel Light mientras el alcance siga siendo documental y sin acciones físicas. RF-1 a RF-3 tienen pruebas previstas. Al definir tareas, verificar la trazabilidad por campo y conservar los datos desconocidos como pendientes. Para cerrar, registrar una revisión independiente breve, la revisión de Rodrigo y las evidencias por RF. El plan sigue en borrador.
