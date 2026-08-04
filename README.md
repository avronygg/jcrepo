# standards — Base común de todos los desarrollos de la agencia

Dos documentos gobiernan todo proyecto, y aplican a la vez:

| | Qué responde |
|---|---|
| **`tecnico/`** — Estándar Técnico | Con qué se construye, cómo se conectan las piezas, cómo se protegen los datos, cómo se despliega y cómo se ve |
| **`metodologia/`** — MB-PDS | Cómo se decide, se aprueba, se valida, se documenta y se cierra |

No compiten y no se solapan: uno es el kit, el otro el proceso. Cuando ambos tratan la misma materia, manda la tabla de precedencia del Anexo H.7 de MB-PDS.

---

## Empieza aquí

**Voy a empezar un proyecto.** Lee `metodologia/MB-PDS.md`, Parte I completa, secciones 1 a 17 —unas 25 páginas—, copia `metodologia/kit-ligero/` a la carpeta de tu proyecto, y añade este repositorio como submódulo.

**Voy a escribir código.** `tecnico/ESTANDAR.md` y `tecnico/DISENO.md`. Los importas desde el `CLAUDE.md` de tu proyecto; no hace falta que los leas de corrido.

**Voy a verificar un gate.** `metodologia/MB-PDS.md`, Parte I, más el checklist del gate concreto en su Parte III.

**Voy a trabajar en Main Brain.** Lo anterior más `especializaciones/main-brain.md`.

**Soy un agente de IA.** Lee la regla de comunicación en `tecnico/ESTANDAR.md` §0b antes de proponer nada. **Se opera en A1** —preparar, redactar, proponer— salvo autorización explícita y registrada.

---

## Cómo se conecta a un proyecto

Este repositorio se incluye como **submódulo de git**:

```bash
git submodule add git@github.com:mainbrain-cl/standards.git standards
```

Y se importa desde el `CLAUDE.md` del proyecto:

```
@standards/tecnico/ESTANDAR.md
@standards/tecnico/DISENO.md
```

**No se copia.** Una copia miente en cuanto el original cambia. Para traer la última versión:

```bash
git submodule update --remote standards
```

---

## Qué hay en cada carpeta

| Carpeta | Contenido |
|---|---|
| `tecnico/` | El estándar técnico, el sistema de diseño, sus decisiones y los moldes de módulo e historias |
| `metodologia/` | MB-PDS: el proceso, su registro de decisiones y el kit de arranque del perfil Ligero |
| `especializaciones/` | Lo que es cierto de un producto concreto y solo de él, y cómo ese producto adopta el estándar |
| `herramientas/` | El validador estructural y la skill instalable. La skill es un **artefacto derivado** de MB-PDS: lleva su texto dentro para funcionar en sesiones sin el repositorio delante, y la CI falla si se desincroniza |
| `proceso/` | Cómo se llegó hasta aquí. Se consulta para entender por qué algo es como es, no para saber qué hacer |

---

## Reglas de este repositorio

**Ningún contenido normativo aparece dos veces.** Si algo necesita repetirse, se referencia. Doce de las veintisiete contradicciones detectadas en la primera revisión de MB-PDS provenían de contenido copiado en lugar de referenciado.

**Nada se modifica sin decisión registrada.** El estándar técnico registra en `tecnico/DECISIONES.md`; MB-PDS en `metodologia/DECISIONES.md`. Toda decisión declara si contradice el otro documento.

**Una especialización puede ser más estricta que el estándar, nunca menos.** Si necesita serlo, es una excepción con motivo, alcance y vigencia.

**El historial lo lleva git.** No hay carpeta de versiones anteriores: los nombres de archivo son estables y las versiones son etiquetas. `git log` responde qué había antes mejor que cualquier carpeta.

---

## Verificación automática

Cada pull request ejecuta el validador estructural sobre MB-PDS. Falla si hay referencias a secciones inexistentes, numeración rota, duplicados o decisiones citadas que no están en el registro. Avisa —sin bloquear— de estados fuera de las taxonomías declaradas y de artefactos huérfanos.

```bash
python3 herramientas/validar.py metodologia/MB-PDS.md --register metodologia/DECISIONES.md
```

Sale con código 0 si está limpio y 1 si no.

---

## Estado

| Documento | Estado |
|---|---|
| `tecnico/ESTANDAR.md` | `ACTIVE` — en uso, con 12 decisiones de producto ya tomadas bajo él |
| `tecnico/DISENO.md` | `ACTIVE` |
| `metodologia/MB-PDS.md` | `REVIEW_CANDIDATE` — **no es todavía normativa activa** |
| `especializaciones/main-brain.md` | `ACTIVE` |

MB-PDS pasa a `VALIDATED DRAFT` al cerrar su primer piloto, y a normativa en v1.0. Lo que falta para eso está en `metodologia/ESTADO.md`.

**Advertencia honesta sobre el estado.** El estándar técnico está en uso real. MB-PDS no se ha usado nunca en un proyecto: veintinueve documentos y cero proyectos ejecutados bajo la metodología. Lo siguiente que aporte valor no es otro documento — es la primera persona que lo use y diga qué le sobró.
