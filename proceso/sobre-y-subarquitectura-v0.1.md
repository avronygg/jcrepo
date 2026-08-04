---
document_id: MB-PDS-CLAUDE-OVER-UNDER-REVIEW
title: MB-PDS — Evaluación de sobrearquitectura y subarquitectura (Claude)
version: 0.1
status: REVIEW_OUTPUT
review_target: MB-PDS_Main_Brain_Product_Development_System_v0.1_REVIEW_CANDIDATE.md
reviewer: Claude (claude-opus-5)
mode: FULL_JC
date: 2026-08-04
---

# MB-PDS — Over / Under-Architecture Review v0.1

## Marco de evaluación

El propio documento define los dos fallos que hay que medir (#27):

> **Subarquitectura:** construir demasiado rápido sin controles suficientes.
> **Sobrearquitectura:** aplicar procesos, documentos y gates que no generan valor proporcional.

Aplico esos criterios a MB-PDS **como sistema metodológico**, no a los productos que produce. Es decir: ¿la metodología misma está sobre o subarquitecturada para su contexto real?

**Contexto real asumido**, derivado del paquete y declarado explícitamente para que pueda corregirse:

- Equipo pequeño: JC como Decision Owner, más agentes de IA como implementadores supervisados (§42.1, §42.14).
- Tres proyectos activos de perfil distinto: PrimeOps (operativo, en producción), Finance OS (Profundo, multiempresa, financiero), Digital Brains (conceptual y de infraestructura).
- Herramientas actuales: documentos Markdown, Obsidian o repositorio, sin automatización metodológica hasta después de validar (§175.6).
- MB-PDS aún no ha sido aplicado a ningún proyecto (PA-012 ABIERTO).

**Escala de veredicto por dimensión:**

| Veredicto | Significado |
|---|---|
| `SOBREARQUITECTURA` | El control cuesta más de lo que protege en este contexto. |
| `SOBREARQUITECTURA PARCIAL` | El diseño es correcto pero su expresión operativa excede la capacidad de ejecución. |
| `PROPORCIONADO` | Correcto para el contexto. |
| `SUBARQUITECTURA PARCIAL` | Faltan controles concretos en un área acotada. |
| `SUBARQUITECTURA` | Un riesgo material queda sin control. |

**Resumen:**

| Dimensión | Veredicto |
|---|---|
| 1. Fases | `PROPORCIONADO` con una frontera sin criterio |
| 2. Gates | `SOBREARQUITECTURA PARCIAL` |
| 3. Artefactos | `SOBREARQUITECTURA` |
| 4. Roles | `SUBARQUITECTURA` en la vía de ejecución real |
| 5. Modularidad | `PROPORCIONADO`, la dimensión mejor resuelta |
| 6. Seguridad | `SUBARQUITECTURA PARCIAL` |
| 7. Datos | `PROPORCIONADO` con dos omisiones |
| 8. Operación | `SUBARQUITECTURA PARCIAL` |
| 9. IA | `SUBARQUITECTURA` — la brecha más grande del documento |
| 10. Adopción | `SOBREARQUITECTURA` en el plan, `SUBARQUITECTURA` en el gobierno |

---

## 1. Fases

**Veredicto: `PROPORCIONADO`, con una frontera sin criterio operativo.**

Ocho fases para un ciclo que va de definición a retiro es una cantidad razonable y cada una tiene una pregunta propia bien formulada (§60.1, §61.1, §62.1, §63.1, §64.1, §65.1, §66.1, §67.1). Ninguna sobra. La estructura no es cascada porque #50 lo desarma explícitamente con iteración interna, solapamiento controlado y retorno obligatorio.

Responde la pregunta 1 del brief: **sí, F0–F7 representa correctamente el ciclo transversal**, con la reserva de CON-023 sobre iniciativas no tecnológicas.

**Lo que está bien dimensionado:**

- La subdivisión de F7 en F7A–F7E (§67.3) es el acierto menos evidente del bloque. Reconoce que "producción" no es un evento sino cinco estados con controles distintos, y en particular que F7E (retiro) existe. La mayoría de metodologías internas termina en el despliegue.
- El solapamiento controlado (§56.2) con sus cuatro condiciones y su prohibición explícita (§56.3) evita que la secuencia se lea como cascada sin abrir la puerta a saltarse gates.
- La regla de causa raíz para el retorno (§84.1) es correcta y ejecutable.

**Lo que no está resuelto:**

La frontera F3/F4 no tiene criterio verificable (H-A12). §63.3 sitúa en F3 "app shell, navegación, design system, contratos iniciales, datos semilla" y "primera vertical slice técnica"; §64.3 define la vertical slice de F4 con la misma anatomía. Los antipatrones de §63.11 nombran el riesgo correctamente pero de forma cualitativa. Responde con matiz la pregunta 2 del brief: **F3 y F4 están suficientemente diferenciadas en propósito, no en criterio de salida.** Es una diferencia práctica: bajo presión, lo que decide es el criterio.

Propuesta: una capacidad pertenece a F3 si y solo si la consumirán dos o más slices funcionales previstas, o la exige un control de G3/G4. Y F3 no implementa reglas de dominio.

**Sobre §26** — "Aplicación de la arquitectura modular dentro de MB-PDS" recorre F0–F7 en paralelo al bloque de fases, con menos detalle. Es una segunda narración del mismo ciclo. Debería ser una tabla de una fila por fase con la pregunta modular específica.

---

## 2. Gates

**Veredicto: `SOBREARQUITECTURA PARCIAL`.**

El marco general de gates (#36) es de los mejores fragmentos del documento: §40.2 declara lo que un gate *no* es —reunión obligatoria, firma burocrática, exigencia de perfección—, §40.5 impide condiciones indefinidas, y §40.6 desacopla gate de fase. MBPDS-DEC-030 y DEC-040 lo formalizan. Ese diseño es correcto.

El problema no es el marco sino el inventario y su expresión.

**Recuento real.** Diez gates numerados (G0–G9) más G2-M, más el checkpoint de F2, más diez gates especializados condicionales (§41.1: Legal/Compliance, Financiero, Privacidad, Migración, Performance, Proveedor, Accesibilidad, Comercial, Cambio Arquitectónico, Cierre/Retiro). Total: veintitrés controles nominados. Y como §68.3 y DEC-055 permiten instanciar gates por slice, módulo, integración, release o producto, el número de instancias en un proyecto Estándar puede llegar fácilmente a varias decenas.

**Sobrearquitectura concreta:**

- **G2 y G2-M se solapan** (H-M10). G2 verifica siete elementos; G2-M tiene quince criterios y diez bloqueantes que incluyen los siete de G2 más los específicamente modulares. En un proyecto con módulos, se revisa dos veces. En uno sin módulos, G2 queda sin checklist propio. Responde la pregunta 3 del brief: **G0–G9 son comprensibles y en general no redundantes, pero G2 y G2-M sí lo son parcialmente.** Fusionar en un G2 con dos bloques, marcando el modular `NOT_APPLICABLE` cuando corresponda.
- **Diez gates especializados sin criterio de activación tabulado.** Solo el de compliance tiene triggers (§140.2). Los otros nueve dependen de que alguien recuerde que existen. Un control que depende de la memoria no es un control.
- **Cuatro checklists extensos** (G3 con 27 ítems, G4 con 16, G6 con 22, G8 con 20) sin versión reducida para perfil Ligero, pese a que §48.9 promete que "un gate Ligero puede resolverse con un checklist breve". La promesa existe; el checklist breve no.

**Subarquitectura concreta dentro de la misma dimensión:**

- El **checkpoint Ready de F2 no está en ninguna tabla de gates mínimos** (CON-025). Es el control más barato del sistema y el único que quedó fuera de la verificación.
- **No hay orden garantizado entre G4 y G5** (CON-026): se puede aprobar funcionalidad construida sobre foundation no aprobada.
- **G3 progresivo colisiona con el límite de arrastre** (CON-002, CON-003).

**Recomendación de conjunto:** reducir a nueve gates numerados fusionando G2/G2-M, incorporar el checkpoint Ready a las tablas, tabular los triggers de los diez gates especializados en una única tabla de activación, y publicar versiones de una página de los checklists G3/G4/G6/G8 para perfil Ligero y Estándar.

---

## 3. Artefactos

**Veredicto: `SOBREARQUITECTURA`.**

Esta es la dimensión con mayor desajuste entre diseño y capacidad de ejecución.

**Recuento.** El catálogo maestro (#144) define nueve familias con aproximadamente sesenta artefactos nominales. A ellos se suman las plantillas de ítem individual (DEC, ADR, Risk Item, Debt Item, Change Request, Gate Record, Incident Postmortem) que no están catalogadas (H-M18). La estructura de carpetas (§158.2) define nueve directorios de primer nivel y unos cuarenta archivos.

**Cinco casos concretos de sobrearquitectura:**

**3.1 — Seis artefactos de continuidad para un problema** (H-A09). `PROJECT_INDEX` (8 bloques), `D8_LITE`, `CONTEXT_PACK` (18 secciones), `HANDOFF_RECORD`, `SESSION_LOG`, `CURRENT_STATE`. Más de la mitad del Context Pack reproduce el Project Index. `CURRENT_STATE` se define como "vista actual cuando no existe Project Index", es decir, un tercer artefacto para el mismo contenido bajo otra condición. Responde la pregunta 18 del brief: **se duplican en al menos tres de los seis**. Propuesta: dos artefactos (`PROJECT_INDEX` durable, `D8_LITE` snapshot) más `HANDOFF_RECORD` para el evento, y Context Pack redefinido como procedimiento de generación en lugar de artefacto mantenido.

**3.2 — MODULE_MANIFEST con veinticinco secciones** para cualquier componente "relevante" (§26.1), término no definido (H-M11). Para Finance OS completo es proporcionado. Para "Facturas dentro de Finance OS" —el ejemplo que el propio documento da de módulo interno en #10— es desproporcionado. Propuesta: `MODULE_MANIFEST-lite` de ocho campos (module_id, tipo, propietario, datos propios, interfaces expuestas, dependencias, nivel H, responsable operativo) para módulos internos, y el manifest completo para aplicaciones independientes, servicios compartidos y módulos interoperables.

**3.3 — TRACEABILITY_MATRIX de nueve columnas obligatoria en Profundo** (§157, §169.1). Requirement ID, Source, Risk, Design, Implementation, Test ID, Evidence, Gate, Status, mantenida a mano para un sistema financiero completo. Se degradará al segundo mes: es el artefacto con mayor costo de mantenimiento y menor tolerancia a la desactualización, porque una matriz de trazabilidad parcialmente actualizada es peor que ninguna. Propuesta: limitar la trazabilidad obligatoria a requisitos vinculados a riesgo alto o crítico, cálculos financieros, permisos y migraciones —no a todo el sistema—, y derivarla de identificadores en tests y commits en lugar de mantenerla como documento.

**3.4 — Aproximadamente ochenta etiquetas de estado en doce taxonomías** (H-A08). Proyecto (15), fase (7), gate (11), decisión (8), backlog (11), deuda (8), resultado de prueba (6), resultado de release (4), go/no-go (5), decisión de piloto (6), documental (7), compliance (6). Con solapamientos no jerarquizados: `PAUSED` aparece en tres taxonomías, `BLOCKED` en tres, `REOPENED` en tres, `DEFERRED` en dos. Sin herramienta de validación —y §175.6 posterga la automatización— nadie sostendrá esto de forma consistente.

**3.5 — El propio MB-PDS no pasa el test de §48.1.** La regla exige que todo artefacto responda "qué decisión habilita, qué riesgo controla, quién lo usa, y cuándo debe actualizarse", y que si no hay respuesta clara "debe combinarse, simplificarse o eliminarse". Aplicada al documento como artefacto único de 192 secciones, la respuesta no es clara: habilita muchas decisiones distintas para usuarios distintos en momentos distintos. Eso es la definición de un documento que debe dividirse. PA-010 lo dejó abierto correctamente. Responde la pregunta 20 del brief: **sí, debe dividirse**, y la razón más fuerte no es la fricción humana sino la ejecutabilidad por agentes (H-A13).

**Artefactos huérfanos** (H-B02, H-B03, H-B04): `PROJECT_CHARTER`, `SESSION_LOG`, `CURRENT_STATE` aparecen solo en el catálogo; `FOUNDATION_RECORD` está catalogado y ubicado pero no se describe en F3; `MBPDS_CLASSIFICATION` está catalogado pero no ubicado; `TEMPLATE_REGISTRY` se declara obligatorio y no está ni catalogado ni ubicado (CON-018).

**Lo que sí está bien dimensionado en esta dimensión:**

- §39.1 (regla de consolidación) y §39.2 (regla de reutilización) son correctas y suficientes para evitar la proliferación de archivos, si se aplican.
- §158.3 (estructura Ligera de cuatro archivos) es exactamente la proporción correcta para ese perfil.
- §161.2 (`NOT_APPLICABLE — motivo`) es el mecanismo adecuado, pero no está incorporado a ninguna plantilla ni checklist (H-B12).

Responde la pregunta 6 del brief: **sí, hay artefactos obligatorios que no aportan valor proporcional.** Los tres principales: Context Pack como artefacto mantenido, Traceability Matrix completa, y Module Manifest de 25 secciones para módulos internos.

---

## 4. Roles

**Veredicto: `SUBARQUITECTURA` en la vía de ejecución real.**

El catálogo de roles (#38, catorce roles) es correcto como taxonomía de responsabilidades, y §38 aclara explícitamente que "no implican necesariamente personas distintas". §39 admite combinación por perfil. Hasta ahí, proporcionado.

El fallo está en la única parte que importa para el contexto real: **qué hacer cuando no hay segunda persona.**

**El vacío, en detalle** (CON-001, H-C01):

- §43.3 exige separar o someter a revisión independiente seis pares de responsabilidades en perfil Profundo.
- §44.3 ofrece seis mecanismos de separación proporcional: segunda persona, segundo agente con instrucción crítica independiente, pruebas automáticas, revisión especializada, aprobación humana, o combinación de evidencia. De esos seis, tres requieren una segunda persona, uno está limitado por la propia frase que lo introduce, y dos —pruebas automáticas y combinación de evidencia— **no están desarrollados en ninguna parte del documento**.
- No existe una regla que diga qué controles automatizados equivalen a revisión independiente, para qué acciones, con qué evidencia.

Responde la pregunta 17 del brief: **no, la segregación no funciona en equipos pequeños tal como está escrita.** Y no funciona precisamente en el perfil donde más importa.

**Lo que falta específicamente:**

1. Una tabla de **equivalencias de control**: acción crítica → control automatizado aceptable como revisión independiente → evidencia exigida. Ejemplo: "cambio de política RLS → suite de tests de acceso cruzado que falla el pipeline, con casos permitido/denegado por organización y por empresa → salida del pipeline enlazada al Gate Record".
2. Una **lista irreducible** de acciones donde ningún control automatizado sustituye la segunda firma humana. Mi propuesta mínima: migración destructiva en producción, cambio de tenancy o RLS en producción, creación o rotación de secretos de producción, compromiso financiero o legal externo.
3. Un mecanismo de **revisión diferida** que convierta la aprobación unipersonal en deuda visible con trigger de cierre, en lugar de en incumplimiento silencioso.

**Sobrearquitectura menor en la misma dimensión:** §37.6 exige diferenciar once roles en perfil Profundo. Para un equipo de una persona esto se resuelve declarando once veces el mismo nombre, lo que es ritual. Sería más honesto y más útil exigir que se declaren los **conflictos de segregación existentes** —que §52.3 ya pide para la matriz RACI Profunda— en lugar de la lista de roles.

**Un acierto que conviene preservar:** §46.1 (principio de aprobación por riesgo) — "Un cambio de pocas líneas puede requerir máxima aprobación si afecta identidad, permisos, dinero, datos, contratos, o producción". Es la regla correcta y desactiva el criterio de tamaño, que es el error habitual.

---

## 5. Modularidad

**Veredicto: `PROPORCIONADO`. Es la dimensión mejor resuelta del documento.**

Responde afirmativamente las preguntas 8, 9 y 11 del brief, con matices acotados.

**Pregunta 8 — independencia lógica vs física: bien resuelta.** §7.6 hace la modularidad lógica obligatoria y la separación física condicional; §13.1 define qué exige la independencia lógica; §13.2 declara que un componente no necesita empezar separado; §13.5 define la ruta de evolución capacidad → módulo → contrato → uso demostrado → evaluación de extracción → servicio independiente. Es correcto y es el orden inverso al que se toma por defecto en la industria.

**Pregunta 9 — el Hub está correctamente delimitado.** §14.2 (responsabilidades obligatorias), §14.3 (condicionales, con la advertencia de que "no deben incorporarse automáticamente"), §14.4 (prohibidas por defecto) y §14.5 (H0–H3) forman un conjunto coherente. §14.4 es especialmente valioso porque nombra el modo de fallo real: el hub que se convierte en intermediario obligatorio de cada transacción y en punto único de falla.

**Pregunta 10 — propiedad de datos, contratos y servicios compartidos: suficientes.** §16.1 (propietario único de la verdad con ejemplos concretos), §16.3 (prohibición de acceso directo), §16.5 (duplicación controlada con cinco condiciones), §15.3 (gate de nueve condiciones para crear un servicio compartido), §17.3 (contenido mínimo de contrato, diecinueve campos). Es material directamente aplicable.

**Pregunta 11 — la metodología evita microservicios prematuros, con una fisura.** §13.4 (motivos que no justifican separación), el objetivo 11 de §9, el antipatrón de §61.11 y el bloqueante de §27.4 ("se exige microservicio sin valor demostrado") apuntan todos en la misma dirección. La fisura es §13.3 (H-M07): doce criterios de extracción con umbral de uno solo y sin exigencia de evidencia observada. Tres de esos doce son afirmables sin datos: "escalabilidad significativamente distinta", "frecuencia de cambios que genere fricción", "equipo propietario independiente". Propuesta: exigir dos criterios, evidencia observada y no proyectada para al menos uno, y un ADR con la alternativa "mantener integrado" evaluada.

**Subarquitectura menor:** el nivel H3 se declara "excepcional" sin aprobador ni gate (H-M08). "Excepcional" sin procedimiento significa "desaconsejado".

**Sobrearquitectura menor:** ocho tipos primarios de componente (#10) es probablemente uno o dos más de los necesarios. La frontera entre "módulo interoperable" y "aplicación independiente" depende del modelo de despliegue, que es lo que la metodología dice que no debe decidirse temprano. En la práctica se elegirá por intuición y se corregirá después, lo que está bien, pero conviene decirlo explícitamente en §12.1.

---

## 6. Seguridad

**Veredicto: `SUBARQUITECTURA PARCIAL`.**

La base es sólida: denegar por defecto (§115.6), mínimo privilegio (§115.7), seguridad del lado servidor (§115.4), secure defaults (§115.5), prohibición de cuentas compartidas (§116.5), gestión de secretos (#109) con la regla correcta de que una exposición es un incidente aunque no haya evidencia de uso (§119.4), y pruebas RLS con seis escenarios nominados (§118.3). El checklist G3 (#134) es concreto y verificable.

Las brechas son acotadas pero relevantes, y tres de ellas afectan directamente a Finance OS.

**6.1 — No hay cifrado en reposo en ninguna parte salvo backups** (H-A03). §21 exige cifrado en tránsito. §115.3 lista "cifrado" sin calificar. §126.4 lo exige para backups. El checklist G3 §144.3 enumera propietario, fuente de verdad, sensibilidad, retención, integridad y eliminación, y no lo menciona. Un sistema financiero multiempresa puede cerrar G3 sin haberlo evaluado.

**6.2 — Supply chain no aparece en ningún gate de release** (H-A04). #127 y #128 son correctos como sección. G6 no verifica vulnerabilidades; G8 no verifica dependencias ni licencias. Una vulnerabilidad crítica conocida no bloquea producción en ningún punto. Y para el objetivo de comercializar módulos (§9, objetivo 9), no existe verificación de licencias en ningún gate, que es el riesgo legal más caro de descubrir tarde porque su remediación es reescribir.

**6.3 — El GO/NO-GO de producción no está reservado a un humano** (H-A05). §7.5 condiciona el gate, no el aprobador; §67.8 no nomina; §133.6 define los valores sin decir quién los emite; §45.1 admite "A3/A4 bajo gate y rollback" para despliegue en producción. La lectura de que un agente puede emitir el GO es defendible.

**6.4 — El threat model se exige sin método ni criterio de suficiencia** (H-M27). §120.2 define contenido y §120.3 nueve escenarios, pero sin método nominal ni definición de completitud. Un equipo pequeño producirá una lista de las amenazas que ya conocía.

**6.5 — La aprobación de excepciones metodológicas no tiene autoridad definida** (CON-027), lo que afecta especialmente a excepciones sobre controles de seguridad.

**Sobrearquitectura en esta dimensión: ninguna relevante.** Los controles de seguridad exigidos son los mínimos razonables para el tipo de sistema. La escalabilidad por perfil (§120.1 hace el threat model condicional en Estándar) está bien calibrada.

Responde la pregunta 13 del brief: **tenancy, RLS, secretos y migración están suficientemente controlados; restauración lo está solo en Profundo (ver dimensión 8); faltan cifrado en reposo y supply chain en gates.**

Responde la pregunta 15: **sí, faltan controles de supply chain (en gates), de privacidad (ver 6.6) y de continuidad (ver dimensión 8).**

**6.6 — Privacidad.** #129 existe y es correcto en principios (minimización, propósito, transparencia, retención). Pero: no hay Gate de Privacidad en el catálogo principal —§41.1 lo lista como condicional sin trigger—, no hay checklist, no hay evaluación de impacto para tratamientos de riesgo alto, y §139.8 está redactado para el producto que usa IA y no para el uso de IA en el desarrollo (CON-017). MBPDS-OBS-041 difiere la privacidad de agentes a "Especialización" cuando debería ser transversal, dado que los agentes intervienen en todos los proyectos.

---

## 7. Datos

**Veredicto: `PROPORCIONADO`, con dos omisiones acotadas.**

Es, junto a modularidad, el bloque técnicamente más maduro. §16.1 (propietario único de la verdad), §16.2 (ocho atributos por dato), §16.5 (duplicación controlada con condiciones), §16.6 (multiempresa), §16.8 (clasificación en siete niveles), #112 (gobierno de datos), #113 (migraciones con el patrón expand → migrate → verify → contract), #114 (reconciliación), #115 (retención, eliminación y anonimización) y #116–#117 (backups y restauración con la regla de que un backup no existe si no puede restaurarse).

**Aciertos que conviene proteger:**

- §123.5 (compatibilidad progresiva expand/migrate/verify/contract) es la práctica correcta y rara vez está escrita.
- §125.2: "La eliminación no se realizará solo porque un usuario pulse un botón" — es la formulación exacta del problema.
- §124.4: toda diferencia de reconciliación debe registrarse, clasificarse, investigarse y resolverse o aceptarse. Cierra el bucle.
- §121.3: los logs de auditoría no deben ser modificables por usuarios normales.

**Omisión 1 — cifrado en reposo** (ya tratado en dimensión 6, se repite aquí porque el punto de aplicación es el checklist de datos).

**Omisión 2 — los eventos de auditoría no distinguen actor humano de agente** (H-C04). §121.2 define "actor" sin tipificar. Para un sistema donde los agentes ejecutan acciones A2–A4, esto hace que la auditoría no permita responder quién actuó. Ver dimensión 9.

**Sobrearquitectura menor:** el diccionario de datos (§122.3) se exige para "sistemas Estándar o Profundos" sobre "campos críticos", sin definir crítico. En la práctica se interpretará como todos los campos o como ninguno.

---

## 8. Operación

**Veredicto: `SUBARQUITECTURA PARCIAL`.**

La base existe y es correcta: runbook con plantilla de quince secciones (#132), modelo de soporte (#131), observabilidad con señales por perfil (#118), alertas accionables con la advertencia de alert fatigue (§130.3), severidades SEV-1 a SEV-4, respuesta a incidentes en diez pasos (§89.6), postmortem sin culpables (§89.8) y la regla de aprendizaje (§89.9). §25.2 —"Un módulo sin responsable operativo no deberá pasar a producción"— es la regla correcta.

**Brechas concretas:**

**8.1 — Las severidades no determinan nada operativo** (H-M20). SEV-1 a SEV-4 se definen cualitativamente; §130.5 exige "tiempo esperado de respuesta" para alertas críticas; no hay tabla que conecte ambos. Durante un incidente, la severidad es una etiqueta descriptiva.

**8.2 — El rollback es obligatorio en Estándar pero no se ensaya hasta Profundo** (CON-009). Contrasta con la regla de backups (§126.1), que sí exige demostrar la restauración. Es una asimetría sin justificación aparente.

**8.3 — RPO/RTO se exigen por perfil en la matriz y por criticidad en §22.6** (CON-008). Un módulo Estándar operacionalmente crítico cae en `C`.

**8.4 — No hay control de costo operativo antes de producción** (H-M21). "Costos" aparece en G9 (§67.9), en la evaluación de proveedores (§137.7) y en la revisión periódica (§101.3). No aparece en G2, G3, G4, G6 ni G8. Para un producto multiempresa (§9, objetivo 14: evolución a SaaS), el costo unitario por tenant se descubre después de estar en producción, y suele estar determinado por decisiones de F1.

**8.5 — Riesgos y deuda no tienen cadencia mínima obligatoria** (H-M17). §87.7 fija disparadores por evento para la deuda; #88 no fija ninguno para riesgos; §101.2 declara que no hay frecuencia universal. En un proyecto que pasa meses sin release, no se dispara ninguna revisión.

**8.6 — No hay criterio de pausa o cancelación en perfil Estándar** (H-M22). §60.5 lo exige solo en Profundo. Sin criterio de abandono definido en G1, la decisión de cancelar se toma siempre contra la inversión ya realizada.

**Sobrearquitectura menor:** el runbook de quince secciones (§142.2) es correcto para Profundo y excesivo para una herramienta interna Ligera que despliega una exportación CSV. §35 lo marca `N/C` en Ligero, lo que es adecuado; conviene añadir una versión de cinco líneas para Estándar simple.

Responde la pregunta 14 del brief: **G6 exige evidencia adecuada; G8 exige evidencia adecuada salvo supply chain y costo; G9 exige evidencia adecuada pero sus métricas quedan sin definir (MBPDS-OBS-022, "Por proyecto"), lo que hace que el gate dependa enteramente de una decisión que aún no se ha tomado.**

---

## 9. Inteligencia artificial

**Veredicto: `SUBARQUITECTURA`. Es la brecha más importante del documento.**

Y lo es por una razón específica: es la dimensión donde MB-PDS es más innovador y donde menos precedente existe, lo que hace que las omisiones sean más difíciles de detectar por comparación.

**Lo que está bien y es valioso:**

- A0–A4 (#41) es una escala clara, con verbos concretos por nivel y una lista explícita de lo que A4 **no** autoriza. Responde afirmativamente la pregunta 16 del brief: **sí, A0–A4 es una taxonomía útil y aplicable.**
- §45.1 (autonomía por ambiente) cruza acción × ambiente, que es la matriz correcta.
- §45.2 (no herencia de autonomía) es la regla adecuada y poco obvia.
- §74.2 y §47.4 (evidencia insuficiente y prohibición de consenso artificial) atacan el modo de fallo específico de trabajar con modelos.
- §98 (handoff entre agentes) con §98.2 (distinguir hechos, decisiones aprobadas, propuestas, hipótesis, opiniones y elementos descartados) es exactamente el control que evita la contaminación de contexto.

**Las brechas, en orden de gravedad:**

**9.1 — No existe registro de autonomía concedida** (H-C04). §45.2 dice que la autonomía no se hereda; nada dice dónde consta qué se concedió. §132.6 exige que las acciones A4 estén "previamente aprobadas" sin indicar dónde. El catálogo de artefactos (#144, nueve familias) no incluye ninguno. `00_GOVERNANCE/` no tiene carpeta equivalente. Consecuencia: la regla de no herencia es inverificable, y no hay forma de responder "¿qué autonomía tenía este agente cuando ejecutó esto?".

**9.2 — La auditoría no identifica al agente** (H-C04). §121.2 define el evento auditable con "actor, acción, recurso, tenant, fecha, origen, resultado, correlation ID". No exige `actor_type`, `agent_id`, modelo, versión, nivel de autonomía ni humano responsable. §116.1 sí reconoce al agente como identidad trazable, lo que confirma que es una omisión y no una decisión. Consecuencia: un postmortem (§89.8) que exige línea de tiempo y causa raíz no puede atribuir una acción ejecutada por un agente.

**9.3 — Los modelos y prompts no son dependencias inventariadas** (H-M13). §137.1 inventaría librerías, servicios, imágenes, acciones, proveedores y herramientas. No modelos, versiones de modelo ni prompts de sistema. Consecuencia: si el proveedor actualiza el modelo, el cambio de comportamiento del "implementador" del proyecto es indetectable y no correlacionable.

**9.4 — Los datos productivos enviados a proveedores de IA no tienen control de minimización** (CON-017). Copiar a staging exige seis controles; enviar a un modelo externo, ninguno equivalente.

**9.5 — El nivel de autonomía no es dimensión de clasificación de profundidad** (H-M15). Las once dimensiones de §29 no incluyen la autonomía concedida, y §34.4 (elevación automática) no la menciona. Un proyecto Ligero con un agente operando en A3 tiene un perfil de riesgo distinto a uno íntegramente manual. Responde la pregunta 7 del brief: **sí, falta un elevador automático, y este es el más específico del contexto Main Brain.**

**9.6 — La regeneración de artefactos por IA se autocalifica** (CON-016). §86.6 permite regenerar con "revisión cuando el cambio sea material", dejando la calificación de materialidad al mismo agente que produce el cambio.

**9.7 — El GO/NO-GO de producción no está reservado a un humano** (H-A05).

**Sobrearquitectura en esta dimensión: ninguna.** Al contrario: A0–A4 es de las pocas taxonomías del documento con el tamaño correcto (cinco niveles, no quince).

**Recomendación de conjunto.** Crear un bloque compacto de "Gobierno de agentes" que reúna: el registro de autonomía (`AI_AUTONOMY_REGISTER.md`), la extensión de los campos de auditoría, la inclusión de modelos y prompts en el inventario de dependencias, el control de datos enviados a proveedores, la autonomía como dimensión de perfil, y la regla de GO/NO-GO humano. Son seis reglas, caben en tres páginas, y cierran la brecha más grande del documento.

---

## 10. Adopción

**Veredicto: `SOBREARQUITECTURA` en el plan de adopción, `SUBARQUITECTURA` en el gobierno de la propia metodología.**

**Sobrearquitectura del plan:**

**10.1 — Los planes de adaptación exigen reconstrucción retrospectiva pese a prohibirla** (CON-007). §176.2 fija nueve artefactos mínimos; §178.2 exige quince acciones para Finance OS y §177.2 doce para PrimeOps, incluyendo una revisión G9 retroactiva sobre un período que transcurrió sin instrumentación. La política (§175.7, §176.3) y el plan concreto se contradicen.

**10.2 — El piloto propone tres perfiles en paralelo** (§175.3). Con un equipo pequeño y sin haber calibrado el volumen, tres pilotos simultáneos multiplican el costo del error metodológico. Recomiendo secuenciar: Ligero primero y en solitario, porque es el caso más frecuente, el más barato de corregir y el que más determina la percepción del equipo. Si MB-PDS resulta desproporcionado en Ligero, corregirlo cuesta días; si se descubre en el piloto Profundo de Finance OS, cuesta un ciclo de producto.

**10.3 — El volumen es en sí mismo un riesgo de adopción** (H-A13), y en este contexto lo es de una forma poco habitual: el ejecutor previsto es un agente de IA con ventana de contexto finita. Un normativo de 192 secciones no cabe junto con el contexto del proyecto, el código y las decisiones vigentes. En la práctica cada agente recibirá un extracto distinto y aplicará un subconjunto distinto de MB-PDS, sin que nadie pueda detectar qué omitió. Es un fallo silencioso y es más grave que la fricción humana.

**Subarquitectura del gobierno:**

**10.4 — MB-PDS no tiene mantenedor asignado** (CON-024, H-C05). §185.3 lista roles "posibles" y §185.2 asigna la custodia a un conjunto documental. La consecuencia es binaria: o todo cambio escala a JC —reproduciendo el cuello de botella de la dimensión 4 en el plano metodológico— o los proyectos divergen localmente sin que nadie lo detecte hasta que dos discrepan en un gate.

**10.5 — El plan de validación no puede refutar sus hipótesis** (H-A11). H1–H5 son comparativas sin línea base instrumentada ni umbral. §181.5 lista veinte métricas sin instrumento. Tres son estructuralmente no medibles. Y quien evalúa el piloto es quien redactó la metodología, sin que §44.4 (conflictos de interés) se aplique a MB-PDS mismo. Sin corregir esto antes del piloto, la transición a v0.2 será un juicio, no una validación.

**10.6 — La Guía Simple es una fuente normativa de facto no reconciliada.** §180 declara correctamente que es subordinada y que no debe crear fases paralelas ni alterar gates, pero PA-011 y MBPDS-OBS-010 confirman que la comparación línea por línea no se ha hecho. **No pude verificarlo**: la guía no formó parte del paquete. Inferencia no verificada, marcada como tal: si el equipo encuentra la guía más usable que MB-PDS —que es lo previsible dado el volumen— la guía se convertirá en la fuente real y la divergencia será silenciosa.

**Riesgos de adopción por proyecto** (pregunta 23 del brief):

| Proyecto | Riesgo principal | Severidad | Mitigación propuesta |
|---|---|---|---|
| **Finance OS** | Perfil Profundo exige segregación inejecutable con el equipo actual (CON-001). El plan de adaptación exige quince artefactos antes de operar (CON-007). Cifrado en reposo y supply chain sin control (H-A03, H-A04). | CRÍTICA | Resolver H-C01 antes de iniciar. Reducir la adaptación a §176.2 y priorizar Access Control Matrix y pruebas de tenancy sobre documentación. Añadir cifrado en reposo al checklist G3. |
| **PrimeOps** | G9 retroactiva sobre un período sin instrumentación (CON-007). Doce acciones de regularización sobre un sistema ya en producción y funcionando. | ALTA | Sustituir la G9 retroactiva por la primera revisión operativa bajo formato G9 en la próxima ventana. Reclasificar las doce acciones como backlog priorizado por riesgo. |
| **Digital Brains** | Es simultáneamente fuente conceptual de MB-PDS, proyecto sometido a MB-PDS y futura infraestructura de soporte de MB-PDS (§179.1). §179.2 reconoce la necesidad de separar seis capas. Riesgo de circularidad: la metodología se valida contra la fuente que la generó. | ALTA | Definir explícitamente qué versión de Digital Brains es la fuente normativa congelada para v0.2, y prohibir que el aprendizaje del piloto modifique esa fuente durante el propio piloto. Aplicar §100.4 (validación antes de elevar) a MB-PDS mismo. |
| **Proyectos nuevos Ligeros** | Percepción de burocracia si se aplica el volumen completo. Es el riesgo de adopción con mayor efecto de arrastre. | MEDIA | Publicar primero el CORE y la estructura Ligera de §158.3, y pilotar ahí antes que en ningún otro sitio. |

Responde la pregunta 21 del brief: **antes del piloto debe simplificarse** (a) el volumen mediante la división CORE / ANNEXES / TEMPLATES, (b) las taxonomías de estado, (c) los artefactos de continuidad de seis a dos más un procedimiento, (d) las leyendas de las cuatro matrices operativas, y (e) los planes de adaptación de Finance OS y PrimeOps.

Responde la pregunta 22 del brief: **los candidatos a convertirse en plantillas o módulos digitales**, por orden de retorno, son: (1) el `PROJECT_INDEX` —es un estado, no un documento, y mantenerlo a mano garantiza que se desactualice—; (2) los registros DEC, ADR, RISK, DEBT, CHANGE, GATE, INCIDENT, que son tablas con estados y no prosa; (3) el `AI_AUTONOMY_REGISTER` propuesto, que debe consultarse antes de cada acción de agente y por tanto necesita ser legible por máquina; (4) los checklists de gate, que son formularios; (5) la `TRACEABILITY_MATRIX`, que solo es sostenible si se deriva de identificadores en tests y commits. El `D8-lite` y las decisiones narrativas deben seguir siendo documentos: su valor está en la prosa, no en los campos.

---

## Cierre — dónde está el desequilibrio

Si hubiera que resumir esta evaluación en una frase: **MB-PDS está sobrearquitecturado donde el precedente es abundante y subarquitecturado donde es nuevo.**

Las áreas con mayor tradición metodológica —artefactos, gates, taxonomías de estado, planes de adopción— recibieron más estructura de la que este contexto puede sostener. El área sin precedente —el gobierno de agentes de IA con autonomía real sobre sistemas de producción— recibió una taxonomía excelente (A0–A4) y ningún mecanismo de registro, auditoría o verificación que la haga exigible.

La corrección más eficiente no es reescribir: es mover peso de una a otra. Recortar veinte páginas de artefactos y taxonomías, y añadir tres de gobierno de agentes. El documento resultante sería más corto, más ejecutable, y controlaría mejor el riesgo que efectivamente corre Main Brain.
