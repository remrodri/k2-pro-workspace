# Repisa modular · Probeta de riel v0.1

Caso de diseño de la [SPEC-002](../../specs/002-3d-design-generator/spec.md) a partir del prototipo y referencias de Rodrigo. Geometría generada localmente en FreeCAD. Uso interno del proyecto.

Primera prueba elegida: perfil recto de 90° con retención inferior. Usar outputs/probeta-riel-vertical.stl con el extremo cerrado sobre la cama. Mide 20 × 25 × 32 mm. Dos canales por cara, abertura de 3 mm, altura interior de 6 mm, profundidad de 5 mm, labio de 1,5 mm, paso de 11 mm y tope de 3 mm.

Desde esta carpeta ejecutar rails.py y después orient.py con el Python de FreeCAD. Regeneran los dos STEP y el STL. El STEP recto está en orientación de diseño. El STEP de 45° es comparativo. La malla del STL está cerrada y su volumen es 13 042 mm³. Laminado, impresión, deslizamiento y orientación del soporte completo pendientes.

Las vistas HTML en referencias son bocetos preliminares. El visor antiguo usa un canal simétrico y el simulador de radios parte de un diámetro provisional. Para la probeta prevalece la geometría STEP.

## Lateral completo · v0.2

Ejecutar lateral.py con Python de FreeCAD para regenerar los archivos CAD y STL en outputs. La vista HTML incorpora una copia del STL de esta versión. Frente X=0, entrada posterior X=200, alojamientos en Y=0, base Z=0. Un lateral de 200 × 100 × 20 mm con seis alojamientos ciegos de Ø 21,5 × 17 mm. Márgenes de 3 mm y radios concéntricos de 13,75 mm provisionales. Sin acabado adicional de aristas.

Seis canales rectos por cara con retención inferior. Aberturas centradas a 37,5 mm del borde superior y luego cada 11 mm. Se subió el conjunto 2,5 mm para dejar 3 mm de base. Cada canal mide 197 mm, con tope delantero de 3 mm. Se conservan las secciones de la probeta.

STEP reabierto como sólido válido. STL cerrado de un componente, volumen aproximado 301084 mm³. Verificados fondos y extremos de canales en CAD. Pendientes laminado, orientación, encaje y resistencia.
Plano de revisión [lateral-cotas.html](outputs/lateral-cotas.html) con cotas seleccionables. Corresponde a la v0.2 y requiere actualización manual si cambia el diseño. Para laminar usar lateral.stl.

[Plano por cortes v0.2](outputs/lateral-cortes.html). Desde esta carpeta, usar Python de FreeCAD con ../../.agents/skills/3d-design-generator/scripts/planos.py outputs/lateral.step cortes.json outputs/lateral-cortes.html. Ajustar cortes.json si cambia la geometría.
