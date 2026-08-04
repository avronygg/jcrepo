---
document_id: MB-PDS-DECISION-SESSION-RECORD
title: MB-PDS — Acta de resolución DEC-121 a DEC-137
version: 1.0
status: APPROVED
decision_owner: JC / Main Brain
session_date: 2026-08-04
input: MB-PDS_Claude_Decision_Sheet_DEC-121-137_v0.1.md
output: MB-PDS_Decision_Register_v0.2.md
---

# Acta de sesión de decisiones — DEC-121 a DEC-137

## Resultado

**Diecisiete decisiones resueltas. Diecisiete aprobadas. Cero rechazadas, cero diferidas.**

Las cuatro P0 quedan cerradas, lo que desbloquea el inicio del piloto y las 38 correcciones editoriales que no requieren Decision Owner.

---

## Tabla de resoluciones

| DEC | Título | Resolución | Estado |
|---|---|---|---|
| 121 | Segregación compensatoria para equipos pequeños | Controles automatizados con valor de revisión independiente + revisión diferida como deuda gobernada + lista irreducible de cuatro acciones con segunda firma humana | `APPROVED` |
| 122 | Mantenedor documental de MB-PDS | JC, con autoridad editorial delimitada | `APPROVED` |
| 123 | GO/NO-GO de producción es siempre humano | Ningún agente puede emitirlo, en ningún nivel de autonomía, para ningún release | `APPROVED` |
| 124 | Alcance de MB-PDS v0.2 | Restringido a iniciativas con componente de sistema, datos o automatización | `APPROVED` |
| 125 | Cierre de G3 sin excepción con dato sensible | Sin excepción cuando hay datos personales, financieros, regulados o multiempresa | `APPROVED` |
| 126 | Fusión de G2 y G2-M | Un G2 con dos bloques; el modular admite `NOT_APPLICABLE — motivo` | `APPROVED` |
| 127 | Autonomía de agentes como dimensión de perfil | Duodécima dimensión en §29 + elevador automático en §34.4 | `APPROVED` |
| 128 | Control de datos productivos enviados a proveedores de IA | Los seis controles de §112.4 se extienden al envío a modelos externos | `APPROVED` |
| 129 | Licencias y supply chain en gates | Licencias obligatorias en módulos distribuibles + vulnerabilidades en G6 + SBOM solo para distribución a terceros | `APPROVED` |
| 130 | Umbral único de adaptación de proyectos en curso | §176.2 es la única precondición; §177.2 y §178.2 pasan a backlog por riesgo | `APPROVED` |
| 131 | Secuencia del piloto metodológico | Ligero → Estándar → Profundo, en secuencia | `APPROVED` |
| 132 | Independencia de la evaluación del piloto | Métricas preregistradas con umbral + evaluador distinto del redactor | `APPROVED` |
| 133 | Cadencia mínima de revisión de riesgos y deuda | Profundo mensual, Estándar trimestral, Ligero al cierre de fase | `APPROVED` |
| 134 | Autoridad para aprobar excepciones metodológicas | Decision Owner si toca seguridad, datos, tenancy o producción; responsable técnico en el resto | `APPROVED` |
| 135 | Estándar de referencia de accesibilidad | WCAG 2.2 AA externo, nivel A interno, con excepción registrable | `APPROVED` |
| 136 | Costo operativo como criterio de gate | Estimación y sensibilidad en G2; costo esperado y umbral de alerta en G8 | `APPROVED` |
| 137 | Valores por defecto de respuesta por severidad | Tabla cualitativa SEV-1 a SEV-4, ajustable por proyecto | `APPROVED` |

---

## Efectos sobre el registro existente

### Decisión sustituida

| Decisión | Nuevo estado | Sustituida por | Motivo |
|---|---|---|---|
| **MBPDS-DEC-004** — "MB-PDS será transversal y no exclusivo de software" | `SUPERSEDED` | DEC-124 | El alcance declarado no estaba sostenido por los checklists de G4 y G8. No se elimina, conforme a §85.7. |

### Decisiones refinadas o ampliadas

No cambian de estado. Se anota la decisión que las refina para preservar trazabilidad.

| Decisión existente | Refinada o ampliada por |
|---|---|
| DEC-010, DEC-036 — límites de autonomía de la IA | DEC-123 |
| DEC-020, DEC-031 — Gate de Arquitectura Modular y catálogo G0–G9 | DEC-126 |
| DEC-026, DEC-027, DEC-034 — dimensiones de profundidad y niveles A0–A4 | DEC-127 |
| DEC-033 — segregación en proyectos profundos | DEC-121 |
| DEC-039 — excepciones metodológicas documentadas | DEC-134 |
| DEC-048, DEC-070 — G3 progresivo y deuda crítica bloqueante | DEC-125 |
| DEC-069, DEC-071 — deuda y propiedad de riesgos | DEC-133 |
| DEC-072 — postmortem en SEV-1 y SEV-2 | DEC-137 |
| DEC-083, DEC-101 — datos productivos y privacidad por minimización | DEC-128 |
| DEC-100 — dependencias y proveedores como riesgo del producto | DEC-129 |
| DEC-113 — validación en tres perfiles antes de v1.0 | DEC-131 |
| DEC-114, DEC-115 — adopción incremental y Gap Assessment | DEC-130 |
| DEC-119 — gobierno de cambios propio de MB-PDS | DEC-122 |

### Observaciones cerradas

| Observación | Estado nuevo | Cierre |
|---|---|---|
| MBPDS-OBS-017 — autoridad delegable cuando JC no es aprobador operativo | `CERRADA` | DEC-121 y DEC-122 |
| MBPDS-OBS-029 — cadencia de deuda y riesgos | `CERRADA` | DEC-133 |
| MBPDS-OBS-040 — exigencia de SBOM | `CERRADA` | DEC-129 |
| MBPDS-OBS-016 — validar si A0–A4 cubre todos los escenarios | `CERRADA` | Revisión externa: la taxonomía es adecuada. Lo que faltaba era registro, auditoría e inventario, cubierto por DEC-127 y por las propuestas DD-28 a DD-30. |
| MBPDS-OBS-041 — privacidad para agentes de IA | `RECLASIFICADA` — de "Especialización" a **transversal** | DEC-128 |

### Riesgos a incorporar al Risk Register

Conforme a §88.6, todo riesgo alto o crítico aceptado debe indicar Decision Owner, motivo, duración, compensaciones y trigger de reapertura.

| ID sugerido | Riesgo | Origen | Propietario | Control compensatorio | Trigger de reapertura |
|---|---|---|---|---|---|
| MBPDS-RISK-2026-0001 | Aprobación unipersonal en acciones críticas de perfil Profundo | DEC-121 | JC | Controles automatizados con la condición de no-modificación en el mismo cambio, más revisión diferida registrada como deuda | Si la revisión diferida detecta más de un defecto crítico que un revisor humano habría detectado antes, se reevalúa incorporar revisor adicional |
| MBPDS-RISK-2026-0002 | MB-PDS mantenido por su propio autor: concentración de autoría, mantenimiento y aprobación | DEC-122 | JC | Autoridad del mantenedor limitada a cambios editoriales; todo cambio de control sigue #173. Evaluación del piloto por tercero según DEC-132 | Al cierre del piloto Ligero, o si aparece divergencia entre proyectos |
| MBPDS-RISK-2026-0003 | Compromiso de respuesta inmediata a SEV-1 sin ventana horaria, con capacidad de guardia no confirmada | DEC-137 | JC | Ninguno definido aún | Primer incidente SEV-1 real, o al definir el `SUPPORT_MODEL.md` del primer producto en producción |

---

## Tres consecuencias que conviene mirar antes de avanzar

Las señalo porque nacen de la combinación de decisiones aprobadas, no de ninguna por separado.

**1. DEC-122 y DEC-132 se tensionan, y la salida ya está aprobada.**
JC queda como autor, mantenedor y Decision Owner de MB-PDS. DEC-132 exige que la evaluación del piloto no la haga únicamente quien redactó la metodología. Es la aplicación de §44.4 al propio MB-PDS y es correcta, pero significa que el evaluador tiene que ser otro. La opción aprobada lo admite explícitamente: un modelo distinto con brief no confirmatorio equivalente al de esta revisión cumple el requisito. Conviene decidir **quién o qué** antes de iniciar el piloto, no durante.

**2. DEC-137 compromete disponibilidad que puede no existir.**
"Respuesta inmediata sin ventana horaria" para SEV-1 es el estándar correcto en abstracto, y es un compromiso real de guardia. Con el equipo actual puede no ser sostenible. Lo dejo registrado como MBPDS-RISK-2026-0003 en lugar de silenciarlo: o se define un horario extendido explícito en el `SUPPORT_MODEL.md` del primer producto, o el primer SEV-1 fuera de horario lo resolverá de hecho, que es la peor forma de decidirlo.

**3. DEC-121 carga F3 de Finance OS.**
La segregación compensatoria depende de controles automatizados que todavía no existen: suite de tests de acceso cruzado, verificación de migraciones, tests de matriz de permisos. Hasta que existan, la única vía disponible es la revisión diferida, que detecta tarde. En términos prácticos: **construir esos controles es ahora parte del camino crítico de Finance OS**, no una mejora posterior. Es coherente con que F3 sea "capacidades transversales" y conviene que aparezca así en su plan, no como deuda.

---

## Qué queda desbloqueado

| Frente | Estado |
|---|---|
| 38 correcciones editoriales sin Decision Owner (Tabla B del Decision Delta) | Desbloqueadas por DEC-122 |
| Redacción de `MB-PDS_Claude_Proposed_v0.2.md` | Desbloqueada — las 17 decisiones que la condicionaban están resueltas |
| Piloto Ligero | Desbloqueado, pendiente de DD-50: cinco métricas con línea base y umbral declarados **antes** de empezar |
| Piloto Profundo (Finance OS) | Desbloqueado metodológicamente por DEC-121 y DEC-130; condicionado en la práctica a que existan los controles automatizados de la consecuencia 3 |
| Adaptación de PrimeOps | Desbloqueada por DEC-130: nueve artefactos de §176.2, el resto como backlog por riesgo |

---

## Siguiente acción exacta

1. Incorporar DEC-121 a DEC-137 al registro consolidado: ya emitido como `MB-PDS_Decision_Register_v0.2.md`.
2. Marcar DEC-004 como `SUPERSEDED` y registrar los tres riesgos de la tabla anterior.
3. Ejecutar el bloque de 38 correcciones editoriales, **con la renumeración al final**, no al principio: renumerar antes invalida todas las referencias cruzadas y obliga a repetir el trabajo.
4. Fijar las cinco métricas del piloto con línea base, antes de iniciarlo.
5. Redactar `MB-PDS_Claude_Proposed_v0.2.md` incorporando las diecisiete decisiones.
