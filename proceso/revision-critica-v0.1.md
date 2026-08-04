---
document_id: MB-PDS-CLAUDE-ARCH-REVIEW
title: MB-PDS — Revisión crítica de arquitectura metodológica (Claude)
version: 0.1
status: REVIEW_OUTPUT
review_target: MB-PDS_Main_Brain_Product_Development_System_v0.1_REVIEW_CANDIDATE.md
reviewer: Claude (claude-opus-5)
mode: FULL_JC — máxima exhaustividad, sin postura confirmatoria
owner_of_decisions: JC / Main Brain
date: 2026-08-04
scope_note: Fase 1 del paquete de revisión. No incluye MB-PDS_Claude_Proposed_v0.2.md.
---

# MB-PDS — Architecture Review v0.1

## 0. Cómo leer este documento

Cada hallazgo distingue explícitamente cinco capas, según la restricción §4 del brief:

- **HALLAZGO:** qué está mal, incompleto o ambiguo.
- **EVIDENCIA:** cita verificable dentro del paquete v0.1. Toda evidencia es literal o referenciable; no se cita nada que no esté en el material entregado.
- **INFERENCIA:** qué se deduce de la evidencia. Marcada siempre como inferencia, no como hecho.
- **RECOMENDACIÓN:** propuesta de solución concreta (obligatoria por §7.13 del propio MB-PDS).
- **DECISIÓN REQUERIDA:** si necesita resolución de JC o puede resolverla el mantenedor documental.

**Advertencia de alcance de la evidencia.** No tuve acceso a LIP-001, la Guía Simple de Construcción, los Finance OS Review Briefs, PrimeOps ni los documentos de Digital Brains. El brief los lista como anexos de contexto (§3) pero no fueron incluidos en el paquete. Por lo tanto:

- Las preguntas 8–11 y 23 del brief se responden **solo** sobre lo que MB-PDS declara de sí mismo, no sobre la coherencia real con esas fuentes.
- Ningún hallazgo de este documento afirma contradicción con LIP-001 o la Guía Simple. Donde el riesgo existe, se marca como **inferencia no verificable** y se traslada a Open Questions.

**Referencias de sección.** Uso la numeración tal como aparece en el documento, con la forma `#N` para títulos de primer nivel y `§X.Y` para subsecciones. Como se explica en H-C1, ambas numeraciones están desalineadas en el original; donde hay ambigüedad cito el título literal.

---

## 1. Resumen ejecutivo

MB-PDS v0.1 es un documento sustancialmente mejor que la mayoría de metodologías internas que se escriben para equipos de este tamaño. El esqueleto —F0–F7, gates proporcionales, tres perfiles, taxonomía de componentes, propiedad de datos, niveles de autonomía de IA— es coherente, está bien fundamentado y resuelve problemas reales que Main Brain ya está enfrentando (PrimeOps y Finance OS son evidencia de eso). No requiere rediseño.

Sin embargo, **no está listo para piloto en su forma actual**, por cuatro razones de naturaleza distinta:

1. **Un bloqueante de ejecutabilidad, no de diseño.** El perfil Profundo exige segregación de responsabilidades en acciones críticas (§43.3, §44.2). Finance OS es Profundo por definición propia (§162). El equipo real es una persona más agentes de IA. MB-PDS declara que un segundo agente no reemplaza la aprobación humana en decisiones de negocio, riesgo o responsabilidad legal (§44.3), y que la coincidencia entre modelos no es evidencia (§74.2, MBPDS-DEC-037). El documento no cierra ese triángulo. La consecuencia previsible no es que Finance OS se detenga: es que se abra un flujo permanente de excepciones, que es exactamente lo que §50.4 prohíbe. Esto está reconocido como MBPDS-OBS-017 "Abierta", pero está clasificado como un asunto de delegación cuando en realidad es la condición de viabilidad de todo el perfil Profundo.

2. **Defectos estructurales verificables que degradan la trazabilidad.** La numeración de títulos y subsecciones está desalineada en prácticamente todo el documento (`# 25. Gate de Arquitectura Modular` contiene `## 27.1`–`27.6`). Existen cuatro secciones tituladas "Propósito del bloque". Hay dos plantillas canónicas distintas para el mismo artefacto Gate Record (#47 y #156). Hay tres taxonomías divergentes de resultado de gate (§27.5, §40.4, §57.2). Los Apéndices A y C duplican documentos separados del paquete, y el Apéndice C es una copia **parcial y divergente** del Open Issues Register. Cada uno de estos defectos viola una regla que el propio documento establece (§155.5, §160.4, §48.2). No son cosméticos: hacen que una referencia cruzada del tipo "§27.3" sea ambigua, y una metodología cuyo valor central es la trazabilidad no puede tener referencias ambiguas.

3. **Omisiones de control materiales, concentradas donde el sistema es más novedoso: la IA.** MB-PDS define A0–A4 con cuidado, pero no define dónde se registra qué autonomía se otorgó, a qué agente, en qué ambiente, quién la aprobó y cuándo expira. Los eventos auditables (§121.1–121.2) no incluyen la identidad del agente ni la versión del modelo. El inventario de supply chain (§137.1) no incluye modelos de IA ni prompts de sistema como dependencias versionadas. El resultado es que el componente con mayor autonomía operativa del ecosistema es el menos trazable. Adicionalmente: no hay cifrado en reposo en ninguna parte del documento salvo backups, no hay control de licencias antes de comercializar módulos (§9 objetivo 9), y no hay verificación de supply chain en G8.

4. **Volumen y taxonomías desproporcionados frente a la capacidad real de ejecución.** El documento tiene ~192 secciones. Define aproximadamente 60 artefactos nominales, 6 artefactos de continuidad solapados y unas 80 etiquetas de estado repartidas en 10 taxonomías. Su propia regla §48.1 exige que todo artefacto responda qué decisión habilita y quién lo usa; el documento no supera ese test aplicado sobre sí mismo. PA-010 lo deja abierto deliberadamente y hace bien. Hay un riesgo adicional específico y poco obvio: MB-PDS está diseñado para ejecutarse **con agentes de IA**, y un normativo de este tamaño no cabe cómodamente en la ventana de contexto de un agente junto con el contexto del proyecto. En la práctica, cada agente aplicará un subconjunto distinto de MB-PDS y nadie lo notará.

**Dictamen:** `APPROVABLE_WITH_MAJOR_CHANGES`. Detalle y condiciones en §7.

**Lo que NO recomiendo cambiar.** Antes de la lista de problemas conviene fijar lo que está bien y no debe tocarse en v0.2: el ciclo F0–F7; la separación LIP-001 / MB-PDS; el principio de dimensión dominante (§32.2); la regla de menor carga suficiente (§34.5); la lista de "evidencia no suficiente por sí sola" (§74.2); la prohibición de consenso artificial (§47.4); H0–H3 para dependencia del hub; los criterios que *no* justifican separación física (§13.4). Son las partes con mayor densidad de aprendizaje real y menor riesgo de deriva.

---

## 2. Fortalezas

Las enumero con precisión porque varias son poco comunes y conviene protegerlas de la simplificación que vendrá en v0.2.

**F-01 — La separación LIP-001 / MB-PDS está bien resuelta y bien defendida.**
§55.3 declara explícitamente que la pre-etapa no es F0, y §6 dice que "MB-PDS no debe repetir mecánicamente LIP-001". Esa frontera es la que más frecuentemente se pierde en metodologías internas. Está sostenida además por MBPDS-DEC-042. Ver H-M03 para un residuo menor.

**F-02 — El principio de dimensión dominante (§32.2) es correcto y contraintuitivo.**
Rechazar promedios que ocultan un riesgo crítico ("Una función técnicamente simple que procesa pagos puede requerir perfil Profundo") es la decisión de diseño más valiosa del bloque de proporcionalidad. Combinado con §32.3 (perfil global + controles especializados superiores) evita el fallo clásico de elevar todo el proyecto por un solo riesgo.

**F-03 — La lista de evidencia insuficiente (§74.2) es el mejor párrafo del documento.**
"'Claude dijo que funciona'", "'no apareció error'", "'dos modelos coincidieron'". Es operativamente ejecutable, no retórico, y ataca el modo de fallo específico de un equipo que trabaja con IA. §47.4 (prohibición de consenso artificial) lo complementa.

**F-04 — La distinción servicio vs biblioteca (§15.4) y el gate de nueve condiciones para crear un servicio compartido (§15.3).**
Es la defensa más efectiva del documento contra la proliferación de infraestructura. La condición 8 ("que no corresponda simplemente a una biblioteca reutilizable") y la 9 ("que no se está anticipando una escala inexistente") son exactamente las preguntas correctas.

**F-05 — §13.4 "Motivos que no justifican por sí solos una separación".**
Nombrar explícitamente "se ve más moderno" y "posibilidad hipotética de venderlo algún día" es lo que hace que una regla anti-microservicios funcione en la práctica. Responde afirmativamente a la pregunta 11 del brief, con la reserva de H-M07.

**F-06 — H0–H3 (§14.5) como clasificación de dependencia operacional del hub.**
Es una abstracción de cuatro niveles, no once. Es memorizable, se puede declarar en el manifest, y hace verificable la regla de que el hub no sea punto único de falla. Contraste deliberado con las taxonomías de 15 estados del bloque de gobierno (H-A08).

**F-07 — La regla de causa raíz para el retorno de fase (§84.1).**
"La fase de retorno debe corresponder a la causa, no solo al lugar donde se detectó el problema", con los tres ejemplos. Responde la pregunta 4 del brief. Es correcta y ejecutable.

**F-08 — La "próxima acción exacta" con ejemplo incorrecto y correcto (§96.4).**
El contraste entre "Continuar con el proyecto" y "Abrir ARCHITECTURE_v0.3, resolver ADR-2026-0007 y actualizar el modelo de tenancy antes de reabrir G2" convierte una consigna vaga en un criterio verificable. Debería replicarse ese patrón (ejemplo malo/bueno) en al menos cinco lugares más del documento; ver E-14.

**F-09 — La honestidad del estado documental.**
§"Estado del documento", el Apéndice D y el PreAudit Log declaran limitaciones en lugar de ocultarlas. PA-010, PA-011 y PA-012 quedan explícitamente ABIERTOS. Eso es lo que hace que esta revisión pueda ser útil en lugar de ceremonial.

**F-10 — El bloque de datos (#14, #112–#115) es sólido.**
Propietario único de la verdad, duplicación controlada con condiciones (§16.5), prohibición de acceso directo (§16.3), clasificación de datos (§16.8). Con las excepciones de H-A05 (cifrado en reposo) y H-M12, es el bloque técnicamente más maduro.

**F-11 — La distinción evento / API / webhook / lote / deep link / biblioteca (§17.2)** con criterio de uso para cada una, y el sobre mínimo de evento (§19.2) con `correlation_id`, `organization_id` y `event_version`. Es directamente implementable.

**F-12 — MB-PDS se somete a su propio gobierno (#173).**
Change Request, DEC, changelog y aprobación para cambiar la metodología. La coherencia es real. El problema es que no nombra al responsable; ver H-C05.

---

## 3. Hallazgos críticos

Criterio de "crítico": bloquea el piloto, o hace que la metodología se incumpla estructuralmente en el primer proyecto que la aplique, o deja sin control un riesgo material.

---

### H-C01 — La segregación exigida en perfil Profundo no es ejecutable con el equipo real, y el documento no lo resuelve

**HALLAZGO.** MB-PDS exige separación de responsabilidades o revisión independiente para acciones críticas en proyectos Profundos, y simultáneamente cierra las tres vías por las que un equipo de una persona más IA podría cumplirla. No hay una cuarta vía definida.

**EVIDENCIA.**
- §43.3: "Las siguientes responsabilidades deberán separarse o someterse a revisión independiente: implementación y aprobación de producción; diseño de permisos y validación de seguridad; migración y aceptación de reconciliación; cambio financiero y aprobación funcional; creación de secretos y revisión de acceso; y modificación arquitectónica transversal y aprobación."
- §44.1: la misma entidad no debería proponer, implementar, validar, aprobar y liberar "sin ningún control independiente".
- §44.3 admite "segundo agente con instrucción crítica independiente" como mecanismo, pero cierra: "Un segundo agente no reemplaza automáticamente la aprobación humana cuando la decisión corresponde a negocio, riesgo o responsabilidad legal."
- §74.2 y MBPDS-DEC-037: "dos modelos coincidieron" no es evidencia.
- §42.1: "En proyectos de Main Brain, JC será normalmente el propietario de decisión, salvo delegación expresa."
- §162 clasifica Finance OS como Profundo, con integridad crítica y datos financieros y personales.
- MBPDS-OBS-017: "Definir autoridad delegable cuando JC no sea aprobador operativo. | Abierta".
- §50.4: "No se utilizarán excepciones para ocultar: falta de tiempo, falta de responsable, riesgo no aceptado, o incumplimiento conocido."
- §88.7: "Un riesgo relevante sin responsable constituye bloqueante."

**INFERENCIA.** Si JC es simultáneamente Decision Owner, responsable funcional, arquitecto y —en la práctica— quien opera los agentes que implementan, entonces en cada acción de la lista de §44.2 se produce la concentración que §44.1 prohíbe. Las salidas disponibles son tres y ninguna funciona: (a) el segundo agente, bloqueado por §44.3 para las decisiones que más importan; (b) la excepción metodológica, que al repetirse cae bajo §50.3 y debe convertirse en cambio de estándar, no en práctica; (c) incorporar un revisor humano, que es una decisión de recursos que el documento no puede tomar. Inferencia: MB-PDS v0.1 no es aplicable al perfil Profundo en el equipo actual sin una decisión explícita de JC previa al piloto.

**RECOMENDACIÓN.** Introducir en v0.2 un mecanismo de **segregación compensatoria** para equipos pequeños, con tres componentes:

1. **Control automatizado como sustituto parcial.** Definir qué controles deterministas y auditables (tests de RLS que fallan el pipeline, checks de migración, verificación de que el rollback ejecutó, diff obligatorio sobre archivos de permisos) cuentan como "revisión independiente" para acciones concretas. El criterio: el control debe poder fallar sin intervención humana y su resultado debe ser evidencia según §143.
2. **Revisión diferida obligatoria.** Cuando no exista segunda persona, permitir aprobación unipersonal con revisión posterior obligatoria dentro de un plazo, registrada como riesgo aceptado con trigger de cierre. Esto convierte una violación silenciosa en deuda visible, que es lo que #87 ya sabe gestionar.
3. **Lista corta e irreducible de acciones que exigen segunda firma humana**, sin excepción posible. Mi propuesta de lista mínima: migración destructiva en producción, cambio de política de tenancy o RLS en producción, creación o rotación de secretos de producción, y compromiso financiero o legal externo. Todo lo demás admite compensación.

Adicionalmente: reclasificar MBPDS-OBS-017 de "Abierta" a **bloqueante de piloto** y moverlo al Risk Register con propietario JC, conforme a §88.7.

**DECISIÓN REQUERIDA.** JC. Es una decisión de riesgo aceptado y de recursos, no metodológica. Ver Q-01 en Open Questions.

---

### H-C02 — G3 progresivo contradice el límite de arrastre de condiciones y la prohibición de trasladar condiciones de seguridad

**HALLAZGO.** El diseño de G3 como gate progresivo es correcto y valioso, pero colisiona frontalmente con dos reglas del bloque de gobierno. Tal como está escrito, G3 solo puede funcionar violando §72.4, y su cierre "con excepción" viola §72.2 y MBPDS-DEC-070.

**EVIDENCIA.**
- §68.2: "G3 es progresivo. Datos y Seguridad se revisan: 1. en diseño arquitectónico, 2. en foundation, 3. en implementación, 4. y se cierran con evidencia en F5."
- §72.4: "Una condición no deberá atravesar más de dos gates sin: cerrarse, reaprobarse explícitamente, o convertirse en riesgo aceptado por el Decision Owner." (También MBPDS-DEC-057.)
- §72.2: "Condición bloqueante. No puede trasladarse si afecta: seguridad crítica, acceso cruzado, integridad financiera, pérdida de datos, obligación legal, migración, rollback, o responsabilidad operativa."
- §65.6: "G3 Datos y Seguridad deberá cerrarse definitivamente antes de producción, **salvo excepción formal no crítica**."
- §144.5 (checklist G3): "[ ] G3 listo para cierre o condiciones registradas."
- MBPDS-DEC-070: "La deuda crítica de seguridad, datos o finanzas será bloqueante para producción."

**INFERENCIA.** Un G3 abierto desde F1 hasta F5 atraviesa por diseño G2/G2-M, G4, G5 y G6: cuatro gates. Si sus condiciones abiertas son de seguridad o tenancy —que es precisamente su materia— entonces §72.2 dice que no pueden trasladarse en absoluto, mientras §68.2 exige que se trasladen. La cláusula "salvo excepción formal no crítica" de §65.6 es la única salida, pero es circular: define como no crítica una condición del gate cuyo objeto es lo crítico, y no dice quién califica esa criticidad ni con qué criterio. Inferencia: en la práctica esta ambigüedad se resolverá siempre a favor de avanzar, porque la alternativa detiene el release.

**RECOMENDACIÓN.**
1. Redefinir G3 explícitamente como **gate con checkpoints nominados**, no como una condición arrastrada: `G3.a` en F1 (diseño de datos y modelo de amenazas), `G3.b` en F3 (controles implementados: tenancy, secretos, auditoría base), `G3.c` en F5 (evidencia de pruebas de acceso permitido/denegado y cierre). Cada checkpoint aprueba o rechaza su propio alcance. Así ningún checkpoint arrastra condiciones y §72.4 deja de aplicar por construcción.
2. Declarar en §72.4 la excepción explícita: "Los gates progresivos con checkpoints nominados no cuentan como arrastre."
3. Eliminar "salvo excepción formal no crítica" de §65.6 y sustituirlo por: "G3.c debe cerrarse antes de G8 sin excepción cuando existan datos personales, financieros, regulados o tenancy multiempresa. En cualquier otro caso, la excepción requiere aprobación nominal del Decision Owner y control compensatorio verificado."

**DECISIÓN REQUERIDA.** Mantenedor documental para 1 y 2; JC para 3 (define un umbral de riesgo aceptado).

---

### H-C03 — Coexisten dos plantillas canónicas de Gate Record y tres taxonomías de resultado de gate

**HALLAZGO.** El artefacto que sostiene toda la trazabilidad de gates está definido dos veces con contenidos distintos, y su campo más importante —el resultado— tiene tres listas de valores incompatibles en el mismo documento.

**EVIDENCIA.**
- Plantilla 1, sección "#47. Registro de aprobación de gates": campos Proyecto, Gate, Fecha, Perfil, Responsable de revisión, Alcance revisado, Evidencia, Riesgos y bloqueantes, Condiciones, Resultado, Aprobadores, Próxima acción exacta, Fecha de reapertura.
- Plantilla 2, sección "#156. Plantilla GATE_RECORD.md": añade Gate ID, Fase, Criterios evaluados, Artefactos y versiones, **Excepciones**, Reviewer, Reapertura. No incluye "Fecha de reapertura, si aplica" con ese nombre.
- Resultados de gate, versión A (§27.5, Gate de Arquitectura Modular): APPROVED, APPROVED_WITH_CONDITIONS, REWORK_REQUIRED, EXPERIMENT_REQUIRED, REJECTED, BUSINESS_DECISION_REQUIRED, **SECURITY_OR_COMPLIANCE_REVIEW_REQUIRED**. No incluye PAUSED.
- Resultados de gate, versión B (§40.4, marco general): los anteriores más **PAUSED**, y con **SPECIALIST_REVIEW_REQUIRED** en lugar de SECURITY_OR_COMPLIANCE_REVIEW_REQUIRED.
- Resultados de gate, versión C (§57.2, estado de gate): añade NOT_REVIEWED, IN_REVIEW, REOPENED sobre la versión B.
- Regla incumplida, §155.5: "No deberán coexistir dos artefactos canónicos para la misma responsabilidad sin: jerarquía, sincronización, o decisión explícita."
- Regla incumplida, §160.4: "Los estados deberán pertenecer a taxonomías definidas, no inventarse libremente en cada archivo."

**INFERENCIA.** No hay jerarquía declarada entre las dos plantillas ni entre las tres listas. Inferencia: cualquier automatización futura sobre gate records (§175.6 la contempla explícitamente: "gates asistidos", "Project Index automático") fallará o consolidará silenciosamente una de las variantes. Además, un agente de IA que redacte un Gate Record elegirá la plantilla que tenga más cerca en su ventana de contexto.

**RECOMENDACIÓN.**
1. Eliminar la plantilla de #47 y dejar #156 como única canónica, con una referencia cruzada desde #47.
2. Definir una taxonomía única de resultado de gate. Propuesta: `NOT_REVIEWED`, `IN_REVIEW`, `APPROVED`, `APPROVED_WITH_CONDITIONS`, `REWORK_REQUIRED`, `EXPERIMENT_REQUIRED`, `PAUSED`, `REJECTED`, `BUSINESS_DECISION_REQUIRED`, `SPECIALIST_REVIEW_REQUIRED`, `REOPENED`. Tratar `SECURITY_OR_COMPLIANCE_REVIEW_REQUIRED` como un valor del campo *especialidad* dentro de `SPECIALIST_REVIEW_REQUIRED`, no como un resultado distinto — de lo contrario habrá que crear uno por especialidad (legal, financiero, privacidad, accesibilidad...) y la taxonomía crecerá sin control.
3. Publicar esa lista una sola vez, en #36, y que todas las demás secciones la referencien en lugar de reproducirla.

**DECISIÓN REQUERIDA.** Mantenedor documental. No requiere JC.

---

### H-C04 — Las acciones de agentes de IA no son auditables ni registrables: falta el artefacto y falta el campo

**HALLAZGO.** MB-PDS apuesta estructuralmente por agentes con autonomía A0–A4, incluida ejecución en producción (A4). No define dónde se registra la autonomía concedida, ni incluye la identidad del agente en el registro de auditoría. El componente con mayor capacidad de acción es el menos trazable del sistema.

**EVIDENCIA.**
- §45.2: "Que una IA tenga A3 en un proyecto no significa que tenga A3 en otro proyecto, en producción, para seguridad, para datos, o para decisiones de negocio." Establece la regla pero no el registro.
- §144 (catálogo maestro de artefactos, nueve familias): no existe ningún artefacto de autonomía de agentes. La familia "Gobierno, decisiones y riesgos" lista DECISION_REGISTER, ADR_REGISTER, RISK_REGISTER, CHANGE_REGISTER, GATE_REGISTER, ISSUE_REGISTER, INCIDENT_REGISTER, EXCEPTION_REGISTER. Ninguno cubre autonomía.
- §158.2 (estructura de carpetas): `00_GOVERNANCE/` contiene DECISIONS, ADR, GATES, RISKS, CHANGES, EXCEPTIONS. No hay equivalente.
- §121.1 (eventos auditables): login, cambio de permisos, exportación, creación, aprobación, anulación, reverso, eliminación, cambio de configuración, acción administrativa.
- §121.2 (contenido de un evento auditable): "actor, acción, recurso, tenant, fecha, origen, resultado, correlation ID, y motivo cuando corresponda". "Actor" no está tipificado ni obliga a distinguir humano de agente, ni a registrar modelo o versión.
- §116.1 sí reconoce al agente como identidad trazable ("usuario, servicio, agente, automatización, o administrador"), lo que confirma que la omisión en #111 es una brecha y no una decisión.
- §132.6: "Los agentes solo podrán ejecutar acciones A4 previamente aprobadas y observables." No dice dónde consta esa aprobación.
- MBPDS-DEC-035: "La autonomía se asignará por proyecto, ambiente y acción; no se heredará globalmente."

**INFERENCIA.** Sin registro de concesión, la regla de no herencia (§45.2) es inverificable: no hay forma de responder "¿qué autonomía tenía este agente cuando ejecutó esto?". Sin identidad de agente en auditoría, un incidente causado por una acción A3/A4 no puede atribuirse ni analizarse en el postmortem (§89.8 exige línea de tiempo y causa raíz). Inferencia: la primera vez que un agente ejecute una migración en staging y algo falle, la reconstrucción dependerá de la memoria de la sesión, que es exactamente lo que D8-lite existe para evitar.

**RECOMENDACIÓN.**
1. Crear el artefacto `AI_AUTONOMY_REGISTER.md` en la familia de gobierno y en `00_GOVERNANCE/`. Campos mínimos: `grant_id`, agente y modelo, versión o identificador de configuración, proyecto, ambiente, nivel A0–A4, acciones permitidas, acciones explícitamente prohibidas, controles automáticos exigidos, aprobador humano, fecha de concesión, fecha o evento de expiración, evidencia de revisión, estado.
2. Hacerlo obligatorio (`O`) cuando se conceda A2 o superior en cualquier ambiente, y en todo perfil Profundo.
3. Ampliar §121.2 para exigir, cuando el actor sea un agente: `actor_type` (human | service | agent), `agent_id`, `model`, `autonomy_level`, `grant_id`, y el humano responsable de la concesión.
4. Añadir a §111 (eventos auditables) una entrada explícita: "acción ejecutada por agente de IA con nivel A2 o superior".
5. Añadir al checklist G8 (#137) un ítem: "Autonomías A3/A4 vigentes revisadas, con expiración definida".

**DECISIÓN REQUERIDA.** Mantenedor documental puede redactarlo; JC debe aprobar quién concede autonomía A3/A4 (ver Q-04).

---

### H-C05 — MB-PDS incumple sus propias reglas de propiedad: no tiene mantenedor asignado

**HALLAZGO.** El documento exige responsable nominal para riesgos, módulos, datos, secretos, alertas y feature flags, y declara que un producto sin propietario debe retirarse. No se asigna propietario de mantenimiento a sí mismo.

**EVIDENCIA.**
- §185.3: "Responsables **posibles**: propietario estratégico, mantenedor documental, revisor arquitectónico, responsable de plantillas, y responsable de adopción." (Énfasis en "posibles": es un catálogo de roles, no una asignación.)
- §185.1 asigna la propiedad a "JC / Main Brain" y §185.2 la custodia a "Digital Brains / Cerebros Digitales", que es un conjunto de documentos, no una persona.
- §88.7: "Un riesgo relevante sin responsable constituye bloqueante."
- §25.2: "Un módulo sin responsable operativo no deberá pasar a producción."
- §67.13: un producto deberá retirarse cuando "no tiene propietario".
- §175.2 (Etapa A de adopción) lista seis acciones sin responsable nominal para ninguna.
- §149 declara que "MB-PDS deberá mantener un índice `TEMPLATE_REGISTRY.md`" sin decir quién.

**INFERENCIA.** Tras el piloto habrá cambios en plantillas, taxonomías y checklists. Sin un mantenedor nominal con capacidad de decisión sobre cambios no estratégicos, o bien cada cambio escala a JC —lo que reproduce el cuello de botella de H-C01 en el plano metodológico—, o bien los proyectos empiezan a divergir localmente. Inferencia: la segunda opción es la que ocurre por defecto, y es indetectable hasta que dos proyectos discrepan en un gate.

**RECOMENDACIÓN.**
1. Nombrar en v0.2 un **mantenedor documental** con autoridad explícita para: correcciones editoriales, renumeración, unificación de taxonomías, y actualización de plantillas que no cambien el significado de un control. Todo lo demás sigue el gobierno de #173 (Change Request + DEC + aprobación de JC).
2. Definir cadencia mínima de revisión de MB-PDS: al cierre de cada piloto y al menos una vez tras cada incidente SEV-1/SEV-2 que produzca aprendizaje metodológico (§89.9 ya lo contempla como posibilidad; convertirlo en obligación).
3. Registrar "MB-PDS sin mantenedor" como riesgo en el Risk Register hasta que se cierre, conforme a §88.7.

**DECISIÓN REQUERIDA.** JC. Es una asignación de responsabilidad.

---

### H-C06 — El documento se declara transversal pero sus controles obligatorios son de software; no hay equivalencias para iniciativas no tecnológicas

**HALLAZGO.** MB-PDS afirma aplicarse a procesos operativos, servicios estructurados y capacidades de negocio, y MBPDS-DEC-004 lo formaliza. Los gates obligatorios y sus checklists exigen artefactos que no tienen equivalente fuera de software. La única mitigación es una nota de cuatro líneas.

**EVIDENCIA.**
- §4 (definición oficial): MB-PDS debe poder utilizarse en "procesos operativos", "servicios estructurados", "proyectos híbridos de negocio y tecnología".
- §5: "MB-PDS no es una metodología exclusiva de software."
- MBPDS-DEC-004: "MB-PDS será transversal y no exclusivo de software."
- Checklist G8 (#137): exige "Migración", "Backup", "Rollback/roll-forward", "Feature flags", "Monitoreo", "Alertas", "Accesos productivos". Ninguno tiene traducción evidente para, por ejemplo, un cambio de proceso de cobranza.
- Checklist G4 (#135): repositorio, pipeline, migraciones versionadas, health checks, tenancy.
- §158.4 es la única adaptación provista, y es puramente nominal: "Architecture → Operating Model. Build → Implementation. Release → Launch. Runbook → Operating Manual."
- §35 (matriz de artefactos) no distingue tipo de iniciativa; distingue solo perfil.

**INFERENCIA.** Un proyecto no tecnológico bajo perfil Estándar tendrá que declarar `NOT_APPLICABLE` en la mayoría de ítems de G4, G6 y G8 (§161.2 lo permite). Inferencia: un gate cuyos ítems son mayoritariamente no aplicables deja de ser un control y pasa a ser un trámite, que es precisamente el fallo que §40.2 quiere evitar. El riesgo real no es que el proceso falle: es que la primera iniciativa no tecnológica que pase por MB-PDS genere la percepción de que la metodología es burocracia, y eso contamine la adopción de los casos donde sí aporta.

**RECOMENDACIÓN.** Elegir una de dos, no ambas:

- **Opción A (recomendada para v0.2):** restringir el alcance declarado. MB-PDS v0.2 aplica a iniciativas con componente de sistema, datos o automatización. Las iniciativas puramente organizacionales usan un perfil derivado a definir después del piloto. Esto es honesto, reduce el documento y no bloquea nada hoy.
- **Opción B:** mantener el alcance transversal y añadir un anexo de equivalencias operativas obligatorio: rollback → plan de reversión del proceso; backup → respaldo de registros y estado previo; feature flag → despliegue por cohorte o piloto parcial; health check → indicador de proceso; migración → conversión de registros. Sin ese anexo, la afirmación de transversalidad no está sostenida.

**DECISIÓN REQUERIDA.** JC. Cambia el alcance declarado de la metodología y afecta a MBPDS-DEC-004.

---

## 4. Hallazgos altos

Criterio: no bloquean el piloto, pero producirán incumplimiento, retrabajo o riesgo no controlado dentro del primer ciclo si no se corrigen.

---

### H-A01 — "Material" y "proporcional" gobiernan casi todos los controles y no están definidos

**EVIDENCIA.** "Material/materialmente" dispara: la obligación de Change Request (§83.2 "incorpora una capacidad material"), el retorno de fase (§56.4 "es obligatorio retornar cuando cambie materialmente..."), la reapertura de gates (§56.5, §27.6), la revisión de decisiones (§77/§85.1 "toda decisión material deberá poder reconstruirse"), la exposición de contradicciones (§3 "ante una contradicción material"), y la regla de cambio acumulativo (§84.2). "Proporcional" gobierna evidencia (§74.3), gates (§48.9), pruebas (§109.3), documentación y prácticamente toda la aplicación de perfiles. Ninguno de los dos aparece en "Convenciones terminológicas", que sí define Project Seed, Foundation, Operacionalización, Gate, Main Brain Hub, Project Index, D8-lite y Módulo.

**INFERENCIA.** Ambos términos operan como interruptores de control y como válvulas de escape simultáneamente. Bajo presión de fecha, "no es material" es la salida de menor costo y es indiscutible porque no hay criterio.

**RECOMENDACIÓN.** Definir "material" con un test operativo de tres condiciones, cualquiera de las cuales lo activa: (a) cambia una decisión aprobada, un contrato público, la propiedad de un dato, el modelo de permisos o el alcance aprobado; (b) obliga a reabrir un gate ya aprobado; (c) modifica el riesgo residual aceptado por el Decision Owner. Definir "proporcional" por referencia: proporcional = el nivel exigido por el perfil aprobado y sus controles especializados según §32.3, no un juicio caso a caso. Incorporar ambos a Convenciones terminológicas.

**DECISIÓN REQUERIDA.** Mantenedor documental. JC solo si discrepa del test propuesto.

---

### H-A02 — Las leyendas de las matrices no cubren los valores que las matrices usan

**EVIDENCIA.** §35 declara la leyenda: "**O:** obligatorio. **C:** condicional. **I:** integrado dentro de otro documento. **N:** normalmente no requerido." La tabla usa además: `O/I`, `C/I`, `C/O`, `N/C`, `I/C`, `N/C`, `O básico`, `O completo`, `O cuando integra`, `O cuando migra`. La tabla §41.2 (gates por perfil) usa `O/I`, `C/O` sin declarar leyenda alguna. La tabla §100 (pruebas por profundidad) usa `O cuando hay lógica`, `O en flujos principales`, `O por riesgo`, `O formal`, `O breve`, `Básica`, `O básica`, `O según producto`. La tabla §94 (continuidad por perfil) usa `I/C`, `N/C`, `C/O`, `O en producción`, `O cuando cambia responsable`.

**INFERENCIA.** Estas cuatro tablas son las que el equipo consultará a diario: son la interfaz operativa de toda la metodología. Con doce combinaciones no definidas, dos personas —o dos agentes— derivarán obligaciones distintas de la misma celda. Inferencia: es el defecto con mayor probabilidad de producir incumplimiento involuntario, precisamente porque parece cosmético.

**RECOMENDACIÓN.** Reducir a cuatro valores puros y mover toda condicionalidad a una columna "Condición de obligatoriedad" con texto explícito. Ejemplo: fila `Plan de migración` → Ligero `C`, Estándar `C`, Profundo `O`, Condición: "obligatorio siempre que exista migración de datos, en cualquier perfil". Es más largo y es inequívoco. Aplicar a §35, §41.2, §94 y §100.

**DECISIÓN REQUERIDA.** Mantenedor documental.

---

### H-A03 — No existe cifrado en reposo en ninguna parte del documento salvo backups

**EVIDENCIA.** §21 (seguridad entre módulos) exige "cifrado en tránsito". §115.3 lista "cifrado" sin calificar, entre autenticación, autorización, mínimo privilegio, segregación, secretos, validación, auditoría, sesiones, rate limiting, aislamiento, backups y monitoreo. §126.4 (backups) sí exige considerar "cifrado". Las secciones de datos (#112 gobierno de datos, #115 retención, #16 propiedad de datos, checklist G3 §144.3) no lo mencionan. §162 clasifica Finance OS como Profundo con "datos financieros y personales".

**INFERENCIA.** Un checklist G3 que enumera propietario, fuente de verdad, sensibilidad, retención, integridad y eliminación, pero omite cifrado en reposo, dará por cerrado el gate de datos de un sistema financiero multiempresa sin haberlo evaluado nunca. Inferencia: la omisión es de redacción, no de criterio —el documento evidentemente conoce el tema—, pero un checklist se aplica literalmente.

**RECOMENDACIÓN.** Añadir a §144.3 (checklist G3 – Datos): "[ ] Cifrado en reposo definido para datos clasificados como sensibles, financieros, personales o regulados, o justificada su ausencia." Añadir a §115.3 la distinción explícita "cifrado en tránsito y en reposo". Añadir a §16.8 (clasificación de datos) que la clasificación determina también el requisito de cifrado, junto a controles, logs, acceso y retención.

**DECISIÓN REQUERIDA.** Mantenedor documental.

---

### H-A04 — Supply chain existe como sección pero no aparece en ningún gate de release

**EVIDENCIA.** #127 define inventario, versionado, evaluación, vulnerabilidades, dependencias transitivas, SBOM, proveedores SaaS y vendor lock-in. #128 define política de actualizaciones. Checklist G3 (§144.4) incluye un único ítem: "[ ] Dependencias revisadas." Checklist G4 (#135): "[ ] Dependencias versionadas." Checklist G6 (#136): "[ ] Secretos revisados" en el bloque de seguridad; no hay ítem de vulnerabilidades ni licencias. Checklist G8 (#137): ningún ítem de dependencias. MBPDS-OBS-040 "Exigencia de SBOM | Revisión externa" está abierta. §9 objetivo 9 declara la intención de "comercializar módulos individualmente o como parte de una suite".

**INFERENCIA.** Una vulnerabilidad crítica conocida en una dependencia directa no bloquea el paso a producción en ningún punto del flujo. Y para el objetivo comercial declarado, no hay ningún control de licencias: un módulo con una dependencia copyleft fuerte puede llegar a distribución sin que ningún gate lo haya mirado. Inferencia: el riesgo de licencias es el más caro de descubrir tarde, porque su remediación es reescribir, no parchear.

**RECOMENDACIÓN.**
1. Añadir a G6 (#136), bloque Seguridad: "[ ] Vulnerabilidades conocidas de severidad alta/crítica corregidas o aceptadas con evidencia y responsable."
2. Añadir a G8 (#137): "[ ] Inventario de dependencias actualizado" y "[ ] Licencias verificadas y compatibles con el modelo de distribución previsto."
3. Elevar la verificación de licencias a **obligatoria** en cualquier módulo clasificado como comercializable o distribuible a terceros, con independencia del perfil. Es un elevador automático de los que pide la pregunta 7 del brief.
4. Resolver MBPDS-OBS-040: proponer SBOM obligatorio solo para módulos distribuidos a terceros, y opcional en el resto.

**DECISIÓN REQUERIDA.** JC para el punto 3 (afecta al objetivo comercial); mantenedor para el resto.

---

### H-A05 — No hay regla explícita de que el GO/NO-GO de producción deba ser humano

**EVIDENCIA.** §7.5 (control estratégico humano) prohíbe a la IA "liberar a producción sin el gate correspondiente" — condiciona el gate, no el aprobador. §42 (matriz de acciones): "Deploy producción | Propuesta: Release owner | Ejecución: Equipo/IA controlada | Aprobación mínima: Gate de Producción". §67.8 (criterios G8) termina en "autorización go/no-go" sin nominar aprobador. §133.6 define los valores GO / GO_WITH_CONDITIONS / NO_GO / ROLLBACK_PREPARED / DEFERRED, sin decir quién los emite. §45.1 (tabla de autonomía por ambiente): "Despliegue | Production | A3/A4 bajo gate y rollback". A4 (§"A4 — Automatización supervisada en producción") prohíbe a la IA "aprobar sus propios releases", lo que impide la autoaprobación pero no impide que un agente apruebe el release de otro agente o de un humano.

**INFERENCIA.** La combinación de "A3/A4 bajo gate" con un gate cuyo aprobador no está nominado deja abierta la lectura de que un agente puede emitir el GO. Inferencia: no creo que sea la intención del documento —§7.5 y §44 apuntan claramente en sentido contrario— pero la lectura es defendible, y es exactamente el tipo de vacío que se resuelve mal bajo presión.

**RECOMENDACIÓN.** Añadir a §67.8 y a §133.6 una frase sin ambigüedad: "El GO/NO-GO de producción es siempre emitido por una persona identificada con autoridad de release. Ningún agente de IA puede emitirlo, en ningún nivel de autonomía, para ningún release, propio o ajeno." Registrar como DEC nueva.

**DECISIÓN REQUERIDA.** JC. Es una decisión de límite de autonomía y merece un DEC propio.

---

### H-A06 — El checkpoint de F2 no aparece en ninguna tabla de gates mínimos: el Definition of Ready no está gateado

**EVIDENCIA.** §62.7 define el "Checkpoint de Diseño y Preparación Funcional" y aclara que "no reemplaza G5". §68.1 lo justifica: "F2 utiliza un checkpoint Ready porque su objetivo es preparar unidades." §159 (matriz fases–artefactos–gates–roles) lo lista como "Checkpoint Ready". Pero: la tabla §41.2 "Gates mínimos por perfil" lista G0, G1, G2, G2-M, G3, G4, G5, G6, G7, G8, G9 — **no incluye el checkpoint de F2**. §35.5 (gates mínimos Ligero) tampoco. §36.5 (gates mínimos Estándar) lista "Definición, Arquitectura Modular, Funcional, Validación, Producción" — tampoco. §37.5 (gates mínimos Profundo) lista once gates — tampoco.

**INFERENCIA.** El Definition of Ready (§62.8, §71.1) es la única defensa estructural contra el antipatrón que §62.9 nombra explícitamente: "F3/F4 pueden comenzar sin inventar reglas durante implementación". Si no está en ninguna tabla de gates mínimos, no se verifica en ningún perfil, y su cumplimiento depende de disciplina individual. Inferencia: es el control con mejor relación costo/beneficio de todo el documento —cuesta minutos, evita retrabajo de días— y es el único que quedó fuera del sistema de verificación.

**RECOMENDACIÓN.** Incorporar el checkpoint Ready a §41.2 como fila propia: Ligero `I` (integrado en el brief), Estándar `O`, Profundo `O`. Añadirlo a §36.5 y §37.5. Mantenerlo como checkpoint y no como gate: no requiere Gate Record formal, sí requiere evidencia de que las unidades cumplen §62.8 antes de entrar a construcción.

**DECISIÓN REQUERIDA.** Mantenedor documental.

---

### H-A07 — Tres listas distintas de gates mínimos para el perfil Ligero

**EVIDENCIA.**
- §35.5: "Gates mínimos: Gate de encuadre. Gate funcional o de aceptación. Gate de publicación, solo si se despliega." (Tres.)
- §41.2 (tabla): Ligero → G0 `O/I`, G1 `O/I`, G2 `C`, G2-M `C`, G3 `C`, G4 `C`, G5 `O`, G6 `O/I`, G8 `C/O`, G9 `C`. (Cuatro obligatorios o integrados, seis condicionales.)
- §69.1: "Puede… cerrar G6 y G8 mediante una revisión breve." Implica que G6 y G8 aplican a Ligero, contradiciendo la lista de §35.5 que no menciona G6.
- §172.5 (ejemplo Ligero): "G1/G5 combinados. G6 breve. G8 breve." (Cuatro gates, en una combinación no prevista por ninguna de las anteriores.)

**INFERENCIA.** El perfil Ligero es el que más se va a usar y el que peor tolera ambigüedad, porque su valor entero está en ser rápido. Cuatro descripciones distintas garantizan que cada persona aplique la suya.

**RECOMENDACIÓN.** Declarar §41.2 como la fuente canónica única de gates por perfil, convertir §35.5, §36.5 y §37.5 en referencias a esa tabla en lugar de listas paralelas, y corregir §69.1 y §172.5 para que sean consistentes con ella. Es el mismo patrón de corrección que H-C03: una fuente, múltiples referencias, conforme a la regla §48.2 del propio documento.

**DECISIÓN REQUERIDA.** Mantenedor documental.

---

### H-A08 — Aproximadamente 80 etiquetas de estado en 10 taxonomías paralelas

**EVIDENCIA.** Estados del proyecto (§71): 15. Estado de fase (§57.1): 7. Estado de gate (§57.2): 11. Estados de decisión (§85.3): 8. Estados de elemento de backlog (§82.5): 11. Estados de deuda (§87.4): 8. Resultados de prueba (§114.2): 6. Resultado de release (#154, plantilla): 4. Go/no-go (§133.6): 5. Decisión de piloto (#155, plantilla): 6. Estados documentales (§86.1): 7. Resultados de gate especializado de compliance (§140.3): 6.

**INFERENCIA.** Varias se solapan semánticamente sin jerarquía declarada: `PAUSED` existe como estado de proyecto, de fase y de gate; `BLOCKED` como estado de proyecto y de elemento de backlog y de deuda; `REOPENED` como estado de fase, de gate y de decisión; `DEFERRED` en backlog y en go/no-go. Inferencia: nadie —ni humano ni agente— sostendrá noventa etiquetas de forma consistente sin herramienta que las valide, y §175.6 posterga explícitamente la automatización hasta después de la validación. El resultado previsible es uso parcial y arbitrario, que produce el efecto contrario al buscado: estados que dicen menos que una frase en prosa.

**RECOMENDACIÓN.**
1. Publicar un **anexo único de taxonomías de estado**, con las diez listas juntas, marcando explícitamente los solapamientos y qué taxonomía aplica en cada contexto.
2. Reducir donde el solapamiento es real. Propuesta concreta: fusionar estado de fase y estado de gate en una sola taxonomía de "estado de control", ya que §57 admite que "una fase puede estar ACTIVE mientras uno de sus gates parciales está aprobado y otro permanece condicionado" — es decir, la fase ya se deriva de sus gates.
3. Marcar como opcional en perfil Ligero toda taxonomía distinta de estado de proyecto y resultado de gate.

**DECISIÓN REQUERIDA.** Mantenedor documental propone; JC aprueba si se elimina alguna taxonomía completa.

---

### H-A09 — Seis artefactos de continuidad para el mismo problema

**EVIDENCIA.** La familia 8 (§156.8) define: `D8_LITE.md`, `CONTEXT_PACK.md` (18 secciones, §97.2), `HANDOFF_RECORD.md`, `SESSION_LOG.md`, `CURRENT_STATE.md`. A ellos se suma `PROJECT_INDEX.md` (8 bloques, §78.4), que la familia 1 define como "mapa durable de fuentes vigentes, estado y gobierno". MBPDS-OBS-033 declara la duplicidad Project Index / D8-lite "ACLARADA", y PA-007 la marca RESUELTA. Ninguno de los dos aborda `CURRENT_STATE.md`, descrito en §156.8 como "Vista actual cuando no existe Project Index" — es decir, un tercer artefacto para el mismo contenido bajo otra condición. `SESSION_LOG.md` figura como "Opcional" sin condición de uso.

**INFERENCIA.** El contenido de Context Pack §97.2 es, en más de la mitad de sus 18 secciones, exactamente lo que Project Index §78.4 ya declara (documentos vigentes, decisiones, arquitectura, alcance, estado por fase y gate, riesgos, deuda, bloqueantes, próxima acción). Inferencia: en la práctica el Context Pack se mantendrá desactualizado respecto del Index, y el receptor de un handoff leerá el que le pasen, no el vigente — que es el modo de fallo que §78.6 prohíbe ("no permitir que una IA escoja silenciosamente entre documentos incompatibles").

**RECOMENDACIÓN.** Reducir a dos artefactos canónicos más un procedimiento:
- `PROJECT_INDEX.md`: estado durable y jerarquía de fuentes. Único lugar donde vive el estado.
- `D8_LITE.md`: snapshot operativo de reanudación. Enlaza al Index, no lo duplica (§96.3 ya lo dice).
- **Context Pack como procedimiento de generación, no como artefacto**: "un Context Pack es Project Index + D8-lite vigentes + la lista de documentos que el receptor debe leer + las instrucciones de §97.3 y §98.3". Se genera en el momento del handoff y no se mantiene.
- Eliminar `SESSION_LOG.md` y `CURRENT_STATE.md` del catálogo. En perfil Ligero, `PROJECT.md` (§158.3) ya cumple la función de CURRENT_STATE.
- `HANDOFF_RECORD.md` se conserva: registra el evento, no el estado, y esa distinción sí justifica un artefacto propio.

Esto responde la pregunta 18 del brief: **se duplican**, no se complementan, en al menos tres de los seis.

**DECISIÓN REQUERIDA.** Mantenedor documental propone; JC aprueba la eliminación de artefactos del catálogo.

---

### H-A10 — Los planes de adaptación de Finance OS y PrimeOps contradicen la regla de no big bang

**EVIDENCIA.**
- §175.7: "No se deberá detener la operación para reorganizar toda la documentación histórica. La transición será incremental y guiada por riesgo."
- §176.3: "No será obligatorio recrear todos los documentos históricos."
- §178.2 (Finance OS): quince acciones, incluyendo crear Domain Model, Data Model y Dictionary, Access Control Matrix, Threat Model, Module Manifests, Contract Catalog, Quality Plan, Pilot Plan, RPO/RTO y Traceability Matrix.
- §177.2 (PrimeOps): doce acciones, incluyendo "11. Ejecutar revisión G9" sobre un sistema ya en producción.
- §176.2 define un conjunto mucho menor de "artefactos mínimos de adaptación": nueve elementos, ninguno de los cuales es Threat Model ni Traceability Matrix.

**INFERENCIA.** §176.2 y §178.2 describen dos umbrales de adaptación distintos para la misma situación, y §178.2 es en la práctica una reconstrucción retrospectiva casi completa. Inferencia: si Finance OS debe producir quince artefactos antes de operar bajo MB-PDS, la metodología se convierte en un bloqueante del proyecto que la valida, y §175.7 queda incumplida por su propio plan de adopción.

**RECOMENDACIÓN.**
1. Declarar §176.2 (nueve artefactos mínimos) como el **único umbral obligatorio** de adaptación para cualquier proyecto en curso.
2. Reclasificar las listas de §177.2 y §178.2 como **backlog priorizado de regularización**, no como precondición. Cada ítem entra por riesgo, no por completitud.
3. Definir el criterio de priorización explícito: primero lo que controla riesgo activo (Access Control Matrix y pruebas de tenancy para Finance OS), después lo que habilita continuidad (Project Index, D8-lite), y al final lo que documenta (Domain Model, Traceability Matrix).
4. Eliminar "Ejecutar revisión G9" retroactiva de PrimeOps y sustituirla por "Ejecutar la primera revisión operativa bajo formato G9 en la próxima ventana de revisión". No se puede aprobar retroactivamente un gate cuyo objeto es observar un período que ya pasó sin instrumentación.

**DECISIÓN REQUERIDA.** JC. Afecta a la planificación real de dos proyectos activos.

---

### H-A11 — El plan de validación no tiene criterios de aceptación: las hipótesis no pueden refutarse

**EVIDENCIA.** §181.2 enuncia H1–H5 en términos comparativos: "menos cambios materiales tardíos", "menos reconstrucción de contexto", "se detectarán antes de producción", "no aumentarán innecesariamente el tiempo total", "facilitará integración y evolución". §181.4 pide comparar con "proyectos previos o estimación documentada". §181.5 lista ~20 métricas sin definición de instrumento ni umbral. §181.7 exige clasificar cada hipótesis como "soportada, parcialmente soportada, no soportada, o evidencia insuficiente". §171 condiciona v0.2 a que "se prueben artefactos en al menos un proyecto" y §172 condiciona v1.0 a tres aplicaciones validadas.

**INFERENCIA.** Sin umbral ni línea base instrumentada, la clasificación de §181.7 será un juicio retrospectivo. Inferencia: dado que el autor de la metodología será también quien evalúe el piloto, el sesgo de confirmación no está controlado — que es exactamente el sesgo que §47.3 exige evitar en la revisión externa y que no se exige en la validación propia. Además, tres de las métricas son estructuralmente no medibles: "decisiones sin registrar" no puede contarse (si se registrara, estaría registrada), "tiempo perdido por contexto" no tiene instrumento, y "claridad del equipo" en un equipo de una persona no tiene varianza.

**RECOMENDACIÓN.**
1. Reducir a cinco métricas instrumentables, una por hipótesis, cada una con línea base declarada **antes** de empezar el piloto y con umbral de éxito numérico. Propuesta: H1 → número de cambios de alcance aprobados después de G1; H2 → tiempo hasta primera acción productiva tras un handoff, medido con reloj; H3 → número de hallazgos de seguridad o datos detectados antes de G6 frente a después; H4 → horas dedicadas a artefactos MB-PDS como fracción del total del proyecto; H5 → número de contratos rotos o accesos directos a datos ajenos detectados.
2. Sustituir "decisiones sin registrar" por su proxy medible: "decisiones detectadas en retrospectiva que no tenían DEC/ADR al momento de tomarse".
3. Declarar explícitamente que quien evalúa el piloto no debe ser únicamente quien redactó la metodología, o en su defecto registrar ese sesgo como riesgo aceptado con propietario. Es la aplicación de §44.4 (conflictos de interés) a MB-PDS mismo.

**DECISIÓN REQUERIDA.** JC para el punto 3; mantenedor para 1 y 2.

---

### H-A12 — La frontera F3/F4 no tiene criterio operativo, y el antipatrón que la protege es cualitativo

**EVIDENCIA.** §63.3 (componentes posibles de F3) incluye "app shell, navegación, design system, contratos iniciales, y datos semilla", junto a "primera vertical slice técnica" (§63.4). §64.3 define la vertical slice de F4 como "interfaz + aplicación + dominio + datos + permisos + pruebas + observabilidad + documentación". §63.11 nombra los antipatrones correctos ("crear design system completo antes del producto", "implementar todas las integraciones futuras") pero no da umbral. PA-002 ya identificó y corrigió una ambigüedad adyacente ("Foundation y Núcleo" → "Foundation y Capacidades Transversales"), lo que confirma que la frontera es históricamente resbaladiza en este documento.

**INFERENCIA.** "Primera vertical slice técnica" (F3) y "vertical slice" (F4) comparten la misma anatomía. Sin criterio, F3 tiende a crecer: es la fase donde todo se siente prerrequisito. Inferencia: el riesgo no es teórico —§63.11 lo nombra porque ya ocurrió— y responde directamente a la pregunta 2 del brief: **F3 y F4 no están suficientemente diferenciadas en su criterio de salida, aunque sí en su propósito declarado**.

**RECOMENDACIÓN.** Definir F3 por un criterio de reutilización verificable: *una capacidad pertenece a F3 si y solo si será consumida por dos o más vertical slices funcionales previstas en el DELIVERY_PLAN, o si es exigida por un control de G3/G4.* Y añadir una prohibición explícita: **F3 no implementa reglas de dominio**. La "primera vertical slice técnica" de §63.4 debe redefinirse como *walking skeleton*: atraviesa todas las capas con la mínima lógica posible y sin regla de negocio real. Añadir al checklist G4 (#135) el ítem correspondiente: "[ ] Ninguna regla de dominio implementada en foundation."

**DECISIÓN REQUERIDA.** Mantenedor documental.

---

### H-A13 — Un documento de este tamaño no es operable por los agentes de IA que deben ejecutarlo

**EVIDENCIA.** El PreAudit Log declara "Secciones numéricas originales analizadas: 192". El cuerpo normativo abarca desde `# 0. Propósito` hasta `# 176`, más cuatro apéndices. MB-PDS declara depender de agentes: §42.14 (agente de IA como rol), A0–A4 completo, §45.1, §98 (handoff entre agentes de IA), §175.6 (automatización futura), §181.5 ("facilidad de revisión por IA" como métrica de experiencia). PA-010 queda ABIERTO: "Densidad documental elevada. El documento sigue siendo extenso para uso cotidiano. Mantener abierto para revisión de Claude: núcleo normativo versus anexos." La pregunta 20 del brief plantea exactamente esta división.

**INFERENCIA.** Un agente que trabaja en F4 de Finance OS necesita simultáneamente: el contexto del proyecto, el código, las decisiones vigentes y la metodología. MB-PDS completo compite por ese espacio con el trabajo real. Inferencia: en la práctica cada agente recibirá un extracto, distinto en cada sesión, y aplicará MB-PDS parcialmente sin que nadie pueda detectar qué parte omitió. Este es un modo de fallo silencioso, y es el más grave de los que produce el volumen, por encima de la fricción humana.

**RECOMENDACIÓN.** Dividir en tres capas, con jerarquía normativa explícita:

1. **`MB-PDS_CORE.md`** — normativo, objetivo ≤ 25 páginas. Contenido: principios (#7), jerarquía documental (#3), perfiles y reglas de selección (#28–#34), ciclo F0–F7 con criterios de entrada/salida, catálogo de gates y tabla de gates por perfil, autonomía A0–A4, segregación, matriz de artefactos, reglas de evidencia. Es lo que un agente debe tener siempre cargado.
2. **`MB-PDS_ANNEXES/`** — normativo por referencia. Arquitectura modular detallada, contratos, datos, seguridad, calidad, operación, adopción. Se carga bajo demanda según la fase.
3. **`MB-PDS_TEMPLATES/`** — plantillas y checklists, un archivo por artefacto. Se cargan solo cuando se produce ese artefacto.

Añadir además un **`MB-PDS_AGENT_BRIEF.md` de una página**: qué debe verificar un agente antes de proponer una acción, qué no puede hacer nunca, y dónde buscar el resto. Es el equivalente para agentes de lo que la Guía Simple es para humanos.

**DECISIÓN REQUERIDA.** JC. Es un cambio estructural del entregable y responde la pregunta 20 del brief. Ver Q-06.

---

## 5. Hallazgos medios

---

**H-M01 — Numeración de títulos y subsecciones desalineada en todo el documento.**
EVIDENCIA: `# 10. Taxonomía oficial de componentes` contiene `## 12.1`–`12.2`; `# 11` contiene `13.1`–`13.5`; `# 12` contiene `14.1`–`14.6`; `# 25. Gate de Arquitectura Modular` contiene `27.1`–`27.6`; `# 54. F0 — DEFINICIÓN` contiene `60.1`–`60.11`; `# 145. Artefactos mínimos por fase` contiene `157.1`–`157.9`, mientras `# 157` es la plantilla TRACEABILITY_MATRIX y contiene `169.1`. PA-006 declara: "Secciones renumeradas automáticamente y validadas | RESUELTO". INFERENCIA: la renumeración se aplicó a los encabezados de primer nivel y no a los de segundo; PA-006 está marcado RESUELTO incorrectamente. La consecuencia es que "§157" designa dos objetos distintos y ninguna referencia cruzada numérica es fiable. RECOMENDACIÓN: renumerar subsecciones para que hereden del título contenedor, reabrir PA-006, y añadir a la preauditoría una validación automática de coherencia `H1.n → H2.n.m`. DECISIÓN: mantenedor documental.

**H-M02 — Cuatro secciones tituladas "Propósito del bloque".**
EVIDENCIA: `# 27`, `# 69`, `# 97` y `# 142` comparten título. PA-005 declara "Etiquetas de construcción | Eliminadas de REVIEW_CANDIDATE | RESUELTO". INFERENCIA: se eliminaron los encabezados "BLOQUE X" pero no las secciones cuyo título solo tiene sentido dentro de esa estructura; PA-005 está parcialmente incumplido. RECOMENDACIÓN: retitular cada una según su contenido real ("Propósito de la proporcionalidad y el gobierno", "Propósito del control continuo del proyecto", "Propósito de los controles de calidad y producción", "Propósito de los artefactos y la adopción") o fusionar su contenido con la sección siguiente. DECISIÓN: mantenedor documental.

**H-M03 — LIP-001 se describe tres veces con distinto detalle.**
EVIDENCIA: `#6 Relación con LIP-001`, `#26 Pre-etapa — LIP-001` y `#53 PRE-ETAPA — LIP-001 Y PROJECT_SEED`. Las tres enumeran responsabilidades de LIP-001 con listas parcialmente distintas. INFERENCIA: no hay contradicción sustantiva —verifiqué las tres listas y son compatibles— pero sí duplicación que viola §48.2 y que divergirá en el primer cambio de LIP-001. Es además el riesgo específico que el brief pide vigilar en §2. RECOMENDACIÓN: dejar #6 como única descripción de la frontera, #53 como descripción operativa de la pre-etapa dentro del flujo, y eliminar la subsección "Pre-etapa — LIP-001" de #26 sustituyéndola por una referencia. DECISIÓN: mantenedor documental.

**H-M04 — Los Apéndices A y C duplican documentos separados del paquete, y el C es una copia parcial divergente.**
EVIDENCIA: el Apéndice A del documento principal reproduce íntegramente `MB-PDS_Source_Traceability_v0.1.md`, incluida su "Regla de interpretación". El Apéndice C reproduce el Open Issues Register pero **omite MBPDS-OBS-001 a 009, 025, 033, 042 y 046 a 049** — diecisiete de las cuarenta y nueve. Notablemente, omite OBS-033 ("Evaluar duplicidad Project Index/D8-lite | ACLARADA"), que es relevante para H-A09. §155.5 prohíbe artefactos canónicos duplicados sin jerarquía. INFERENCIA: quien lea solo el documento principal creerá que hay 33 observaciones abiertas y no verá las resueltas ni las aclaradas; quien lea solo el registro verá 49. RECOMENDACIÓN: eliminar los Apéndices A y C del documento principal y sustituirlos por referencias a los archivos, declarados como fuente canónica. Alternativamente, si se quieren conservar como anexo impreso, marcarlos explícitamente como "copia no canónica generada el AAAA-MM-DD". DECISIÓN: mantenedor documental.

**H-M05 — RPO y RTO se exigen por perfil, pero el documento también los exige por criticidad, y ambos criterios no coinciden.**
EVIDENCIA: §22.6 "Los componentes **críticos** deberán definir: RPO, RTO, respaldo, restauración, responsable, y prueba periódica." §127.5 "Los proyectos **Profundos** deberán definir RPO y RTO explícitos." §35 (matriz): RPO/RTO → Ligero `N`, Estándar `C`, Profundo `O`. INFERENCIA: un módulo Estándar que es crítico para la operación —caso perfectamente posible según §33.7, que define "criticidad operacional" como dimensión independiente del perfil— cae en `C` por la matriz y en obligatorio por §22.6. RECOMENDACIÓN: unificar el disparador en la criticidad operacional, no en el perfil: RPO/RTO obligatorios cuando la criticidad sea "Crítica" o "Esencial" (§33.7), en cualquier perfil. Es otro elevador automático de los que pide la pregunta 7 del brief. DECISIÓN: mantenedor documental.

**H-M06 — La prueba de rollback solo es obligatoria en perfil Profundo, pero el rollback es obligatorio en Estándar.**
EVIDENCIA: §35 (matriz): Rollback → Estándar `O`. §134.6: "Los proyectos **Profundos** deberán ensayar rollback o su estrategia equivalente." §65.7 (criterios G6) exige "rollback probado proporcionalmente" sin definir qué significa proporcional en Estándar. §134.5: "No se deberá declarar rollback posible si la migración no puede revertirse." INFERENCIA: un proyecto Estándar puede llegar a G8 con un plan de rollback documentado y nunca ejecutado. §126.1 establece el principio equivalente para backups ("un backup solo existe operacionalmente si… puede restaurarse"); el mismo razonamiento no se aplicó al rollback. RECOMENDACIÓN: exigir en Estándar al menos un ensayo de rollback en staging antes del primer G8 del proyecto, y repetirlo cuando cambie el procedimiento de despliegue o el esquema de datos. DECISIÓN: mantenedor documental.

**H-M07 — Doce criterios para separar físicamente un módulo, sin umbral.**
EVIDENCIA: §13.3 lista doce razones y dice "La extracción deberá evaluarse cuando exista **una o más** de estas razones". Varias son fácilmente afirmables sin evidencia: "escalabilidad significativamente distinta", "frecuencia de cambios que genere fricción", "equipo propietario independiente". INFERENCIA: con umbral de uno y sin exigencia de evidencia, la lista puede justificar casi cualquier extracción, lo que erosiona §13.4 y el objetivo 11 de §9 ("evitar microservicios prematuros"). Responde con matiz la pregunta 11 del brief: la metodología **desincentiva** microservicios prematuros en su redacción, pero no los **impide** en su procedimiento. RECOMENDACIÓN: exigir para la extracción (a) al menos dos criterios de §13.3, (b) evidencia observada y no proyectada para al menos uno de ellos, y (c) un ADR con la alternativa "mantener integrado" evaluada explícitamente. Añadir el ítem correspondiente a los bloqueantes automáticos de §27.4. DECISIÓN: mantenedor documental.

**H-M08 — El nivel H3 de dependencia del hub se declara "excepcional" sin aprobador ni gate.**
EVIDENCIA: §14.5 define H3 como "El módulo no puede operar sin el hub; requiere justificación y controles de continuidad" y añade "La dependencia H3 será excepcional." §27.4 (bloqueantes de G2-M) no incluye H3 sin aprobación. §46 (excepciones metodológicas) no lo nombra. INFERENCIA: "excepcional" sin procedimiento equivale a "desaconsejado". RECOMENDACIÓN: exigir que H3 requiera aprobación nominal del Decision Owner, registro como riesgo con propietario, y controles de continuidad verificados en G6. DECISIÓN: mantenedor documental.

**H-M09 — La regeneración de artefactos por IA no exige aprobación humana aunque el artefacto esté APPROVED.**
EVIDENCIA: §86.6: "Un artefacto generado por IA o herramienta podrá regenerarse solo si: la fuente está identificada, se conserva diff, no elimina decisiones, y existe revisión cuando el cambio sea material." §86.5 prohíbe sobrescribir silenciosamente decisiones, arquitectura, contratos, planes o evidencia. §7.5: la IA no puede "modificar silenciosamente decisiones vigentes". INFERENCIA: "revisión cuando el cambio sea material" reintroduce el problema de H-A01: el propio agente califica la materialidad de su propio cambio, que es la autoevaluación que §44.1 prohíbe. RECOMENDACIÓN: prohibir la regeneración automática de artefactos en estado `APPROVED` o `ACTIVE`; permitirla solo generando una nueva versión en estado `DRAFT` que requiere aprobación explícita para reemplazar a la vigente. DECISIÓN: mantenedor documental.

**H-M10 — G2 y G2-M se solapan: G2 es prácticamente un subconjunto de G2-M.**
EVIDENCIA: G2 (§"G2 — Arquitectura") verifica "estructura, dominios, stack, integraciones, decisiones, evolución, y riesgos técnicos" — siete elementos. G2-M (§27.3) tiene quince criterios obligatorios y diez bloqueantes automáticos, que incluyen dominio, responsabilidad, duplicación, propietario de datos, fuente de verdad, dependencias, ciclos, contratos, hub, separación física, seguridad y tenancy, fallos, responsables, evolución sin sobreconstrucción, decisiones y riesgos. §41.2 los lista como gates separados con obligatoriedad distinta (G2 `O` en Estándar, G2-M `C/O` en Estándar). INFERENCIA: en un proyecto con módulos, aprobar G2 y luego G2-M es revisar dos veces lo mismo con distinto nivel de detalle; en un proyecto sin módulos, G2-M no aplica y G2 queda con siete criterios sin checklist. Responde la pregunta 3 del brief: G0–G9 son comprensibles, pero **G2 y G2-M sí son parcialmente redundantes**. RECOMENDACIÓN: fusionar en un único G2 con dos bloques —arquitectura general y arquitectura modular—, donde el segundo bloque se marca `NOT_APPLICABLE` con motivo cuando no haya módulos ni integraciones. Conservar los bloqueantes automáticos de §27.4 como parte del G2 unificado. DECISIÓN: JC, porque cambia el catálogo de gates y afecta a MBPDS-DEC-020 y DEC-031.

**H-M11 — "Módulo interno relevante" determina la obligatoriedad del manifest y no está definido.**
EVIDENCIA: §26.1: "Todo componente clasificado como: aplicación independiente, **módulo interno relevante**, módulo interoperable, servicio compartido, adaptador, o integración crítica, deberá poseer un MODULE_MANIFEST.md." "Relevante" y "crítica" no tienen criterio. INFERENCIA: el disparador de un artefacto de 25 secciones queda a juicio. RECOMENDACIÓN: definir "relevante" con un test verificable: el módulo posee datos propios, expone una interfaz consumida por otro módulo, o tiene responsable operativo distinto. Si no cumple ninguna, no requiere manifest. DECISIÓN: mantenedor documental.

**H-M12 — Los datos productivos leídos por agentes de IA no tienen control de minimización.**
EVIDENCIA: §45.1 (tabla de autonomía): "Leer y analizar | Production | A0–A4 **con control de datos**", sin definir ese control. §119.5: "Los agentes no deberán recibir secretos que no necesiten." §139.8 exige definir "datos enviados, proveedor, retención, entrenamiento, prompts, logs, y controles" cuando un producto usa IA — pero está redactado para el producto, no para el uso de IA en el desarrollo del producto. §112.4 exige aprobación, minimización, protección, propósito, retención y eliminación para copiar datos productivos a ambientes inferiores; no cubre "enviarlos a un modelo". INFERENCIA: hay una asimetría: copiar datos productivos a staging está controlado, enviarlos a un proveedor de IA externo no. Para Finance OS (datos financieros y personales) es una brecha de privacidad real. RECOMENDACIÓN: extender §112.4 explícitamente al envío de datos productivos a proveedores de IA, con los mismos seis controles, y añadir el ítem correspondiente al checklist G3 (§144.3). Conectar con MBPDS-OBS-041 ("Privacidad para agentes de IA | Especialización"), que hoy está diferida a especialización y debería ser transversal. DECISIÓN: JC, porque implica una política de uso de datos.

**H-M13 — Los modelos de IA y sus prompts no forman parte del inventario de supply chain.**
EVIDENCIA: §137.1: "El proyecto deberá conocer: librerías, servicios, imágenes, acciones, proveedores, y herramientas críticas." §137.7 evalúa proveedores SaaS por disponibilidad, exportación, seguridad, privacidad, costos, límites, cambios de precio y salida. Ningún punto de #127 o #128 menciona modelos, versiones de modelo, o system prompts. INFERENCIA: si el comportamiento del agente cambia porque el proveedor actualizó el modelo, el proyecto no tiene forma de detectarlo ni de correlacionarlo con un cambio en la calidad de los entregables. Para una metodología cuyo supuesto central es "IA como implementador supervisado", esto es una dependencia crítica no inventariada. RECOMENDACIÓN: incluir en §137.1 "modelos de IA, sus versiones o identificadores, y los prompts de sistema o skills asociados", y tratarlos como dependencia versionada según §137.2. Registrar los cambios de modelo como evento relevante en el proyecto. DECISIÓN: mantenedor documental.

**H-M14 — Solapamiento semántico entre "Transversal" (impacto) y "Ecosistema" (alcance organizacional).**
EVIDENCIA: §33.4 impacto: Bajo / Medio / Alto / **Transversal** ("Modifica reglas, servicios o componentes utilizados por múltiples proyectos"). §33.9 alcance organizacional: Local / Proyecto / Multiárea / **Ecosistema** ("Afecta componentes y reglas transversales de Main Brain"). INFERENCIA: las definiciones son casi idénticas; dos dimensiones que se mueven juntas no aportan información independiente y doblan el peso de ese factor en la clasificación de perfil. RECOMENDACIÓN: fusionar. Dejar "impacto" en Bajo/Medio/Alto y mantener el alcance organizacional como la dimensión que captura la transversalidad. DECISIÓN: mantenedor documental.

**H-M15 — El nivel de autonomía de IA no es una dimensión de clasificación de profundidad.**
EVIDENCIA: §29 define once dimensiones (claridad, contexto, complejidad, impacto, reversibilidad, riesgo, criticidad operacional, sensibilidad de datos, alcance organizacional, dependencias externas, inversión). Ninguna es el grado de autonomía concedido a agentes. §34.4 (elevación automática) lista nueve condiciones; ninguna menciona autonomía de IA. INFERENCIA: un proyecto Ligero donde un agente opera con A3 en staging tiene un perfil de riesgo distinto al de un proyecto Ligero íntegramente manual, y MB-PDS no lo distingue. Responde la pregunta 7 del brief: sí, **falta un elevador automático**, y este es el más específico del contexto Main Brain. RECOMENDACIÓN: añadir "Autonomía de agentes concedida" como duodécima dimensión, y añadir a §34.4 la condición: "una iniciativa no podrá mantenerse en Ligero cuando se conceda autonomía A3 o superior en cualquier ambiente". DECISIÓN: JC, por ser un cambio en las reglas de perfil.

**H-M16 — No hay estado de proyecto para "experimento".**
EVIDENCIA: #71 lista quince estados; ninguno es EXPERIMENT. Sin embargo §59.8 admite que una iniciativa termine como experimento, §48.6 lo recomienda ante incertidumbre material, y `EXPERIMENT_REQUIRED` es un resultado posible en §27.5 y §40.4. INFERENCIA: un experimento aprobado queda registrado como ACTIVE, indistinguible de un proyecto comprometido, lo que distorsiona cualquier métrica de gobierno (#96) y el control de alcance. RECOMENDACIÓN: añadir `EXPERIMENT` a §71 con la semántica: aprobado, acotado, reversible, con criterio de término y sin compromiso de continuidad. DECISIÓN: mantenedor documental.

**H-M17 — Riesgos y deuda no tienen cadencia mínima de revisión obligatoria.**
EVIDENCIA: §87.7 (deuda) fija revisión "antes de cada release relevante, después de incidentes, en G9, y en revisiones operativas". #88 (riesgos) no fija ninguna cadencia. §101.2: "La revisión no tendrá una frecuencia universal. Se activará según gate, release, riesgo, incidente, cambio material, o período operacional." MBPDS-OBS-029 "Cadencia de deuda y riesgos | Por perfil/proyecto" queda abierta. INFERENCIA: en un proyecto que pasa meses sin release —caso frecuente en fase de construcción larga— no se dispara ninguna revisión, y los riesgos con trigger no vigilado no se detectan. RECOMENDACIÓN: fijar un mínimo absoluto por perfil (por ejemplo mensual en Profundo, trimestral en Estándar) además de los disparadores por evento, y hacer que la revisión sea parte del cierre de fase §95, que ya exige actualizar riesgos y deuda. DECISIÓN: JC define la cadencia; mantenedor la redacta.

**H-M18 — Las plantillas duplicadas de Change Request y las de registro no están en el catálogo maestro.**
EVIDENCIA: §83.3 define la plantilla `Change Request`; §156.7 lista `CHANGE_REGISTER.md` pero no el artefacto Change Request individual. Lo mismo ocurre con: `Gate Record` (existe `GATE_REGISTER.md`), `Decision Record` / `ADR` individuales (§85.5, §85.6) frente a `DECISION_REGISTER.md` y `ADR_REGISTER.md`, `Debt Item` (§87.3) frente a `DEBT_REGISTER.md`, `Risk Item` (§88.5) frente a `RISK_REGISTER.md`, `Incident Postmortem` (§89.8) frente a `INCIDENT_REGISTER.md`. Además `TEMPLATE_REGISTRY.md`, declarado obligatorio en §149, no aparece ni en §144 ni en §158.2. INFERENCIA: el catálogo describe los registros agregados pero no los ítems individuales, aunque las plantillas de ítem son las que se usan a diario. Y el registro de plantillas, que es el índice de todo lo anterior, no está catalogado ni ubicado. RECOMENDACIÓN: añadir al catálogo la distinción registro/ítem para las seis familias afectadas, e incorporar `TEMPLATE_REGISTRY.md` a §144.1 y a `00_GOVERNANCE/` en §158.2. DECISIÓN: mantenedor documental.

**H-M19 — La estructura de carpetas no soporta múltiples módulos ni coincide con la ubicación de contratos.**
EVIDENCIA: §158.2 ubica un único `MODULE_MANIFEST.md` en `02_ARCHITECTURE/`. §17.5 propone `/contracts/apis/`, `/contracts/events/`, `/contracts/webhooks/`, `/contracts/schemas/` en la raíz; §158.2 ubica `CONTRACTS/` dentro de `02_ARCHITECTURE/`. §156.2 lista `STAKEHOLDER_MAP.md` y §156.1 lista `PROJECT_CHARTER.md` y `MBPDS_CLASSIFICATION.md`, ninguno de los cuales aparece en la estructura de carpetas. INFERENCIA: un proyecto con cinco módulos no tiene dónde poner cinco manifests, y hay dos ubicaciones canónicas para contratos. RECOMENDACIÓN: `02_ARCHITECTURE/MODULES/<module_id>/MODULE_MANIFEST.md`; declarar `02_ARCHITECTURE/CONTRACTS/` como única ubicación y corregir §17.5 para que sea consistente; añadir los tres artefactos faltantes a la estructura. DECISIÓN: mantenedor documental.

**H-M20 — Severidades SEV-1 a SEV-4 sin tiempos de respuesta ni conexión con el escalamiento de alertas.**
EVIDENCIA: §89.5 define las cuatro severidades cualitativamente. §130.5: "Las alertas críticas deberán tener: responsable primario, respaldo, y tiempo esperado de respuesta." No hay tabla que conecte SEV-n con tiempo esperado, canal, ni nivel de escalamiento. §141.3 remite los horarios a "criticidad, usuarios, SLA, y capacidad real". INFERENCIA: durante un incidente, la severidad no determina nada operativo; es una etiqueta descriptiva. RECOMENDACIÓN: añadir una tabla mínima SEV-n → tiempo objetivo de primera respuesta, responsable, canal, y obligación de postmortem, con valores por defecto ajustables por proyecto. DECISIÓN: JC define los valores por defecto; mantenedor la tabla.

**H-M21 — No hay control de costo operativo en ningún gate previo a producción.**
EVIDENCIA: "costos" aparece en §67.9 (criterios G9: "costos revisados"), §137.7 (evaluación de proveedores SaaS) y §101.3 (contenido de revisión periódica). No aparece en G2, G3, G4, G6 ni G8. §9 objetivo 14 contempla evolución "hacia producto multiempresa o SaaS". INFERENCIA: el costo unitario por tenant o por transacción se descubre en G9, es decir, después de estar en producción. Para un producto multiempresa esa es la variable que decide la viabilidad comercial y la más cara de corregir tarde, porque suele estar determinada por decisiones de arquitectura tomadas en F1. RECOMENDACIÓN: añadir a G2 un criterio de "modelo de costo operativo estimado y su sensibilidad al crecimiento", y a G8 un ítem de "costo esperado en producción y umbral de alerta". Obligatorio en Profundo y en cualquier módulo destinado a múltiples clientes. DECISIÓN: JC.

**H-M22 — Falta criterio de pausa o cancelación en perfil Estándar.**
EVIDENCIA: §60.5 lo exige solo en Profundo ("criterios de pausa o cancelación"). §92 (cancelación y rechazo) y #83 (pausa) describen el procedimiento pero no exigen que los criterios se definan de antemano en Estándar. INFERENCIA: sin criterio de abandono definido en G1, la decisión de cancelar se toma siempre tarde y contra la inversión ya realizada. RECOMENDACIÓN: exigir en G1, para Estándar y Profundo, al menos un criterio explícito de detención: la condición bajo la cual el proyecto no continúa. Puede ser una línea. DECISIÓN: mantenedor documental.

**H-M23 — La aprobación de excepciones metodológicas no tiene matriz de autoridad.**
EVIDENCIA: §50.2 exige que la excepción indique "regla afectada, motivo, alcance, duración, riesgo, compensación, responsable, aprobación, y condición de cierre". No dice quién puede aprobar según la regla afectada. §46 no lo define. §42 (matriz de acciones) no incluye "excepción metodológica" como acción. INFERENCIA: la persona que necesita la excepción es normalmente quien la aprueba, que es el conflicto que §44.4 identifica. RECOMENDACIÓN: añadir a §50 una regla de autoridad por severidad: excepciones sobre controles de seguridad, datos, tenancy o producción requieren aprobación del Decision Owner; el resto puede aprobarlas el responsable técnico con registro. Añadir la fila correspondiente a §42. DECISIÓN: JC.

**H-M24 — El límite de arrastre de "dos gates" es incontable en un sistema de gates por alcance.**
EVIDENCIA: §72.4 fija el límite en dos gates. §68.3 y MBPDS-DEC-055 establecen que un gate puede aprobar "una vertical slice, un módulo, una integración, un release, o el producto completo". §41.1 añade diez gates especializados condicionales. INFERENCIA: si G5 se aplica por slice, un proyecto puede acumular veinte instancias de G5; "dos gates" no identifica cuáles. La regla es inaplicable tal como está redactada. RECOMENDACIÓN: sustituir el conteo de gates por un límite compuesto: una condición no puede permanecer abierta más allá del cierre de la fase siguiente **o** de una fecha explícita, lo que ocurra primero, sin reaprobación nominal. Es contable y coincide con lo que §72.3 ya registra ("Fecha/evento de cierre"). DECISIÓN: mantenedor documental.

**H-M25 — G4 y G5 pueden aprobarse en orden inverso sin que ninguna regla lo impida.**
EVIDENCIA: §56.2 permite solapamiento controlado; el ejemplo dado es "F4 puede construir una vertical slice aprobada mientras otras historias continúan en F2". §56.3 prohíbe usar el solapamiento para "construir sobre arquitectura no resuelta" y "eludir un gate", pero no prohíbe aprobar G5 con G4 abierto. §63.9 (criterios de salida de F3) exige que "F4 puede escalar construcción incremental", sin exigir G4 aprobado como precondición de G5. INFERENCIA: es posible aprobar funcionalidad construida sobre una foundation que no ha pasado su propio control, lo que hace que G4 pierda función. RECOMENDACIÓN: añadir a §64.9 (criterios de aprobación de G5) la precondición explícita: "G4 aprobado, o aprobado con condiciones no bloqueantes, para el alcance sobre el que se construye la unidad evaluada". DECISIÓN: mantenedor documental.

**H-M26 — Las causas de retorno están duplicadas por fase y en la matriz global.**
EVIDENCIA: §60.10, §61.10, §62.10, §63.10, §64.11, §65.10 y §66.12 listan causas de retorno por fase; #76 define la matriz global de fase de retorno por tipo de cambio. Verifiqué la consistencia entre ambas y **no encontré contradicción sustantiva**, lo que es notable. INFERENCIA: la duplicación no daña hoy, pero cualquier cambio futuro en la matriz global no se propagará a las siete listas por fase. RECOMENDACIÓN: conservar las listas por fase como orientación pedagógica marcándolas explícitamente como no normativas, y declarar #76 más §84.1 (regla de causa raíz) como la fuente normativa única. DECISIÓN: mantenedor documental.

**H-M27 — El threat model se exige sin metodología ni criterio de suficiencia.**
EVIDENCIA: §120.1 lo hace obligatorio en Profundo y condicional en Estándar. §120.2 define contenido (activos, actores, fronteras, entradas, amenazas, abusos, controles, riesgo residual, propietario) y §120.3 lista nueve escenarios a considerar. No hay referencia a método (STRIDE, LINDDUN, árboles de ataque) ni criterio para saber cuándo está completo. INFERENCIA: sin criterio de suficiencia, el threat model de un equipo pequeño tenderá a ser una lista de las amenazas ya conocidas, que es la que menos valor aporta. RECOMENDACIÓN: adoptar un método nominal por defecto —STRIDE por frontera de confianza es el de menor costo de entrada— y definir suficiencia como cobertura: cada frontera de confianza identificada en la arquitectura tiene al menos una amenaza evaluada por categoría. No es exhaustivo, pero es verificable. DECISIÓN: mantenedor documental.

**H-M28 — La accesibilidad es obligatoria en Estándar sin estándar de referencia.**
EVIDENCIA: §100 (matriz de pruebas): Accesibilidad → Estándar "O básica", Profundo "O según producto". §62.4 la menciona entre las actividades de experiencia. §109.2 define qué verifica (teclado, lectores, contraste, foco, etiquetas, dispositivos). No hay referencia a WCAG ni nivel. INFERENCIA: "O básica" sin referencia no es auditable y no protege frente a una obligación legal si llegara a aplicar. RECOMENDACIÓN: fijar WCAG 2.2 nivel AA como referencia por defecto para producto de cara a usuarios externos y nivel A para herramientas internas, con posibilidad de excepción registrada. DECISIÓN: JC, porque puede tener implicancias contractuales.

**H-M29 — No existe estimación de esfuerzo por perfil: la proporcionalidad no es verificable ex ante.**
EVIDENCIA: los perfiles se definen por artefactos, gates y roles (§31–§33), no por costo. §181.5 propone medir "tiempo invertido en documentos" **después** del piloto. §34.5 exige elegir "el perfil menor capaz de controlar adecuadamente los riesgos reales" sin información de costo. INFERENCIA: la decisión de perfil se toma sin saber qué cuesta cada opción, lo que hace que "menor carga suficiente" sea inaplicable como criterio comparativo. RECOMENDACIÓN: publicar en v0.2 una estimación indicativa de overhead por perfil (rango de horas de trabajo metodológico, no de proyecto), aunque sea gruesa, y corregirla con los datos del piloto. Sin ese número, ni H4 del plan de validación ni §34.5 son evaluables. DECISIÓN: mantenedor documental, con revisión de JC.

**H-M30 — "Excepción de piloto" se admite en F7 sin tipificar, incluso para perfil Profundo.**
EVIDENCIA: §67.2 (entradas de F7): "G7 aprobado **o excepción de piloto**". §65.9 tipifica la producción directa sin piloto solo para "cambio Ligero o Estándar de riesgo controlado", altamente reversible, con rollback y autorización de G8. MBPDS-DEC-052 hace F6 obligatoria en Profundo. INFERENCIA: §67.2 abre una vía que §65.9 cierra, sin declarar cuál prevalece. Un lector de F7 puede concluir que la excepción de piloto está disponible en Profundo. RECOMENDACIÓN: reescribir §67.2 como "G7 aprobado, o excepción de piloto conforme a §65.9, que no está disponible para perfil Profundo". DECISIÓN: mantenedor documental.

---

## 6. Hallazgos bajos

**H-B01 — Métrica lógicamente no medible.** §96 propone medir "decisiones sin registrar". Por construcción, una decisión no registrada no es contable. Sustituir por "decisiones identificadas en retrospectiva sin DEC/ADR previo".

**H-B02 — `PROJECT_CHARTER.md`, `SESSION_LOG.md` y `CURRENT_STATE.md` son artefactos huérfanos.** Aparecen solo en el catálogo (§156.1, §156.8) y en ninguna otra parte del documento: no tienen plantilla, ni fase que los produzca, ni gate que los verifique. Eliminarlos o describirlos.

**H-B03 — `FOUNDATION_RECORD.md` figura en catálogo y carpetas pero no se describe en F3.** #57 (F3) no lo menciona entre sus artefactos, aunque §156.5 lo define como "Evidencia de base técnica y operativa". Añadirlo a §63.5 o eliminarlo.

**H-B04 — `MBPDS_CLASSIFICATION.md` no aparece en la estructura de carpetas** aunque §156.1 lo cataloga y §34.6 define su contenido. Ubicarlo en `00_GOVERNANCE/` o `01_DEFINITION/`.

**H-B05 — Tres representaciones del ciclo F0–F7 en el mismo documento.** Resumen ejecutivo, §8 (flujo macro) y #49. Son consistentes entre sí. Conservar una y referenciarla.

**H-B06 — §26 duplica la descripción de fases de #53–#61 con menor detalle.** "Aplicación de la arquitectura modular dentro de MB-PDS" recorre F0–F7 en paralelo al bloque de fases. Convertir en tabla de una fila por fase con la pregunta modular específica, en lugar de una segunda narración de las fases.

**H-B07 — Estilo de subsección inconsistente.** #26 usa títulos sin numerar (`## F0 — Definición`) mientras el resto del documento numera. Unificar.

**H-B08 — §159 identifica "responsable dominante" por fase, pero la nota §171.1 aclara que no es autoridad exclusiva.** La aclaración es correcta; el nombre de la columna induce a error. Renombrar a "liderazgo de fase".

**H-B09 — Semantic Versioning se recomienda para documentos con una advertencia que lo desaconseja.** §159.7: "No se deberá forzar semver sobre documentos cuyo cambio no tenga significado compatible/incompatible". Coexiste con §86.2, que define un esquema distinto (v0.x / v1.0 / menor / mayor). Unificar: semver para contratos y código, el esquema de §86.2 para documentos.

**H-B10 — El Apéndice B declara "las 120 decisiones" y "seis tablas acumulativas" sin que esas cifras sean verificables desde el documento candidato**, ya que el material eliminado no está presente. Es correcto como registro histórico; conviene marcarlo explícitamente como no verificable desde este documento.

**H-B11 — No hay glosario de siglas.** RLS, SBOM, RPO, RTO, SLI, SLO, SLA, ADR, DEC, MFA, SSO, ERD, SII aparecen sin expansión en primera mención. Añadir a Convenciones terminológicas.

**H-B12 — §161.2 introduce el valor `NOT_APPLICABLE — motivo`** como mecanismo general, pero no aparece en ninguna plantilla ni checklist. Incorporarlo explícitamente en los checklists de gate para que la no aplicabilidad quede registrada y no como casilla vacía.

---

## 7. Dictamen

### `APPROVABLE_WITH_MAJOR_CHANGES`

**Motivo.** El diseño conceptual de MB-PDS es correcto y no requiere rediseño. El ciclo F0–F7, los tres perfiles con dimensión dominante, la taxonomía de componentes, la propiedad de datos, los niveles A0–A4 y la disciplina de evidencia forman un sistema coherente y bien fundado, con partes que están claramente por encima del estándar habitual en metodologías internas (§74.2, §32.2, §15.3, §13.4). El documento además se somete a su propio gobierno y declara sus limitaciones sin maquillarlas, lo que es una condición necesaria para que una revisión crítica sirva de algo.

No es `APPROVABLE_WITH_MINOR_CHANGES` porque existen: (a) un bloqueante de ejecutabilidad no resuelto en el perfil que aplica al proyecto más importante del portafolio (H-C01); (b) contradicciones estructurales que degradan la trazabilidad, que es el valor central declarado de la metodología (H-C02, H-C03, H-M01); (c) omisiones de control materiales en el área donde el sistema es más novedoso y menos probado —la trazabilidad de las acciones de IA— además de cifrado en reposo y supply chain en gates (H-C04, H-A03, H-A04); y (d) un problema de volumen que afecta directamente a la ejecutabilidad por agentes, que es el modo de operación previsto (H-A13).

No es `REQUIRES_REDESIGN` porque ninguno de esos problemas afecta a la estructura: son correcciones dentro del diseño existente, no reemplazos. Y no es `NOT_YET_REVIEWABLE` porque el documento está completo, internamente coherente en lo sustantivo, y la preauditoría dejó explícito lo que faltaba.

### Condiciones para pasar a `VALIDATED DRAFT` (v0.2)

**Bloqueantes de piloto — deben resolverse antes de aplicar MB-PDS a cualquier proyecto:**

1. H-C01 — Decisión de JC sobre segregación compensatoria en equipo pequeño. Sin esto, el piloto Profundo no puede ejecutarse sin incumplir la metodología.
2. H-C05 — Mantenedor documental nombrado.
3. H-A05 — Regla explícita de GO/NO-GO humano, como DEC.
4. H-C06 — Decisión de JC sobre alcance transversal (restringir o anexar equivalencias).

**Bloqueantes de v0.2 — deben resolverse antes de publicar la versión validada:**

5. H-C02 — G3 redefinido como checkpoints nominados; excepción declarada en §72.4.
6. H-C03 — Plantilla única de Gate Record; taxonomía única de resultado de gate.
7. H-C04 — `AI_AUTONOMY_REGISTER.md` creado y auditoría ampliada con identidad de agente.
8. H-M01, H-M02, H-M04 — Numeración corregida, secciones retituladas, apéndices duplicados eliminados. Reabrir PA-005 y PA-006.
9. H-A01 — "Material" y "proporcional" definidos.
10. H-A02 — Leyendas de las cuatro matrices operativas corregidas.
11. H-A03, H-A04 — Cifrado en reposo y supply chain incorporados a los checklists de G3, G6 y G8.
12. H-A06, H-A07 — Checkpoint Ready incorporado a las tablas de gates; una sola lista canónica de gates por perfil.
13. H-A11 — Plan de validación con línea base y umbrales antes de iniciar el piloto. Esta condición debe cumplirse **antes** del piloto, no después: una línea base retrospectiva no es línea base.

**Recomendado para v0.2, no bloqueante:**

14. H-A13 — División en CORE / ANNEXES / TEMPLATES más brief de agente.
15. H-A08, H-A09 — Reducción de taxonomías de estado y de artefactos de continuidad.
16. H-A10 — Reclasificación de los planes de adaptación como backlog priorizado.
17. H-A12 — Criterio operativo de frontera F3/F4.

### Sobre el camino a v1.0

§172 exige tres aplicaciones validadas. Sugiero una precondición adicional derivada de esta revisión: **el piloto Ligero debe ejecutarse primero y en solitario**, y su resultado debe usarse para calibrar el volumen antes de comprometer un piloto Profundo. La razón es de riesgo: si MB-PDS resulta desproporcionado en Ligero —que es el caso más frecuente y el que más determina la percepción del equipo— corregirlo cuesta días. Si se descubre en el piloto Profundo de Finance OS, cuesta un ciclo de producto.

### Nota final sobre esta revisión

Esta revisión no cierra ninguna observación del registro existente. Conforme a §4 del brief, no he cerrado observaciones sin evidencia ni he inventado decisiones de JC. Todos los hallazgos que requieren una decisión de negocio, riesgo o recursos están marcados como tales y trasladados a `MB-PDS_Claude_Open_Questions_v0.1.md`. Tampoco he verificado la coherencia con LIP-001, la Guía Simple, Digital Brains ni los briefs de Finance OS, porque no formaron parte del paquete; esa verificación sigue pendiente y es condición de §172.5 para v1.0.
