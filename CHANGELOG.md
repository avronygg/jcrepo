# Changelog

Las versiones se etiquetan en git. Los nombres de archivo son estables: la versión vive en el front matter de cada documento y en la etiqueta, no en el nombre.

---

## [0.5] — 2026-08-04

Primera versión en repositorio.

### Añadido

- **Estándar Técnico de Agencia** (`tecnico/ESTANDAR.md`). Stack, contrato de enchufe, datos y multi-cliente, seguridad, Ley 21.719, pruebas, carga, rendimiento, observabilidad, CI/CD, documentación y convenciones. Derivado del estándar base de Main Brain, generalizado a toda la agencia.
- **Sistema de diseño de agencia** (`tecnico/DISENO.md`). La forma: qué debe existir como token, escalas, movimiento, componentes base, páginas de estado, móvil con su auditoría de catorce puntos, accesibilidad, voz de interfaz y checklist de entrega. **Sin valores de marca.**
- **Especialización de Main Brain** (`especializaciones/main-brain.md`). Dominios, hub, forma del repositorio, marca —paleta, tipografía, logotipo— y sus doce decisiones de producto con la declaración de si contradicen el estándar.
- **Moldes** de módulo e historias de usuario (`tecnico/moldes/`).
- **Validación automática** en cada pull request (`.github/workflows/validar.yml`): estructura de MB-PDS, existencia de los archivos referenciados, y que toda decisión técnica declare si contradice MB-PDS.

### Cambiado

- **MB-PDS pasa a v0.5.** El Anexo H.6 registra dos niveles de especialización —agencia y producto— con regla de cascada y regla de promoción. H.7 separa la fila de diseño en forma y marca. Decisión DEC-156, solicitud de cambio CR-003.
- **Nombres de archivo estables.** `MB-PDS_Proposed_v0.4.md` pasa a `metodologia/MB-PDS.md`. En git, un nombre con versión rompe los enlaces en cada bump y convierte el diff en un borrado más un alta, perdiendo la historia de la línea.
- **Estructura por función**, no por número: `tecnico/`, `metodologia/`, `especializaciones/`, `herramientas/`, `proceso/`.

### Eliminado

- **La carpeta de versiones anteriores.** El historial lo lleva git, y lo lleva mejor. `git log` y las etiquetas responden qué había antes sin mantener copias que se desactualizan.

---

## Versiones anteriores

v0.1 a v0.4 de MB-PDS se desarrollaron fuera de este repositorio. Su trazabilidad completa está en `proceso/`: la revisión crítica del candidato original, el registro de contradicciones, la evaluación de sobre y subarquitectura, el acta de resolución de DEC-121 a DEC-137, las solicitudes de cambio CR-001 y CR-002, y el benchmark contra el estándar técnico que originó CR-002 y CR-003.
