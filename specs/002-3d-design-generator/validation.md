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
