---
title: Decisiones, riesgos y deuda
project_code:
estado: ACTIVE
responsable:
---

# Decisiones, riesgos y deuda

> En perfil Ligero los tres registros van juntos. Formato de tabla, no de prosa.
> Solo entra lo **material** (§3.1 de MB-PDS): lo que cambia una decisión aprobada,
> un contrato, la propiedad de un dato, el modelo de permisos o el alcance;
> lo que obliga a reabrir un gate; o lo que modifica un riesgo aceptado.
> Lo demás se traza en el commit o el issue y no llega aquí.

---

## Decisiones

| ID | Fecha | Decisión | Motivo | Alternativas descartadas | Estado |
|---|---|---|---|---|---|
| DEC-01 | | | | | |

**Estados:** `PROPOSED` · `APPROVED` · `APPROVED_WITH_CONDITIONS` · `REJECTED` · `SUPERSEDED` · `REOPENED`

> Una decisión sustituida no se borra: pasa a `SUPERSEDED` y se enlaza la nueva.
> Si al terminar el proyecto esta tabla está vacía, revisa: o no hubo decisiones
> —improbable— o se tomaron sin registrarse, que es lo que M1 detecta.

---

## Riesgos

| ID | Riesgo | Probabilidad | Impacto | Tratamiento | Responsable | Estado |
|---|---|---|---|---|---|---|
| R-01 | | baja/media/alta | bajo/medio/alto/crítico | evitar/reducir/transferir/aceptar/monitorear | | |

> Un riesgo relevante sin responsable es bloqueante. Si no sabes quién lo vigila, no está gestionado.
> Un riesgo aceptado alto o crítico necesita además motivo, duración y trigger de reapertura.

---

## Deuda

| ID | Tipo | Descripción | Consecuencia de no resolver | Responsable | Trigger de cierre | Estado |
|---|---|---|---|---|---|---|
| D-01 | | | | | | |

**Tipos:** técnica · arquitectónica · funcional · datos · seguridad · documental · operacional · metodológica
**Estados:** `IDENTIFIED` · `ACCEPTED` · `PLANNED` · `IN_PROGRESS` · `RESOLVED` · `WONT_FIX`

> **Deuda bloqueante:** no pasa a producción la deuda que comprometa acceso cruzado,
> pérdida de datos, integridad financiera, cumplimiento, rollback o seguridad crítica.
> En un proyecto Ligero bien clasificado esto no debería ocurrir. Si ocurre, el perfil está mal.

---

## Revisión

> En perfil Ligero la cadencia mínima es al cierre de fase o de proyecto, lo que ocurra primero.
> Puede resolverse en dos minutos si no hay cambios. Anotar que se revisó y no había nada
> también es un dato.

| Fecha de revisión | Riesgos nuevos | Deuda nueva | Cambios de estado |
|---|---|---|---|
| | | | |
