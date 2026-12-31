# SPEC-001 — Ficha e inventario técnico

**Aprobada · 2026-12-30**

## Contexto y objetivo
Registrar la configuración real de la Creality K2 Pro Combo A para saber qué capacidades se pueden considerar al evaluar un pedido y qué datos faltan por verificar.

### Datos declarados por Rodrigo el 2026-12-30
| Aspecto | Respuesta |
|---|---|
| Impresora | Operativa, con varias impresiones realizadas |
| Laminador | Creality Print |
| CFS | Instalado y operativo, con impresiones multicolor realizadas |
| Material utilizado | PLA |
| Calibraciones | Solo las automáticas de la impresora, sin resultados documentados |
| Perfiles | Originales de fábrica de Creality Print, sin modificaciones |

## Usuarios / actores
Rodrigo, propietario y operador.

## Historias de usuario
- H1. Como operador quiero consultar qué equipo y software tengo y qué datos faltan para preparar un pedido.

## Requisitos verificables (EARS)
- RF-1. CUANDO se consulte la ficha, EL INVENTARIO mostrará modelo, estado operativo, firmware, boquilla, cama, volumen de impresión, CFS, accesorios, laminador y versión, perfiles utilizados, materiales utilizados y calibraciones realizadas con sus resultados disponibles.
- RF-2. CUANDO se registre un dato, LA FICHA indicará fecha y procedencia, distinguiendo declaración del operador, referencia del fabricante y medición.
- RF-3. SI falta información o hay discrepancias, LA FICHA marcará el dato pendiente y conservará las fuentes disponibles.

## Requisitos no funcionales
La ficha debe ser legible en español y omitir credenciales e identificadores privados.

## Casos límite
Un accesorio incluido en el paquete puede no estar instalado. Haber impreso antes no demuestra una calibración validada.

## Fuera de alcance
Realizar calibraciones, cambiar configuraciones o certificar calidad comercial.

## Criterios de finalización
Todos los campos de RF-1 tienen un valor con procedencia y fecha o figuran como pendientes. Rodrigo revisa la ficha y las discrepancias quedan identificadas.

## Datos pendientes de verificación
- Versiones del firmware y de Creality Print.
- Boquilla, cama, volumen de impresión y demás accesorios instalados.
- Nombres de los perfiles utilizados y resultados de las calibraciones, si están disponibles.

## Aprobación
Rodrigo aprobó la SPEC-001 el 2026-12-30 y autorizó preparar el [plan técnico](plan.md).
