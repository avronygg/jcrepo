---
document_id: MB-PDS-CR-001
title: Change Request — MB-PDS como base obligatoria de agencia
version: 1.0
status: PROPOSED
solicitante: JC / Main Brain
decision_owner: JC / Main Brain
fecha: 2026-08-04
afecta: MB-PDS_Claude_Proposed_v0.2.md · MB-PDS_Decision_Register_v0.2.md
---

# CR-001 — MB-PDS como base obligatoria de agencia

## 1. Cambio propuesto

MB-PDS deja de interpretarse como metodología de un equipo pequeño para tres productos internos, y pasa a ser **la base obligatoria para el inicio de todo desarrollo de la agencia**, incluido trabajo para clientes externos, con verificación en gates.

## 2. Motivo

El contexto sobre el que se construyó la revisión de v0.1 y la redacción de v0.2 era incorrecto en dos supuestos que se declararon explícitamente como tales para que pudieran corregirse:

- Se asumió un equipo de una persona más agentes de IA, derivado de §42.1 del candidato original ("JC será normalmente el propietario de decisión").
- Se asumió un portafolio de tres productos internos —Digital Brains, Finance OS, PrimeOps— y se usaron como marco en lugar de como ejemplos.

Ambos supuestos son ahora incorrectos. El primero invalida el diseño de la segregación; el segundo produce un documento que se lee como metodología a medida.

## 3. Es un cambio material

Cumple las tres condiciones de §3.1, no solo una:

1. Cambia el alcance aprobado y modifica decisiones aprobadas (DEC-121, 122, 124, 131, 132, 137).
2. Obliga a reabrir el criterio de clasificación y el modelo de roles.
3. Modifica el riesgo residual aceptado en MBPDS-RISK-2026-0001, que se registró precisamente por la ausencia de una segunda persona.

Por tanto requiere Change Request antes de implementarse, conforme a §12.4.

---

## 4. Elementos afectados

| Elemento | Efecto |
|---|---|
| Alcance | Se amplía a todo desarrollo de la agencia, incluido trabajo con cliente externo |
| Fase | Ninguna se elimina; F0 y F7 ganan actividades de contrato y entrega |
| Gates | Se añade un gate de aceptación del cliente; tres gates pasan a bloqueantes |
| Arquitectura del documento | Despersonalización completa; los tres productos pasan a ejemplos |
| Datos | Aparece la categoría "datos del cliente", con propiedad y devolución |
| Seguridad | Sin cambio sustantivo; gana peso la verificación de licencias |
| Costos | El alcance contractual introduce impacto económico en los cambios |
| Calendario | El piloto puede paralelizarse por equipo |
| Operación | Aparece garantía y soporte post-entrega |

---

## 5. Impacto sobre las decisiones aprobadas

### Decisiones que se modifican

| Decisión | Estado tras CR-001 | Qué cambia |
|---|---|---|
| **DEC-121** Segregación compensatoria | Refinada por DEC-139 | Se **invierte la jerarquía**: la segunda persona pasa a ser la vía por defecto; la compensatoria queda como excepción documentada con criterio explícito de aplicación. La lista irreducible de cuatro acciones se mantiene y gana fuerza, porque ahora es ejecutable |
| **DEC-122** Mantenedor | Refinada por DEC-140 | Un mantenedor único no escala a varios equipos. Se añade canal de propuesta desde los equipos |
| **DEC-124** Alcance | **Reabierta** por DEC-148 | La restricción a iniciativas con componente de sistema, datos o automatización se reevalúa a la luz de "todo tipo de desarrollos" |
| **DEC-131** Secuencia del piloto | Refinada por DEC-149 | Con varios equipos, los pilotos pueden ir en paralelo |
| **DEC-132** Evaluador del piloto | Refinada por DEC-150 | El problema del evaluador independiente prácticamente desaparece: basta una persona de otro equipo |
| **DEC-137** Severidad de incidentes | Refinada por DEC-151 | "Respuesta inmediata sin ventana horaria" pasa a ser sostenible mediante turno declarado |

### Decisiones que se confirman sin cambio

DEC-123 (GO/NO-GO humano), DEC-125 (cierre de G3), DEC-126 (fusión G2), DEC-127 (autonomía como dimensión), DEC-128 (datos a proveedores de IA), DEC-130 (umbral de adaptación), DEC-133 (cadencia), DEC-134 (autoridad de excepciones), DEC-135 (accesibilidad), DEC-136 (costo en gates).

**DEC-129** (licencias en módulos distribuibles) no cambia pero **gana criticidad sustancial**: con entregables a clientes externos, la verificación de licencias deja de ser prevención de un riesgo futuro y pasa a ser exposición contractual presente.

### Riesgo que se cierra

| Riesgo | Efecto |
|---|---|
| MBPDS-RISK-2026-0001 — Aprobación unipersonal en acciones críticas de perfil Profundo | Deja de aplicar como riesgo estructural. Pasa a riesgo **por proyecto**, aplicable solo a los que declaren vía compensatoria según DEC-139 |

---

## 6. Contenido nuevo requerido

Cinco bloques que hoy no existen en ninguna parte del documento.

### 6.1 Proyectos con cliente externo

Es la ausencia más grande. Requiere:

- **Contrato como fuente de autoridad.** §2.2 ya sitúa las obligaciones contractuales en el rango 2 de la jerarquía, por encima de MB-PDS, pero no desarrolla qué implica. Un contrato puede exigir artefactos, plazos o controles que la metodología no contempla, y prevalece.
- **Alcance contractual como baseline adicional.** Hoy existe alcance de producto, de MVP, de piloto, de release y de slice. Falta el contractual, que es el único con consecuencia económica y legal. Un cambio que no altera el producto puede alterar el contrato, y viceversa.
- **Gate de aceptación del cliente.** La aceptación formal del cliente no es lo mismo que G5 funcional ni que G7 piloto. Es un control con efectos contractuales, y hoy no existe.
- **Datos del cliente.** Propiedad, tratamiento, retención, devolución y eliminación al cierre. El Anexo B trata la propiedad de datos entre módulos, no entre organizaciones.
- **Propiedad intelectual y entregables.** Qué se entrega, en qué formato, con qué licencia, y qué queda en la agencia.
- **Traspaso, garantía y soporte post-entrega.** El cierre actual asume que la operación queda en casa.
- **Cambios con impacto económico.** El Change Request actual no tiene campo de impacto contractual ni de aprobación del cliente.

### 6.2 Modelo de obligatoriedad y verificación

Sin esto, "base obligatoria" no significa nada operativamente. Requiere:

- Qué gates son **bloqueantes** y cuáles informativos.
- Quién tiene **autoridad de verificación** y de detención, y cómo se evita que sea un cuello de botella.
- Qué ocurre cuando un proyecto **no cumple**: el diseño correcto es escalamiento y corrección, no sanción; un régimen punitivo produce cumplimiento aparente, que es peor que el incumplimiento visible.
- Cómo se **registra el cumplimiento** por proyecto de forma que sea consultable sin auditoría.

### 6.3 Onboarding

Qué lee alguien que se incorpora, en qué orden, y qué se le exige antes de liderar un gate. Hoy el documento asume que el lector participó en su redacción.

### 6.4 Cartera multiproyecto

MB-PDS es por proyecto. Una agencia necesita además visibilidad transversal mínima: qué proyectos están activos, en qué fase, con qué bloqueantes y qué recursos comparten. No es una metodología de portafolio; es el índice que la hace utilizable con más de tres proyectos simultáneos.

### 6.5 Despersonalización

- Eliminar a JC como Decision Owner por defecto. El Decision Owner se **designa por proyecto**.
- Digital Brains, Finance OS y PrimeOps pasan de marco a ejemplos ilustrativos, claramente marcados como tales.
- Anexo G.4 se reescribe: hoy es enteramente sobre esos tres proyectos.
- Las fuentes de §2.1 se generalizan: hoy son todas internas.

---

## 7. Decisiones propuestas — DEC-138 a DEC-151

Todas en estado `PROPOSED`. Ninguna está tomada.

| DEC | Tema | Resolución recomendada | Prio |
|---|---|---|:---:|
| **138** | Despersonalización | El Decision Owner se designa por proyecto y se registra en la clasificación. MB-PDS no nombra personas. Los tres productos internos pasan a ejemplos ilustrativos marcados como tales | P0 |
| **139** | Vía de segregación | **Se invierte DEC-121.** La segunda persona es la vía por defecto en todo proyecto Estándar y Profundo. La segregación compensatoria queda como excepción documentada, aplicable solo cuando el proyecto declare en su clasificación que no dispone de revisor independiente, con motivo y duración. La lista irreducible de cuatro acciones con segunda firma humana se mantiene sin excepción posible | P0 |
| **140** | Mantenimiento distribuido | Se mantiene un mantenedor documental único con la autoridad de DEC-122, y se añade un canal formal para que cualquier equipo proponga cambios mediante Change Request. Las propuestas se resuelven en lote con cadencia declarada, no una a una | P1 |
| **141** | Obligatoriedad y verificación | Tres gates **bloqueantes**: G1 antes de construir, G6 antes de release, G8 antes de producción. El resto son obligatorios pero no bloquean el avance físico. La verificación la ejerce un rol de **Revisor de Gate**, que no puede ser quien implementó. El incumplimiento se escala y se corrige; no se sanciona. Se registra en un índice de cumplimiento por proyecto | P0 |
| **142** | Proyectos con cliente externo | Se crea un anexo normativo propio con contrato, alcance contractual, aceptación, datos del cliente, propiedad intelectual, traspaso, garantía y soporte post-entrega. No se toca el núcleo: el ciclo F0–F7 y los gates siguen siendo los mismos | P0 |
| **143** | Gate de aceptación del cliente | Se crea **G-ACC**, gate especializado obligatorio en todo proyecto con cliente externo. Verifica que el cliente aceptó formalmente el alcance entregado, que la aceptación consta por escrito, y que las discrepancias abiertas están registradas con plan. Se ejecuta antes de G8 cuando hay entrega, o antes del cierre cuando no hay despliegue | P0 |
| **144** | Alcance contractual | Se añade el alcance contractual como baseline distinta de la de producto. Todo cambio evalúa impacto en ambas. Un cambio sin impacto en producto puede tener impacto contractual, y al revés | P1 |
| **145** | Datos del cliente | Se declara propiedad, base de tratamiento, retención, devolución y eliminación al cierre. La devolución o eliminación es requisito del cierre del proyecto, no una cortesía posterior | P1 |
| **146** | Propiedad intelectual y entregables | Cada proyecto con cliente declara qué se entrega, en qué formato, con qué licencia, qué queda en la agencia y qué componentes de terceros van incorporados. Enlaza con DEC-129, cuya criticidad aumenta | P1 |
| **147** | Onboarding | Toda persona que vaya a liderar un gate lee antes el núcleo normativo y el brief de una página. Se declara qué se exige y qué no; no se crea certificación formal | P2 |
| **148** | **Reapertura del alcance (DEC-124)** | Con trabajo de agencia de todo tipo, se **restaura la transversalidad** y se publica el anexo de equivalencias operativas —rollback → plan de reversión del proceso; backup → respaldo de registros y estado previo; feature flag → despliegue por cohorte; health check → indicador de proceso; migración → conversión de registros— en lugar de restringir el alcance. DEC-124 pasa a `SUPERSEDED` | P0 |
| **149** | Pilotos en paralelo | Los pilotos Ligero, Estándar y Profundo pueden ejecutarse en paralelo si los lleva un equipo distinto cada uno. Se mantiene la recomendación de que el Ligero **arranque primero**, aunque sea por días, para calibrar volumen antes de comprometer los otros dos | P1 |
| **150** | Evaluador del piloto | El evaluador es una persona de un equipo distinto al que ejecutó el piloto. Se mantienen las métricas preregistradas | P1 |
| **151** | Severidad SEV-1 | El compromiso de respuesta inmediata a SEV-1 exige turno declarado con responsable primario y respaldo. Sin turno declarado, SEV-1 se define dentro de un horario extendido explícito. MBPDS-RISK-2026-0003 se cierra al declararse el turno | P2 |

---

## 8. Riesgo del propio cambio

**Riesgo principal: que la obligatoriedad produzca cumplimiento aparente.** Una metodología obligatoria con verificación en gates y un equipo que no la escribió tiende a generar artefactos rellenados para pasar el control, no para controlar riesgo. Es el modo de fallo más probable y el más difícil de detectar, porque desde fuera se ve idéntico al cumplimiento real.

Mitigaciones que propongo incorporar en v0.3:

- Los tres gates bloqueantes se verifican por **evidencia**, no por existencia del documento. Un `PROJECT.md` completo con criterios de aceptación vacíos no pasa G1.
- La tabla de fricción del kit de piloto se convierte en artefacto permanente: cada proyecto reporta dónde MB-PDS estorbó. Un proyecto que no reporta fricción alguna es señal de que no la está usando.
- El Revisor de Gate tiene autoridad para detener, y también obligación de registrar cuánto tardó la verificación. Si verificar cuesta más que construir, el problema es el gate.

**Riesgo secundario: sobrecarga del rol de Revisor.** Si una sola persona verifica todos los gates de todos los proyectos, se convierte en el cuello de botella que DEC-140 intenta evitar en el plano metodológico. La verificación debe poder ejercerla cualquier persona con el perfil adecuado que no haya implementado.

---

## 9. Alternativas consideradas

| Alternativa | Por qué no |
|---|---|
| Crear una metodología separada para trabajo con cliente | Produce dos estándares que divergen. El ciclo F0–F7 y los gates sirven igual; lo que falta es un anexo, no un sistema paralelo |
| Mantener DEC-124 y dejar fuera lo no tecnológico | Incompatible con "base obligatoria para todo desarrollo". Un estándar obligatorio que no cubre parte del trabajo genera excepciones desde el primer día |
| Obligatoriedad sin verificación | Es lo que ya ocurre sin metodología. Sin punto de detención, el estándar es una recomendación con más páginas |
| Verificación en todos los gates | Convierte la metodología en un peaje. Tres puntos de bloqueo cubren el riesgo material: empezar a construir sin definición, liberar sin validar, y producir sin autorización |

---

## 10. Recomendación

Aprobar CR-001 con las catorce decisiones propuestas, y emitir **v0.3** con:

1. Despersonalización completa.
2. Anexo nuevo de proyectos con cliente externo, con G-ACC.
3. Bloque nuevo de obligatoriedad, verificación y cumplimiento.
4. Anexo de equivalencias operativas para desarrollos no tecnológicos.
5. Onboarding y cartera como secciones breves.
6. Inversión de la jerarquía de segregación.

**El núcleo no cambia.** F0–F7, los diez gates, los tres perfiles, las doce dimensiones, A0–A4 y el modelo de evidencia se mantienen tal como están. Lo que cambia es quién los ejecuta, para quién, y qué pasa si no se ejecutan.

## 11. Decisión

☐ Aprobado ☐ Aprobado con modificaciones: __________ ☐ Rechazado ☐ Diferido

## 12. Fase de retorno

Conforme a §6.3, un cambio de alcance retorna a **F0**. Aplicado a la propia metodología: MB-PDS vuelve a definición antes de continuar hacia el piloto. El kit de piloto Ligero ya entregado sigue siendo válido y no requiere cambios: es agnóstico al contexto de agencia.

## 13. Próxima acción exacta

Resolver las catorce decisiones DEC-138 a DEC-151 y emitir MB-PDS v0.3 con los seis cambios de §10.
