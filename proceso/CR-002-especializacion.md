---
document_id: MB-PDS-CR-002
title: CR-002 — Convivencia con estándares técnicos preexistentes
version: 1.0
status: APPROVED
owner: Juan Carlos Carrasco Silva — propietario metodológico
mbpds_version_origen: 0.3
mbpds_version_destino: 0.4
origen: MB-PDS_Benchmark_vs_Documento_Maestro_v1.0.md
date: 2026-08-04
---

# CR-002 — Convivencia con estándares técnicos preexistentes

## 1. Qué motiva el cambio

El benchmark contra el estándar técnico de Main Brain produjo seis hallazgos críticos. Dos de ellos no se resuelven decidiendo caso a caso, porque son un vacío estructural de MB-PDS:

**No existía una regla que dijera cuál de los dos documentos manda en cada materia.** MB-PDS tenía el Anexo H —especializaciones sectoriales— con tres ejemplos ilustrativos y una plantilla, pero ninguna especialización real inscrita, ningún mecanismo de precedencia y ninguna regla sobre dónde vive físicamente una especialización. Un anexo que describe una figura que nunca se ha usado no gobierna nada.

**MB-PDS concedía autonomía A2 y A3 en un ámbito donde una regla de rango 4 exige aprobación paso a paso.** Por §2.2, MB-PDS es rango 5 y pierde. Leído literalmente, eso convertía dos decisiones aprobadas —DEC-034 y DEC-035— en inaplicables sobre trabajo de Main Brain.

## 2. Qué se descartó, y por qué

Antes de proponer la solución adoptada se evaluaron las tres alternativas obvias.

**Fusionar ambos documentos en uno.** Descartada. Seguridad, datos y despliegue están tratados en los dos; en un archivo único empezarían a divergir el primer día que alguien edite uno de los bloques. Es exactamente el fallo del que provinieron doce de las veintisiete contradicciones detectadas en v0.1, y contra el que v0.2 adoptó su regla editorial. Además ata dos cadencias incompatibles: el estándar técnico cambia con cada decisión de producto, MB-PDS cambia por Change Request.

**Que MB-PDS absorba al estándar técnico.** Descartada. Destruye lo único que el estándar hace mejor: estar escrito para su audiencia y vivir junto al código que gobierna.

**Que el estándar técnico absorba a MB-PDS.** Descartada. La agencia perdería la base transversal aprobada en DEC-148 y volvería a tener una metodología por producto, que es el problema que MB-PDS existe para resolver.

**Ponerlos en la misma carpeta.** Descartada como solución, porque no es una: la ubicación compartida no crea precedencia. Lo que hace falta no es proximidad física, es una regla de qué manda en cada materia.

## 3. Qué se aprueba

### DEC-154 — Especialización sectorial registrada

Los estándares técnicos preexistentes no se fusionan ni son absorbidos. Se inscriben como especializaciones sectoriales en el registro del Anexo H.6, permanecen donde viven hoy, y su relación con MB-PDS se resuelve mediante la tabla de precedencia por materia de H.7.

Una especialización puede **concretar** —elegir stack, nombrar herramientas, fijar umbrales— y puede ser **más estricta**. No puede ser menos estricta sin excepción registrada conforme a §12.6.

Se inscribe el estándar técnico y operativo de Main Brain con rango 4, **condicionado a que declare su mecanismo de cambio**. Mientras no lo declare, la inscripción consta pero el rango no se aplica.

### DEC-155 — Los niveles de autonomía son un techo

A0–A4 definen el máximo que MB-PDS permite otorgar; no autorizan nada por sí solos. Cualquier regla de rango superior en §2.2 puede fijar un techo más bajo en su ámbito, sin contradicción y sin excepción registrada. Donde rija una regla de aprobación paso a paso, el proyecto opera en A1.

**Esto resuelve el hallazgo B-C01 sin negociar la regla del estándar técnico y sin reabrir DEC-034 ni DEC-035.** Las convierte de inaplicables en compatibles: un techo más bajo deja de ser una infracción y pasa a ser el mecanismo funcionando como debe.

## 4. Qué cambia en el documento

| Sección | Cambio | Tipo |
|---|---|---|
| §9.1 | Se añade la regla de techo | Normativo — DEC-155 |
| H.1 | Regla de dirección, dónde vive una especialización, y cadencia | Normativo — DEC-154 |
| H.5 | La plantilla exige además mecanismo de cambio y tabla de precedencia | Normativo — DEC-154 |
| H.6 | Nuevo — registro de especializaciones inscritas | Normativo — DEC-154 |
| H.7 | Nuevo — tabla de precedencia por materia, 15 filas | Normativo — DEC-154 |
| Estado del documento | Se describe qué cambia en v0.4 y su origen | Editorial |
| Cómo está organizado | «MB-PDS v0.2 se organiza» → «MB-PDS se organiza» | Editorial — referencia obsoleta |
| §14.7 | «v0.2 → VALIDATED DRAFT» → «La versión vigente → VALIDATED DRAFT» | Editorial — referencia obsoleta |

## 5. Qué NO cambia, deliberadamente

**No se amplía el Anexo C.10 con los controles de privacidad del estándar técnico** (hallazgo B-C05), **ni se añade un anexo de gobierno del diseño** (B-C06). Ambos hallazgos son reales y quedan abiertos.

El motivo de no cerrarlos ahora: MB-PDS ya duplica en extensión al documento con el que se comparó, y ese documento está en uso mientras MB-PDS no se ha usado nunca. Añadir dos anexos más antes del piloto agrava el riesgo que §16.4 identifica como el principal —que la densidad lo haga inaplicable— para resolver dos hallazgos que no bloquean nada. Se retoman con el resultado del piloto delante, cuando se sepa qué sobra.

**Tampoco se modifica el umbral de separación física del Anexo A.4** (§5 del benchmark). Requiere Change Request propio sobre DEC-008 y una decisión de JC que aún no está tomada.

## 6. Hallazgos del benchmark y su estado tras CR-002

| Hallazgo | Estado |
|---|---|
| B-C01 — Contradicción sobre autonomía de agentes | **Resuelto** por DEC-155 |
| B-C02 — Rango del estándar técnico sin declarar | **Resuelto condicionalmente** por DEC-154. Se cierra cuando el estándar declare su mecanismo de cambio |
| B-C03 — El perfil Ligero puede no existir dentro de Main Brain | **Abierto.** No es un problema de MB-PDS: se resuelve eligiendo el piloto fuera de Main Brain |
| B-C04 — Contradicción interna del estándar técnico | **Abierto.** Corrección en el repositorio de Main Brain; no requiere MB-PDS |
| B-C05 — Privacidad más débil que el estándar | **Abierto y postergado** deliberadamente, ver §5 |
| B-C06 — Sin gobierno de diseño | **Abierto y postergado** deliberadamente, ver §5 |
| Tensión sobre separación física | **Abierto.** Requiere Change Request sobre DEC-008 |

## 7. Impacto sobre proyectos en curso

Ninguno. MB-PDS sigue en `REVIEW_CANDIDATE` y no hay proyectos ejecutándose bajo ella.

## 8. Riesgo que abre este cambio

`MBPDS-RISK-2026-0005` — deriva silenciosa entre MB-PDS y una especialización inscrita.

La tabla de precedencia no se mantiene sola. El control es una sola pregunta añadida a la plantilla de decisiones de la especialización: *¿esta decisión contradice MB-PDS?* Sin ella, ambos documentos divergen y nadie lo detecta hasta que dos equipos hacen lo contrario amparados en documentos distintos.

## 9. Verificación

`mbpds_lint.py` ejecutado sobre v0.4 con el registro v0.4. Resultado en §10 del reporte de esta emisión.

## 10. Siguiente acción exacta

Que el estándar técnico de Main Brain incorpore, en su repositorio, el bloque de cabecera y la quinta pregunta de la plantilla de decisiones. Ambos están redactados y listos para pegar en `MB-PDS_Bloque_Main_Brain_para_el_repo.md`. Hasta que eso ocurra, la inscripción de H.6 consta pero el rango 4 no se aplica.
