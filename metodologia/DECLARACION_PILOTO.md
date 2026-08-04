---
document_id: MB-PDS-DECLARACION-PILOTO
title: MB-PDS — Declaración de inicio de piloto
version: 1.0
status: DRAFT
propietario_metodologico: Juan Carlos Carrasco Silva
mbpds_version: 0.5
date: 2026-08-04
---

# Declaración de inicio de piloto

Esta declaración tiene **dos momentos**, y separarlos es deliberado:

| Momento | Qué fija | Estado |
|---|---|---|
| **Congelamiento** | Umbral de M4 y versión de la fuente conceptual | ✅ **Firmado el 2026-08-04** |
| **Arranque** | Proyecto, responsable, revisor y evaluador | ⬜ Pendiente — se completa §5 |

Separarlos importa porque **el umbral congelado antes de conocer el proyecto no puede acomodarse a él**. Si se fijara al elegir el proyecto, la tentación de ajustarlo a lo que ese proyecto va a dar es inevitable, y el criterio dejaría de poder fallar.

MB-PDS quedará **habilitada para uso de pruebas** al completar §5. No queda declarada obligatoria en ningún caso: eso requiere además la revisión por dos personas de equipos distintos.

---

## 1. Estado que se declara

| Objeto | Taxonomía | Estado |
|---|---|---|
| El documento `metodologia/MB-PDS.md` | Documental (§11.7) | `REVIEW_CANDIDATE` — no cambia durante el piloto |
| MB-PDS como iniciativa sometida a sí misma | Estado de proyecto (§12.2) | **`PILOT`** — pasa a este estado al firmar |

Ambos son correctos a la vez y no se contradicen: el documento sigue siendo candidato mientras la iniciativa que lo valida está en piloto. Es la misma distinción que MB-PDS exige a cualquier proyecto.

Al cerrar el piloto Ligero con resultado favorable, el documento pasa a `VALIDATED DRAFT` (§14.7).

---

## 2. Umbrales preregistrados

DEC-132 exige umbrales declarados **antes** de empezar. Un umbral fijado después de ver el resultado no es un umbral, es una racionalización.

Este primer piloto **establece líneas base** en lugar de compararse contra ellas, porque no existen datos previos.

> **Excepción metodológica registrada — EXC-2026-0001.**
> §14.6 y DEC-132 exigen línea base declarada antes de iniciar. **Motivo:** no existen datos previos; una línea base inventada sería peor que ninguna. **Alcance:** solo este primer piloto Ligero, y solo las métricas M1, M2, M3 y M5. **Vigencia:** se extingue al cerrar este piloto; los pilotos Estándar y Profundo comparan contra las líneas base que este produzca. **Compensación:** M4 conserva umbral preregistrado y es el único criterio que puede hacer fracasar el piloto, de modo que el resultado sigue pudiendo fallar. **Aprueba:** propietario metodológico.

Establecer líneas base es legítimo siempre que haya **al menos un criterio que pueda fallar**, y aquí lo hay: M4.

### M4 — Overhead metodológico · CRITERIO FALSIFICABLE

Horas de trabajo estrictamente metodológico dividido por horas totales del proyecto.

| Campo | Valor |
|---|---|
| Umbral propuesto | **10 %** |
| Fundamento | §5.10 fija el overhead de un proyecto Ligero en "horas, no días". En un proyecto de una semana —unas 40 horas— el 10 % son 4 horas. Superarlo significa que el perfil Ligero está sobredimensionado |
| Qué pasa si se supera | H4 queda `NO SOPORTADA`. Se abre observación metodológica sobre el perfil Ligero, no sobre el equipo |
| **Umbral congelado** | **10 %** — fijado el 2026-08-04 y registrado en `metodologia/METRICAS_PILOTO.md`, que es su fuente canónica. Modificarlo requiere Change Request con motivo registrado |

**Este es el único criterio que puede hacer fracasar el piloto.** Los demás recogen datos.

### M2 — Reanudación tras interrupción

| Campo | Valor |
|---|---|
| Línea base | No existe. Se establece con este piloto |
| Referencia orientativa | 15 minutos desde abrir el D8-lite hasta la primera acción que modifica algo |
| Interpretación | Si supera los 15 minutos de forma sistemática, el problema no es el D8-lite sino cómo se está escribiendo la próxima acción exacta |

### M1 — Cambios de alcance tras G1

Sin línea base. Se cuenta y se registra para servir de referencia a los pilotos Estándar y Profundo.

### M3 y M5

Previsiblemente `NOT_APPLICABLE` en un proyecto Ligero sin datos sensibles ni integraciones. Declararlo así es un resultado válido; forzarlas produce ruido.

---

## 3. Evaluador

DEC-150 exige una persona de un equipo distinto al que ejecuta el piloto. Con umbrales preregistrados su papel es **verificar la medición, no interpretarla**, así que no necesita conocer MB-PDS a fondo.

| Campo | Valor |
|---|---|
| Evaluador designado | ⬜ Se designa **junto con el proyecto**, no antes |
| Por qué no antes | DEC-150 lo define de forma relacional: una persona de un equipo distinto al que ejecuta. Sin saber quién ejecuta, no hay a quién designar. No es un campo pendiente por olvido, es la secuencia correcta |
| Qué se le pide | Comprobar que M4 se midió como dice §2, que los gates bloqueantes tienen evidencia enlazada y no solo casillas, y que el registro de fricción no está vacío |
| Cuándo | Al cerrar el piloto |

---

## 4. Fuente conceptual congelada

Evita que MB-PDS se valide contra un patrón que él mismo está moviendo (Anexo G.4, categoría 3).

| Campo | Valor |
|---|---|
| Fuente conceptual | Digital Brains / Cerebros Digitales |
| **Versión congelada** | **Estado a fecha 2026-08-04.** La fuente no está versionada formalmente, por lo que se congela por fecha. Si más adelante se versiona, se sustituye esta referencia por el identificador de versión sin alterar el alcance |
| Regla durante el piloto | El aprendizaje del piloto **no modifica** esta versión. Se acumula y se aplica en lote después de la validación |

---

## 5. Proyecto piloto

| Campo | Valor |
|---|---|
| Proyecto | _____________ |
| Por qué califica | Real, acotado, reversible, y se iba a hacer igual |
| Perfil esperado | Ligero |
| Responsable | _____________ |
| Revisor de gates bloqueantes | _____________ — no puede ser quien implementa |
| Fecha de inicio | _____________ |
| Duración estimada | Entre unos días y tres semanas |

**Criterios de descalificación.** Si el proyecto toca pagos, datos personales o financieros, permisos multiempresa, secretos, migraciones destructivas u obligaciones legales, sale de Ligero por elevador automático y no sirve para este piloto. El propio `PROJECT.md` lo detecta en la primera casilla.

**Tampoco sirve un proyecto inventado para el piloto.** Si no se iba a hacer igual, el overhead medido no es real.

---

## 6. Condiciones de detención anticipada

Detener es un resultado, no un fracaso:

- **M4 supera claramente el umbral en la primera semana.** Ya se sabe lo que había que saber: el perfil está sobredimensionado. Se corrige y se reinicia.
- **El proyecto resulta no ser Ligero.** Se registra por qué falló la clasificación inicial: es un hallazgo sobre §5, el mecanismo más delicado de la metodología.
- **El proyecto se cancela por razones propias.** Los datos parciales de M4 siguen sirviendo.

---

## 7. Qué NO habilita esta declaración

- No declara MB-PDS obligatoria. Eso requiere la revisión por dos personas de equipos distintos (§16.4).
- No convierte esta versión en normativa. Sigue siendo `REVIEW_CANDIDATE`.
- No obliga a ningún otro proyecto de la agencia a usarla.

---

## 8. Firma

| Campo | Valor |
|---|---|
| Propietario metodológico | Juan Carlos Carrasco Silva |
| **Fecha de congelamiento de umbrales** | **2026-08-04** ✅ |
| Fecha de inicio del piloto | _____________ — al completar §5 |

> El umbral de M4 y la fuente conceptual quedaron congelados el 2026-08-04. Modificarlos requiere Change Request con motivo registrado. Es lo que hace que el resultado del piloto signifique algo: un criterio que se puede ajustar después de ver el resultado no es un criterio.

---

## 9. Siguiente acción exacta

Elegir el proyecto piloto y completar §5 con proyecto, responsable, revisor de gates y evaluador.

Después:

1. Copiar `metodologia/kit-ligero/` a donde viva el proyecto.
2. Abrir `PROJECT.md`, completar clasificación, definición y alcance, y marcar las diez casillas de elevadores.
3. Cerrar G1 con un revisor que no vaya a implementar, anotando los minutos que tardó.
