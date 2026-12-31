# Repisa modular · Probeta de riel v0.1

Caso de diseño de la [SPEC-002](../../specs/002-3d-design-generator/spec.md) a partir del prototipo y referencias de Rodrigo. Geometría generada localmente en FreeCAD. Uso interno del proyecto.

Primera prueba elegida: perfil recto de 90° con retención inferior. Usar outputs/probeta-riel-vertical.stl con el extremo cerrado sobre la cama. Mide 20 × 25 × 32 mm. Dos canales por cara, abertura de 3 mm, altura interior de 6 mm, profundidad de 5 mm, labio de 1,5 mm, paso de 11 mm y tope de 3 mm.

Desde esta carpeta ejecutar rails.py y después orient.py con el Python de FreeCAD. Regeneran los dos STEP y el STL. El STEP recto está en orientación de diseño. El STEP de 45° es comparativo. La malla del STL está cerrada y su volumen es 13 042 mm³. Laminado, impresión, deslizamiento y orientación del soporte completo pendientes.

Las vistas HTML en referencias son bocetos preliminares. El visor antiguo usa un canal simétrico y el simulador de radios parte de un diámetro provisional. Para la probeta prevalece la geometría STEP.
