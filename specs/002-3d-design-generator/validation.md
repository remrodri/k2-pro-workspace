# Validación de SPEC-002 · T1

2026-12-30 · Windows · Base 25d81db · RF-1, RF-9 y RF-10 · Diagnóstico de disponibilidad.

**Diagnóstico completado.** Rodrigo excluyó la prueba visual de OpenCode de T1. La implementación de la skill, la validación completa de los RF y la auditoría final siguen pendientes.

| Comprobación | Evidencia observada | Estado |
|---|---|---|
| Codex | codex --version devolvió 0.180.0-alpha.5.1 con avisos de permisos en archivos temporales. La sesión visual leyó 00:00:00.400 y el número 2 sobre barras de colores. | Verificado en esta sesión |
| OpenCode | Desktop 1.1.1 según metadatos. El ejecutable CLI indica 1.4.4 en Windows y devuelve opencode v2.7.0 con --version. | Arranque CLI verificado con directorios temporales |
| OpenCode visual | El CLI normal no pudo escribir opencode.log. Con XDG_DATA_HOME, XDG_STATE_HOME, XDG_CACHE_HOME y XDG_CONFIG_HOME temporales, el intento con test.png falló con ENOTFOUND opencode.ai. | Omitida por decisión de Rodrigo. Sin reintento pendiente |
| Python del sistema | python --version devolvió 3.15.3. | Verificado |
| FreeCAD | Python interno 3.13.18 importó FreeCAD 26.3.0 y Part. Part.makeBox(1,2,3).Volume devolvió 6.0. | Verificado |
| Blender | 5.3.1 en segundo plano con configuración de fábrica y autoejecución deshabilitada. Python 3.13.13 importó bpy y leyó una malla inicial. | Verificado |
| FFmpeg y FFprobe | Ambos 9.1 full_build. Video FFV1 generado y leído a 320 × 240, duración 1 s. Extracción PNG exitosa. | Verificado por ruta completa |
| Creality Print | Ejecutable localizado en la carpeta de versión 7.3, metadato de archivo 6461. | Presencia verificada. Laminado NO EJECUTADO |

## Reproducción del control visual

Desde una carpeta temporal vacía, usar los ejecutables de la instalación WinGet por ruta completa si la sesión no los reconoce por nombre.

~~~powershell
ffmpeg -f lavfi -i "testsrc2=size=320x240:rate=5:duration=1" -c:v ffv1 test.mkv
ffprobe -v error -show_entries stream=width,height,codec_name -show_entries format=duration test.mkv
ffmpeg -ss 0.4 -i test.mkv -frames:v 1 test.png
~~~

Adjuntar el PNG a Codex y pedir la marca temporal y los colores sin revelar la respuesta. Se esperan 00:00:00.400 y franjas roja, verde, amarilla, azul, magenta y cian.

## Próximo paso

T2 puede comenzar con la entrada compartida. Para cerrar T2 hay que verificar la activación en ambos agentes. Sin cambios de configuración, instalaciones ni acciones físicas.

## T2 · Entrada compartida · 2026-12-30

RF-1 y RF-10, detección de la entrada únicamente. Resultado favorable para T2.

- Codex app-server, skills/list desde la raíz con recarga forzada. Entrada .agents/skills/3d-design-generator/SKILL.md habilitada, sin errores de catálogo.
- OpenCode CLI en modo standalone, petición de un soporte desde una foto. Un proveedor simulado en localhost solicitó explícitamente la herramienta skill con el identificador 3d-design-generator. La prueba aislada falló. Al ejecutarla con acceso al proyecto devolvió el contenido de la entrada compartida, incluida la referencia a SPEC-002.
- La detección en Codex y la carga explícita en OpenCode no acreditan selección automática por un modelo real, análisis visual ni generación de geometría. Esas pruebas quedan pendientes.

## T3 · Análisis de imágenes · 2026-12-30

RF-1 y RF-2. Prueba en Codex. Ejecutar desde esta carpeta python tests/generate-views.py con la ruta de una carpeta nueva como argumento. Las tres imágenes son sintéticas. Las dos primeras representan la misma pieza con el ancho horizontal y un patrón naranja de 20 mm en el plano de cada vista. La tercera es un control independiente.

| Origen | Vista declarada | Escala | Observación | Pendiente |
|---|---|---|---|---|
| frente.png | Frontal | 20 mm / 100 px | Contorno rectangular de 300 px de ancho, estimación de 60 mm | Cara posterior y profundidad del círculo |
| superior.png | Superior | 20 mm / 100 px | Ancho de 250 px, estimación de 50 mm | Conflicto con la frontal |
| sin-escala.png | Sin orientación confirmada | Desconocida | Ancho de 210 px | Dimensión física desconocida |

Inspección visual de los PNG y recuento de píxeles azules en la fila 40 y naranjas en la 205. La diferencia de 10 mm queda abierta. Pedir el ancho exterior entre los bordes izquierdo y derecho. No asumir que el círculo atraviesa la pieza.

### Fotografías reales · 2026-12-30

Rodrigo aportó tres fotos en esta conversación y declaró 10 cm de altura (100 mm) y 2 cm de grosor (20 mm). Se interpretan provisionalmente como altura del lateral en posición de uso y espesor del panel. Falta confirmar los extremos de medición. Referencias en orden de envío, sin copiar los originales al repositorio.

| Referencia | Vista y rasgos visibles | Escala y límites |
|---|---|---|
| R1 · 541f2212 | Cara interior oblicua. Panel oscuro con esquinas redondeadas, ranuras paralelas y cinco alojamientos circulares libres más una varilla en la sexta posición aparente. | La mano oculta parte del contorno. Profundidad, diámetro y separación de centros desconocidos. |
| R2 · 48710964 | Exterior del lateral montado, con franja superior lisa y relieves horizontales. No se ven aberturas exteriores en la zona correspondiente. | La perspectiva impide usar la relación ancho/alto como medida directa. Los alojamientos podrían ser ciegos, sin confirmación. |
| R3 · 23ab3f93 | Vista parcial desde arriba de las varillas paralelas y el canto del lateral. | El recorte impide medir el largo completo o determinar el sistema de retención. |

Las vistas son compatibles con un soporte de seis varillas. No se identifican cotas contradictorias entre las fotos. La diferencia de 10 mm pertenece exclusivamente al control sintético. No se asignó escala uniforme en mm/px ni se extrapolaron medidas entre planos. Antes de dimensionar encajes, pedir el diámetro exterior de una varilla en la zona de inserción.

Resultado de T3 satisfactorio para el análisis visual en Codex con referencias reales y el control sintético de discrepancias. Quedan sin validar el ajuste físico y la generación de geometría. La validación integral de RF-1 y RF-2 corresponde a T12.

## T4 · Video y entradas mixtas · 2026-12-30

RF-1 y RF-2. Video de repisa modular aportado por Rodrigo (L_ESJ_dwAwg). FFprobe registró 1080 × 1920, 60 fps y 39,733 s. Inspección local en Codex cada dos segundos y ampliación del montaje. El extractor de la skill recibió 3, 4.5, 4.501, 10, 12, 14, 24, 26 y 38 segundos. Generó ocho JPG y vistas.csv. Las dos solicitudes próximas a 4,5 s identificaron el mismo cuadro 270.

| Tiempo y cuadro | Selección y contraste |
|---|---|
| 3 s · 180 | Se introducen varillas en el lateral, coherente con R1. |
| 4,5 s · 270 | Seis varillas en fila, confirma el recuento inferido en R1. |
| 10 s · 600 | Vista del conjunto invertido. No usar para medir el lateral por oclusión. |
| 12 s · 720 | Descartado para geometría por desenfoque y manos en primer plano. |
| 14 s · 840 | Ranuras compatibles con R2 y dos apoyos transparentes en el canto inferior. |
| 24 s · 1440 | Detalle de montaje inferior junto a las varillas. No permite deducir el mecanismo de fijación. |
| 26 s · 1560 | Módulo bajo la cubierta. Sirve para identificar el uso del espacio. |
| 38 s · 2280 | Conjunto montado con varillas expuestas, compatible con R3. |

En la muestra general se descartó la vista de 18 s para geometría por repetir el detalle de 16 s sin aportar otro ángulo útil del lateral. Los descartes visuales los realizó el agente. Las fotos y el video no determinan diámetro, paso ni profundidad de inserción. Los 100 y 20 mm siguen siendo medidas declaradas. Resultado favorable para T4 en Codex. El material audiovisual se procesó localmente.

## T8 · Prueba parcial de vistas acotadas bajo demanda

RF-5, RF-6 y RF-9. FreeCAD 26.3 procesó lateral.step con cortes Y=1 y X=13,75 mm. El HTML contiene 17 cotas incluidas seis de Ø21,5. Con una coordenada alterada a 61,123 mm rechazó la entrada por falta de vértice. Node verificó ocultación global, restauración y selección de un grupo con DOM simulado. Revisión visual de la nueva presentación y prueba en ambos agentes pendientes. T8 sigue abierta.
