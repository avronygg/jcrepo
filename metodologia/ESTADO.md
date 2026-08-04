---
document_id: MB-PDS-ESTADO
title: MB-PDS — Estado y camino a v1.0
version: 1.0
status: ACTIVE
owner: Juan Carlos Carrasco Silva — propietario metodológico
maintainer: Juan Carlos Carrasco Silva — provisional (DEC-153)
last_updated: 2026-08-04
---

# MB-PDS — Estado y camino a v1.0

## En una línea

**`metodologia/MB-PDS.md` está en estado documental `REVIEW_CANDIDATE`. No es todavía normativa activa.**

El estándar técnico sí lo es: está en uso, con doce decisiones de producto ya tomadas bajo él. La asimetría es real y conviene tenerla presente — MB-PDS es el documento que aún no ha tocado la realidad.

---

## Qué falta y qué desbloquea cada cosa

| Paso | Estado | Qué desbloquea |
|---|---|---|
| Revisión crítica del candidato original | Completado | — |
| Resolución de DEC-121 a DEC-137 | Completado | — |
| Contexto de agencia, CR-001 | Completado | — |
| Convivencia con el estándar técnico, CR-002 | Completado | — |
| Estándar Técnico de Agencia, CR-003 | Completado | — |
| Propietario metodológico designado | Completado — DEC-152 | — |
| Mantenedor documental designado | Completado provisionalmente — DEC-153 | — |
| Umbral de M4 y fuente conceptual congelados | Completado — 10 %, el 2026-08-04 | Que el resultado del piloto signifique algo |
| **Elegir el proyecto piloto y designar evaluador** | **Pendiente** | El uso de pruebas |
| **Revisión por dos personas de equipos distintos** | **Pendiente** — material en `metodologia/PACK_REVISION.md` | Declararla obligatoria |
| Aplicar la ruta única de importación en el repositorio de Main Brain | Pendiente | Cierra el hallazgo B-C04 |
| Piloto Ligero | Pendiente | `VALIDATED DRAFT` |
| Pilotos Estándar y Profundo | Pendientes | v1.0 |
| Umbral de separación física del Anexo A.4 | Pendiente — requiere solicitud de cambio sobre DEC-008 | Que G2 no bloquee la arquitectura estándar |
| Reconciliación con la Guía Simple | Pendiente | v1.0 |
| v1.0 normativa | Pendiente | — |

---

## Sobre el piloto

Está congelado el umbral, no el proyecto. `metodologia/DECLARACION_PILOTO.md` tiene su §5 sin completar a propósito: el evaluador se designa **junto con** el proyecto, porque DEC-150 lo define de forma relacional —una persona de un equipo distinto al que ejecuta— y sin saber quién ejecuta no hay a quién designar.

**Recomendación sobre dónde pilotar.** El benchmark detectó que dentro de Main Brain probablemente no existe un proyecto que califique como Ligero: toda herramienta toca multi-cliente, datos personales, secretos y producción, y cualquiera de esos cuatro dispara un elevador automático de §5.6. La salida no es forzar la clasificación, es **pilotar fuera de Main Brain**: un proyecto de agencia acotado, reversible, sin datos personales, que se iba a hacer igual. Así el piloto no queda condicionado por la reconciliación con el estándar técnico, y prueba lo que más falta probar — si alguien que no escribió la metodología puede leerla y aplicarla.

---

## Advertencia honesta

Veintinueve documentos y cero proyectos ejecutados bajo la metodología.

Lo siguiente que aporte valor no es otro documento. Es la primera persona que lo use y diga qué le sobró. El registro de fricción existe exactamente para eso, y un registro de fricción vacío al cerrar el piloto no significa que no hubo fricción: significa que no se anotó.
