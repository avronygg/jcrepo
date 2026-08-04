---
document_id: MB-PDS-BENCHMARK-MAESTRO
title: Benchmark — MB-PDS v0.3 frente al Documento maestro de Main Brain
version: 1.0
status: REVIEW_OUTPUT
modo: FULL_JC — máxima exhaustividad, sin postura confirmatoria
comparados:
  - MB-PDS_Proposed_v0.3.md (28.363 palabras; 36.896 con anexos K y L en el documento único)
  - mainbraindocumentomaestro.md (13.915 palabras, generado 04-08-2026)
reviewer: Claude (claude-opus-5)
date: 2026-08-04
---

# Benchmark — MB-PDS v0.3 frente al Documento maestro de Main Brain

## 0. Advertencia de método

Este documento **no** compara dos versiones de lo mismo. Compara una metodología de proceso con un estándar técnico de producto. Buena parte de lo que uno tiene y el otro no es correcto que sea así.

Lo que sí es comparable, y donde este benchmark se concentra, es:

- **Dónde se contradicen** — y la jerarquía documental de MB-PDS §2.2 ya dice quién gana.
- **Dónde uno es más fuerte que el otro en el mismo terreno.**
- **Dónde el maestro se contradice consigo mismo** — porque MB-PDS lo obliga a exponerlo, no a callarlo.
- **Qué implica todo esto para las decisiones ya aprobadas y para el piloto.**

Distingo en todo momento hallazgo, evidencia, inferencia, recomendación y decisión requerida.

**Limitación declarada.** Sigo sin LIP-001 ni Digital Brains. El documento maestro es el estándar del **producto Main Brain**, no las reglas globales de la agencia ni la fuente conceptual. Ninguna afirmación de aquí se extiende a esos documentos.

---

## 1. Resumen ejecutivo

**Los dos documentos son complementarios en su mayor parte y se necesitan mutuamente.** MB-PDS aporta el gobierno que al maestro le falta —perfiles, gates, evidencia, riesgo, deuda, continuidad, cierre—. El maestro aporta la concreción que a MB-PDS le falta —stack, seguridad aplicada, cumplimiento legal chileno, diseño, trabajo en equipo sobre el repositorio—.

Pero hay cuatro problemas que no son de complementariedad, y uno de ellos es grave.

**El más grave: MB-PDS contradice a un documento que lo supera en jerarquía, en el punto más sensible de todos.** El maestro establece como regla no negociable que nada se ejecuta sin visto bueno, avanzando de a un paso. MB-PDS concede a los agentes autonomía A2 y A3 para ejecutar sin aprobación por paso. Según §2.2 de la propia MB-PDS, las reglas de Main Brain están en el rango 4 y MB-PDS en el 5: **el maestro gana y A2/A3 tal como están escritos son inaplicables en este contexto.**

**El segundo: el perfil Ligero puede ser inaplicable dentro de Main Brain.** Toda herramienta del maestro toca multi-tenant, datos personales, secretos y producción. Los elevadores automáticos de MB-PDS §5.6 hacen que cualquiera de esos cuatro impida el perfil Ligero. Inferencia: es posible que no exista un proyecto real de Main Brain que califique como Ligero, y el piloto planificado depende de encontrar uno.

**El tercero: MB-PDS es más débil que el maestro en privacidad y no tiene nada sobre diseño.** El bloque de Ley 21.719 del maestro es sustancialmente más completo que el Anexo C.10 de MB-PDS. Y MB-PDS no tiene una sola línea sobre sistema de diseño, coherencia de marca o verificación visual, que en el maestro ocupa una parte entera con checklist de entrega.

**El cuarto no es sobre MB-PDS: el documento maestro se contradice consigo mismo en su decisión arquitectónica central.** `CLAUDE.base.md` está escrito para un mundo de un repositorio por módulo con `standards` como submódulo de git; la decisión 004 y la estructura real del proyecto son un monorepo. Las rutas de importación difieren entre partes del mismo documento. Esto no lo detectó nadie porque nadie estaba mirando con esta lente.

**Dictamen del benchmark:** `COMPLEMENTARIOS CON CONFLICTOS MATERIALES`. Requieren reconciliación antes de que MB-PDS pueda declararse obligatoria sobre trabajo de Main Brain. Nueve decisiones ya aprobadas quedan afectadas, dos de ellas en conflicto material.

---

## 2. Qué es cada documento

| | MB-PDS v0.3 | Documento maestro |
|---|---|---|
| **Naturaleza** | Metodología de proceso | Estándar técnico y operativo de un producto |
| **Pregunta que responde** | Cómo se decide, aprueba, valida y gobierna | Con qué se construye y cómo se ve |
| **Alcance** | Toda la agencia, todo tipo de desarrollo | La plataforma Main Brain |
| **Tecnología** | Agnóstica por diseño | TypeScript, Next.js, Supabase, Vercel, GitHub |
| **Extensión** | 28.363 palabras — 36.896 con el kit y el registro de decisiones | 13.915 palabras |
| **Audiencia declarada** | No la declara | "El equipo no son desarrolladores profesionales" — dicho tres veces |
| **Estado** | `REVIEW_CANDIDATE`, sin uso real | En uso, con 12 decisiones tomadas |
| **Rango en la jerarquía §2.2** | 5 — MB-PDS vigente | 4 — reglas globales de Main Brain, si se le reconoce ese carácter |

**La relación correcta.** El maestro debería ser una **especialización sectorial** de MB-PDS en el sentido del Anexo H: adapta el estándar a un dominio sin crear una metodología paralela. Hoy no lo es, porque se escribió antes y de forma independiente. Convertirlo en eso es trabajo de reconciliación, no de reescritura.

---

## 3. Hallazgos críticos

### B-C01 — La autonomía de agentes de MB-PDS contradice la regla no negociable del maestro, y pierde

**HALLAZGO.** MB-PDS concede autonomía ejecutiva a agentes sin aprobación por paso. El maestro prohíbe exactamente eso, como regla explícitamente situada por encima de cualquier prisa. La jerarquía de MB-PDS resuelve el conflicto en su contra.

**EVIDENCIA.**

Del maestro, §0b de `CLAUDE.base.md`, calificada como *obligatoria* y aplicable "en todos los módulos y en el admin":

> "**Una cosa a la vez, con aprobación.** Avanzar paso a paso y confirmar antes de seguir. Nada se ejecuta sin el visto bueno del equipo."
> "Esta regla aplica en todos los módulos y en el admin, y **está por encima de cualquier prisa por avanzar**."

La misma regla aparece cuatro veces más en el documento: en la Guía del equipo, en las reglas que no cambian del README, en el molde de historias como "**Regla de aprobación (no negociable)**", y en el `CLAUDE.md` raíz. En historias es aún más estricta: "el desarrollo avanza **una historia a la vez**, y cada una empieza solo cuando se aprueba".

De MB-PDS §9.1:

> **A2 — Ejecución reversible controlada.** "Crear archivos nuevos, editar ramas o entornos no productivos, ejecutar pruebas, refactorizar dentro de alcance, aplicar cambios reversibles."
> **A3 — Ejecución operativa autorizada.** "Merges bajo reglas, despliegues a development o staging, migraciones no destructivas probadas, generación de releases candidatos."

Ninguno de los dos exige aprobación por acción. A3 exige "autoridad concedida" una vez, no visto bueno cada vez.

De MB-PDS §2.2, jerarquía de autoridad: rango 4 "Reglas globales de arquitectura y gobernanza de Main Brain", rango 5 "MB-PDS vigente".

**INFERENCIA.** Si el documento maestro tiene el carácter de regla global de Main Brain —y su lenguaje lo pretende: "fuente de verdad única", "no negociable", "obligatoria"— entonces prevalece sobre MB-PDS. Los niveles A2 y A3, tal como están redactados, no son ejercitables dentro de Main Brain. En la práctica todo trabajo con agentes en Main Brain opera en A1, con aprobación por paso.

Esto no es un detalle de redacción: **es el mecanismo central del bloque de gobierno de agentes de MB-PDS, y quedaría inerte en el único contexto donde iba a aplicarse.**

Hay además una asimetría no resuelta: el maestro exige aprobación por paso pero **no** distingue por ambiente ni por reversibilidad. Un agente que crea un archivo nuevo en una rama local y uno que ejecuta una migración en producción caen bajo la misma regla. MB-PDS sí distingue, y esa distinción es valiosa.

**RECOMENDACIÓN.** No suprimir A0–A4 ni ignorar la regla del maestro. Reconciliarlas declarando explícitamente cómo conviven:

1. **A1 es el nivel por defecto en Main Brain.** Se declara en el documento y se registra en el `AI_AUTONOMY_REGISTER` de cada proyecto.
2. **A2 y A3 requieren concesión explícita y acotada**, aprobada por el responsable del módulo, con acciones enumeradas. Es decir: la aprobación no desaparece, se otorga por clase de acción en lugar de por instancia. Eso satisface la intención del maestro —nada ocurre sin que alguien lo haya autorizado— sin obligar a aprobar cada `git add`.
3. Que el maestro incorpore la distinción por ambiente y reversibilidad de MB-PDS §9.2. Aprobar por paso un refactor en rama local y una migración en producción con el mismo listón es desproporcionado en un sentido y peligroso en el otro.

**DECISIÓN REQUERIDA.** JC. Es un cambio de límite de autonomía y afecta a DEC-034, DEC-035 y DEC-127. Y requiere además decidir formalmente si el documento maestro tiene rango 4 (ver B-C02).

---

### B-C02 — No está declarado qué rango ocupa el documento maestro, y de eso depende todo lo demás

**HALLAZGO.** MB-PDS §2.2 distingue "reglas globales de Main Brain" (rango 4) de "documentación aprobada del proyecto" (rango 7). El documento maestro podría ser cualquiera de las dos, y la respuesta cambia quién gana en cada conflicto de este benchmark.

**EVIDENCIA.**
- El maestro se autodescribe como "la **fuente de verdad única** con las reglas que TODA herramienta comparte" y "el reglamento que todas obedecen" (Parte 4, encabezado).
- Pero también se describe como el estándar de **una plataforma concreta**: "Main Brain — Plataforma de marketing modular" (Parte 1).
- MB-PDS §2.1 lista entre sus fuentes "Reglas globales Main Brain — Jerarquía, seguridad, consistencia, control y modularidad · Transversal", sin identificar qué documento las contiene.

**INFERENCIA.** El documento maestro parece ser dos cosas a la vez: reglas globales de la agencia en lo que respecta a comunicación con el equipo, seguridad y protección de datos; y estándar de un producto concreto en lo que respecta a stack, subdominios y hub. La jerarquía no admite esa ambigüedad: un mismo documento no puede estar simultáneamente en el rango 4 y en el 7.

**RECOMENDACIÓN.** Separar el maestro en dos, o declarar por secciones cuál es cuál:

- **Rango 4 — reglas globales**, aplicables a todo desarrollo de la agencia: §0b comunicación con el equipo, §0c trabajo sobre el repositorio, §4 seguridad, §5 protección de datos, §12 diseño.
- **Rango 7 — documentación del proyecto Main Brain**: stack concreto, subdominios, arquitectura del hub, sistema de diseño rosa, decisiones 001 a 012.

Sin esa separación, cada conflicto entre MB-PDS y el maestro se resolverá caso a caso y por conveniencia, que es exactamente lo que la jerarquía existe para evitar.

**DECISIÓN REQUERIDA.** JC. Es la decisión que ordena todas las demás de este benchmark.

---

### B-C03 — El perfil Ligero probablemente no existe dentro de Main Brain, y el piloto depende de él

**HALLAZGO.** Los elevadores automáticos de MB-PDS excluyen del perfil Ligero todo lo que el maestro define como estándar de cualquier herramienta.

**EVIDENCIA.**

MB-PDS §5.6 — una iniciativa **no puede ser Ligera** si incluye, entre otros: producción con datos reales sensibles · permisos multiempresa · secretos · acciones irreversibles.

El maestro, como estándar de **toda** herramienta:
- "Multi-tenant con RLS: toda tabla lleva `tenant_id` y una política RLS que filtra por cliente" (§3) → permisos multiempresa.
- "**Cifrado en reposo** de las columnas con datos personales" (§5) → datos sensibles.
- "Variables mínimas comunes: `SUPABASE_SERVICE_KEY`…" y "Secretos: nunca en el código" (§1.3, §4) → secretos.
- Despliegue automático a producción en cada push a la rama principal (§10) → producción con datos reales.

**INFERENCIA.** Cualquier herramienta de Main Brain construida según su propio estándar dispara al menos tres de los diez elevadores. Por tanto ninguna es Ligera; todas serían Estándar como mínimo y probablemente Profundas por datos personales.

Esto tiene dos consecuencias que conviene no suavizar:

1. **El plan de piloto está en riesgo.** DEC-131 y la declaración de inicio exigen un piloto Ligero primero, precisamente para calibrar volumen sin exponer nada crítico. Si dentro de Main Brain no hay proyectos Ligeros, hay que buscarlo fuera —trabajo interno de la agencia sin datos de clientes— o el primer piloto será Estándar, con el coste de error que eso implica.

2. **O el perfil Ligero está mal calibrado.** Si en la práctica todo el trabajo real de la agencia es Estándar o Profundo, un perfil que nunca se usa no es proporcionalidad: es una sección muerta que da falsa sensación de flexibilidad.

No sé cuál de las dos es. Es exactamente lo que el piloto debía averiguar, y ahora sabemos que el piloto no puede averiguarlo con un proyecto de Main Brain.

**RECOMENDACIÓN.**
1. Buscar el proyecto piloto Ligero **fuera del producto Main Brain**: una herramienta interna de la agencia, una automatización sin datos de clientes, un ajuste sobre algo existente.
2. Si no existe ninguno, aceptarlo como hallazgo y **pilotar en Estándar**, reconociendo que el coste del error sube y ajustando la duración esperada.
3. Revisar si el elevador "secretos" está bien formulado. Prácticamente todo software real usa secretos; si el elevador se dispara siempre, no discrimina nada. Probablemente debería ser "creación o rotación de secretos de producción", que es lo que la lista irreducible de §8.4.3 ya dice.

**DECISIÓN REQUERIDA.** JC. Afecta a la declaración de inicio de piloto ya firmada en su parte de congelamiento.

---

### B-C04 — El documento maestro se contradice consigo mismo sobre su decisión arquitectónica central

**HALLAZGO.** `CLAUDE.base.md` está escrito para una arquitectura de un repositorio por módulo con `standards` como submódulo de git. La decisión 004 y la estructura real del proyecto son un monorepo. Ambas cosas coexisten en el mismo documento, y las rutas de importación difieren entre sus partes.

**EVIDENCIA.**

Un repositorio por módulo:
- §1.4: "**Cada módulo vive en su propio repositorio de GitHub** y se despliega como su **propio proyecto en Vercel**."
- §2, tabla de stack: "Repositorio | GitHub, **un repo por módulo**."
- §10: "Cada módulo en su **propio repo de GitHub**."
- Encabezado de Parte 4: "Vive en su propio repo de GitHub (`standards`), que cada módulo incluye como **submódulo de git** en `./standards/`."
- §2, tabla: "Estándar compartido | Repo `standards` como **submódulo de git**."

Monorepo:
- Parte 9, decisión **004**: "**Monorepo único** con despliegues independientes por aplicación."
- Parte 10: "## Main Brain — **Monorepo**", con estructura `docs/ packages/ apps/ .claude/`.
- Parte 1: "Repositorio: `github.com/mainbrain-cl/main-brain`" — uno solo.

Rutas de importación divergentes **dentro del mismo documento**:
- Parte 6, molde de herramienta: `@../../docs/01-estandar/CLAUDE.base.md`
- Parte 8, hub central: `@standards/CLAUDE.base.md`
- Parte 10, raíz: `@docs/01-estandar/CLAUDE.base.md`

**INFERENCIA.** `CLAUDE.base.md` se escribió antes de la decisión 004 y no se actualizó cuando el proyecto adoptó el monorepo. El mecanismo de submódulo que describe no existe en un monorepo, y el `CLAUDE.md` del hub apunta a una ruta que probablemente no resuelve.

Consecuencia práctica: **si alguien sigue literalmente el encabezado de la Parte 4, creará un repositorio `standards` separado y un submódulo que el resto del proyecto no usa.** Y un agente que lea el `CLAUDE.md` del hub intentará importar desde `@standards/` y fallará.

Esto es exactamente lo que MB-PDS §2.3 obliga a hacer: identificar la contradicción, exponerla, decir qué regla prevalece, explicar el impacto, proponer resolución y registrar la decisión. Nadie lo hizo porque no había una lente que lo buscara.

**RECOMENDACIÓN.**
1. Actualizar `CLAUDE.base.md` §1.4, §2 y §10 para reflejar el monorepo: un repositorio, `apps/<herramienta>/` por módulo, proyecto de Vercel por aplicación con carpeta raíz declarada.
2. Eliminar el mecanismo de submódulo del encabezado de la Parte 4 y sustituirlo por la importación relativa que el monorepo ya usa.
3. Unificar las tres rutas de importación en una.
4. Registrar la corrección como decisión, o como nota bajo la 004, para que quede constancia de que la base estaba desalineada.

**DECISIÓN REQUERIDA.** Responsable del estándar de Main Brain. No requiere MB-PDS.

---

### B-C05 — MB-PDS es más débil que el maestro en protección de datos personales

**HALLAZGO.** El Anexo C.10 de MB-PDS trata la privacidad en principios generales. El maestro tiene un régimen concreto, con marco legal identificado, fecha de entrada en vigencia y controles verificables. En un choque, MB-PDS aporta menos.

**EVIDENCIA.**

El maestro, §5, cubre: marco legal nominal (Ley 21.719, plena vigencia 1 de diciembre de 2026, alineada con GDPR) · privacidad desde el diseño con cuatro preguntas por dato · definición operativa de dato personal y sensible · **cifrado en reposo** · los cinco derechos del titular (acceso, rectificación, supresión, portabilidad, oposición) · solicitudes del titular propagadas **por evento entre módulos** · registro de consentimiento con versión de política y revocación · **RAT** por módulo · retención y borrado automático · **suspensión por impago** con archivo y plazo máximo · notificación de brechas · **DPA** con Supabase y Vercel como encargados · transferencia internacional · decisiones automatizadas e IA con revisión humana · criterio de **DPO y DPIA** por volumen y tipo.

MB-PDS Anexo C.10 cubre: minimización, propósito, transparencia, acceso limitado, retención controlada, seguridad, derechos aplicables, datos sensibles con controles reforzados, exportación, analítica, y un Gate de Privacidad con condición de activación.

**INFERENCIA.** MB-PDS no contradice al maestro aquí: simplemente dice menos. Falta en MB-PDS: derechos del titular enumerados, RAT, consentimiento, notificación de brechas, DPA con encargados, transferencia internacional, y criterio DPO/DPIA. El **cifrado en reposo** solo entró en MB-PDS v0.2 como corrección de la revisión externa; el maestro ya lo tenía.

Hay un detalle notable: la propagación de solicitudes del titular **por evento entre módulos** es una solución de arquitectura al cumplimiento legal que MB-PDS no contempla en ninguna parte, y es elegante. Es el tipo de aprendizaje que §13.6 dice que debe volver a Digital Brains.

**RECOMENDACIÓN.** Ampliar el Anexo C.10 de MB-PDS incorporando, sin copiar el marco chileno —que es específico y pertenece al maestro—: derechos del titular como capacidad exigible, registro de actividades de tratamiento, gestión de consentimiento, notificación de brechas con plazo, acuerdos con encargados, transferencia internacional, y criterio de evaluación de impacto. Y añadir al checklist de G3.a la pregunta de si las solicitudes del titular pueden cumplirse cuando el dato vive en más de un componente.

**DECISIÓN REQUERIDA.** Mantenedor documental. No altera controles, los amplía.

---

### B-C06 — MB-PDS no tiene absolutamente nada sobre diseño

**HALLAZGO.** La coherencia visual y de marca es un activo gobernado en el maestro, con jerarquía, tokens, anti-patrones, verificación en CI y checklist de entrega. En MB-PDS no existe como dimensión.

**EVIDENCIA.**

El maestro dedica la Parte 5 completa a `DESIGN.md`, con: jerarquía de lectura (`standards/DESIGN.md` manda siempre; las desviaciones se documentan aparte y necesitan razón funcional, "si la razón es estética, no es una desviación, es una inconsistencia") · tokens como única fuente de valores, con regla de revisión de código ("si aparece un `#`, un `rgb(` o un número suelto de píxeles… está mal") · norte creativo · lista explícita de anti-patrones · **checklist de 20 ítems de verificación antes de entregar**, incluida auditoría móvil y detección automática de anti-patrones en CI.

MB-PDS: §7.4 pide "experiencia suficiente" en G5. El Anexo D.7 fija WCAG 2.2 como referencia de accesibilidad. Nada más. Ni sistema de diseño, ni tokens, ni coherencia de marca, ni verificación visual.

**INFERENCIA.** Para una agencia de marketing cuyo producto es una plataforma modular donde "cambia la función, no la marca", la coherencia visual no es un detalle de acabado: es un requisito de producto. MB-PDS pretende ser la base obligatoria de todo desarrollo y no tiene ningún control sobre la dimensión que más se ve.

Además, el checklist de entrega del maestro es **más exigente y más verificable** que el criterio de G5 de MB-PDS. Un gate que dice "experiencia suficiente" no puede fallar; uno con veinte casillas comprobables sí.

**RECOMENDACIÓN.** Incorporar a MB-PDS un anexo de **coherencia de diseño** que no defina la marca —eso pertenece al maestro— pero sí exija: que exista un sistema de diseño declarado como fuente única; que las desviaciones se documenten con razón funcional; que la verificación visual sea parte del criterio de G5 cuando el producto tenga interfaz; y que los tokens no se dupliquen en el código. Es gobierno sobre el diseño, no diseño.

**DECISIÓN REQUERIDA.** JC, porque añade una dimensión al modelo de calidad y toca G5.

---

## 4. Comparación por categorías

Leyenda: **MB** = MB-PDS lo cubre mejor · **DM** = el documento maestro lo cubre mejor · **=** equivalente · **∅** ninguno lo cubre.

| # | Categoría | MB-PDS v0.3 | Documento maestro | Veredicto |
|---|---|---|---|---|
| 1 | Propósito y alcance | Metodología transversal, todo tipo de desarrollo | Estándar de un producto concreto | Complementarios |
| 2 | Jerarquía documental | 10 rangos definidos | Se declara "fuente de verdad única" sin situarse en una jerarquía | **MB** |
| 3 | Ciclo de vida | F0–F7 con criterios de entrada y salida | 5 pasos: preparación, plan, historias, desarrollo, despliegue | **MB** en cobertura; **DM** en usabilidad |
| 4 | Control formal | 10 gates, 3 bloqueantes, con evidencia | "Nada sin aprobación" + 3 comandos guiados | **MB** en rigor; **DM** en ejecutabilidad |
| 5 | Perfiles y proporcionalidad | 3 perfiles, 12 dimensiones, elevadores | Un solo nivel de rigor para todo | **MB**, con la reserva de B-C03 |
| 6 | Autonomía de agentes | A0–A4 por proyecto y ambiente, con registro | Aprobación por paso, sin gradación | **Contradicción** — ver B-C01 |
| 7 | Comunicación con el equipo | No la trata | Regla obligatoria y repetida cinco veces | **DM** |
| 8 | Audiencia declarada | No la declara | "No son desarrolladores profesionales" | **DM** |
| 9 | Arquitectura modular | Independencia lógica obligatoria, separación física condicional con umbral | Módulo autónomo con esquema propio desde el día uno | **Tensión** — ver §5 |
| 10 | Contrato entre módulos | Tipos de contrato, contenido mínimo, versionado, pruebas | `/health`, `/meta`, `/api/v1`, eventos, JWT | **MB** en gobierno; **DM** en concreción |
| 11 | Datos y multi-tenancy | Propiedad, fuente de verdad, clasificación, duplicación controlada | `tenant_id` en toda tabla, RLS, campos base, borrado lógico, sin FK entre módulos | **=**, en planos distintos |
| 12 | Seguridad | Principios, denegar por defecto, mínimo privilegio, threat model STRIDE | OWASP Top 10, headers, rate limiting, tokens de vida corta, escaneo en CI | **DM** en aplicación; **MB** en método |
| 13 | Privacidad y cumplimiento | Principios generales, gate condicional | Ley 21.719 completa con 15 controles | **DM** — ver B-C05 |
| 14 | Calidad y pruebas | Matriz por perfil, 15 tipos, Definition of Evidence | Unit, integración, e2e, carga con k6, umbrales por módulo | **MB** en proporcionalidad; **DM** en herramienta |
| 15 | Diseño y marca | Nada | Sistema completo, tokens, anti-patrones, checklist de 20 ítems | **DM** — ver B-C06 |
| 16 | Observabilidad | Señales por perfil, SLI/SLO, alertas accionables | Logs JSON, `request_id`, OpenTelemetry, Sentry, métricas estándar | **=** |
| 17 | Despliegue y CI/CD | Estrategias, feature flags, protección de producción | GitHub Actions + Vercel, preview por rama, deploy reversible | **DM** en concreción |
| 18 | Continuidad y recuperación | RPO/RTO, backup con restauración probada, rollback ensayado | Backups automáticos con prueba de restauración | **MB** |
| 19 | Riesgo, deuda e incidentes | Registros completos, SEV 1-4, postmortem | No los trata | **MB** |
| 20 | Gestión de cambio y alcance | Baseline, Change Request, causa raíz, congelamiento | No la trata | **MB** |
| 21 | Continuidad de sesión y handoff | Project Index, D8-lite, handoff, brief de agente | No la trata | **MB** |
| 22 | Trabajo en equipo sobre el repositorio | No lo trata | Zonas, ramas, choques, hábito diario, instrucciones a la IA | **DM** |
| 23 | Registro de decisiones | DEC y ADR con ~15 campos, estados, sustitución | `NNN-titulo.md` con 4 preguntas, 12 decisiones tomadas | **DM** en uso real; **MB** en trazabilidad |
| 24 | Historias y unidades de trabajo | Vertical slices, Definition of Ready/Done | HU con 10 campos, prioridad núcleo/usable/extra | **Convergen** — ver §7 |
| 25 | Cierre, archivo y retiro | F7E, informe de cierre, retiro con consumidores | No los trata | **MB** |
| 26 | Comercial y ciclo de cliente | Anexo I: contrato, aceptación, IP, traspaso | Impago, precios en base del hub, activación por evento | **Complementarios** |
| 27 | Supply chain y licencias | Inventario, vulnerabilidades, licencias, SBOM | Escaneo de dependencias en CI, sin licencias | **MB** |
| 28 | Documentación del módulo | Manifest de 27 secciones + lite de 8 | README con 5 preguntas | **DM** en proporción; **MB** en cobertura |
| 29 | Onboarding | §16, qué leer y en qué orden | "Por dónde empezar", tres documentos | **=** |
| 30 | Obligatoriedad y verificación | 3 gates bloqueantes, Revisor de Gate, no sancionar | "Nada se desarrolla sin aprobación" | **MB** en mecanismo |

---

## 5. La tensión arquitectónica, en detalle

Merece tratamiento aparte porque no es una contradicción limpia.

**MB-PDS Anexo A.4** exige para separar físicamente un módulo: al menos dos criterios de una lista de doce, evidencia **observada y no proyectada** de al menos uno, y un ADR con la alternativa "mantener integrado" evaluada. Y §7.4 lo convierte en bloqueante automático de G2: "se exige separación física sin dos criterios de extracción y evidencia observada de al menos uno".

**El maestro** establece la separación como punto de partida: esquema de Postgres propio por módulo, proyecto de Vercel propio, prohibición de claves foráneas entre módulos, comunicación solo por API o eventos.

**Por qué no es una contradicción simple.** El maestro no separa por moda: lo justifica con un argumento explícito —"es la 'pared' lógica que permite, el día de mañana, exportar ese esquema y mudarlo a su propia base"— y con un modelo de negocio real: cada cliente activa las herramientas que necesita, luego cada herramienta debe poder existir sin las demás. Eso es "uso por varias aplicaciones" y "ciclo comercial propio", dos de los doce criterios de A.4. La decisión está tomada y registrada (001, 004, 005).

**Dónde sí hay problema.** MB-PDS exige **evidencia observada, no proyectada**, y aquí la evidencia es proyectada: el modelo comercial existe, los clientes que lo justifican todavía no. Aplicado literalmente, G2 bloquearía cada herramienta nueva de Main Brain.

**INFERENCIA.** El umbral de A.4 —que yo mismo propuse en la revisión de v0.1— está calibrado para evitar microservicios prematuros en proyectos internos, y es demasiado estricto para un producto cuyo modelo de negocio **es** la modularidad comercial.

**RECOMENDACIÓN.** Añadir a A.4 una vía de excepción por decisión de producto: cuando la separación esté respaldada por una decisión estratégica registrada que defina el modelo comercial, esa decisión sustituye a la evidencia observada, y la revisión se traslada a verificar que la separación se implementó bien —contratos, sin FK cruzadas, degradación— en lugar de si debía hacerse. Es una decisión de negocio ya tomada; el gate no debe reabrirla en cada herramienta.

---

## 6. Lo que MB-PDS aporta y el maestro no tiene

Enumerado sin adorno, porque es el argumento real para que MB-PDS exista sobre Main Brain:

| Aporte | Por qué importa aquí |
|---|---|
| **Perfiles y proporcionalidad** | El maestro aplica el mismo rigor a una landing y a un módulo de pagos |
| **Gates con evidencia** | "Nada sin aprobación" no dice qué hay que demostrar para aprobar |
| **Definition of Evidence** | El maestro no define qué cuenta como prueba de que algo funciona |
| **Gestión de riesgo** | No existe registro de riesgos, propietario ni riesgo residual aceptado |
| **Gestión de deuda** | No existe. Toda deuda es invisible por defecto |
| **Gestión de cambio de alcance** | No existe baseline ni Change Request; el alcance puede crecer sin rastro |
| **Incidentes** | No hay severidad, respuesta ni postmortem |
| **Continuidad de sesión** | No hay D8-lite ni handoff; retomar depende de la memoria |
| **RPO, RTO y ensayo de rollback** | Hay backups; no hay objetivos de recuperación ni prueba de reversión |
| **Reconciliación** | No existe, y es crítica en cualquier módulo con dinero |
| **Licencias de dependencias** | Se escanean vulnerabilidades, no licencias — y el producto se comercializa |
| **Cierre y retiro** | No hay procedimiento para retirar una herramienta |
| **Segregación de responsabilidades** | No existe; quien construye puede aprobar |
| **Trazabilidad de acciones de agentes** | No hay registro de qué hizo un agente ni con qué autonomía |
| **Cartera multiproyecto** | No hay vista transversal de qué está bloqueado y por qué |

**Inferencia.** Estos quince huecos son la justificación real de MB-PDS. Ninguno es teórico: todos aparecen el día que una herramienta falle, crezca de alcance o haya que retirarla.

---

## 7. Convergencias que conviene no romper

Donde ya coinciden, la reconciliación es gratis. Conviene identificarlas para no reescribir lo que funciona.

| Concepto | MB-PDS | Maestro | Estado |
|---|---|---|---|
| Prioridad núcleo / usable / extra | §12.3 | Niveles de prioridad de historias | **Idénticos** |
| Módulos se hablan solo por contrato | §4.8, A.7 | Principio 2 de §0 | Idénticos |
| Nunca leer la base de datos de otro módulo | §4.8 | §0 principio 2, §3 | Idénticos |
| Secretos fuera del código y del repositorio | C.6 | §4 | Idénticos |
| Backup solo existe si se puede restaurar | E.6 | §4 | Idénticos |
| Datos productivos nunca en pruebas | C.7 | §2b | Idénticos, y el maestro añade el motivo legal |
| Migraciones versionadas, nada manual en producción | B.6, E.7 | §3, §10 | Idénticos |
| Degradación ante fallo de dependencia | A.8 | Molde de historia, campo Dependencias | Convergentes |
| Decisión registra qué se descartó | P5 | Formato de decisión | Convergentes |
| Criterios de aceptación verificables | §6.5 F2 | Formato "dado / cuando / entonces" | El maestro es **más concreto** |

**Observación.** La coincidencia en "núcleo / usable / extra" y en la anatomía de las historias sugiere que MB-PDS bebió de este material o de su fuente común. Eso es bueno: significa que la reconciliación es de bordes, no de fondo.

**Y una lección de proporcionalidad.** El molde de historia del maestro tiene diez campos y cubre casi toda la Definition of Ready de MB-PDS §6.5, incluidos dos que MB-PDS no pide: qué pasa si el módulo del que depende no está, y si la historia toca datos personales. Es más corto y exige más. Merece considerarse como sustituto del formato de MB-PDS, no como complemento.

---

## 8. Impacto sobre las decisiones aprobadas

| Decisión | Impacto |
|---|---|
| **DEC-034, DEC-035** — niveles A0–A4 y su no herencia | **Conflicto material.** Inaplicables en Main Brain mientras rija la regla de aprobación por paso. Requieren la reconciliación de B-C01 |
| **DEC-127** — autonomía como dimensión de perfil | Se mantiene, pero pierde efecto práctico si todo opera en A1 |
| **DEC-131, declaración de piloto** — piloto Ligero primero | **En riesgo.** Puede no existir un proyecto Ligero en Main Brain. Ver B-C03 |
| **DEC-008** — separación física condicional | **Tensión.** El umbral de A.4 bloquearía la arquitectura estándar de Main Brain. Ver §5 |
| **DEC-101** — privacidad por minimización y propósito | Insuficiente frente al maestro. Ampliar según B-C05 |
| **DEC-135** — WCAG 2.2 como referencia de accesibilidad | Compatible, pero MB-PDS carece del resto del gobierno de diseño. Ver B-C06 |
| **DEC-148** — transversalidad del alcance | Se confirma: el maestro cubre solo desarrollo con sistema, luego el Anexo J sigue siendo necesario para lo demás |
| **DEC-129** — licencias en módulos distribuibles | Se refuerza: el maestro escanea vulnerabilidades pero no licencias, y el producto se comercializa |

---

## 9. Riesgos de la reconciliación

| Riesgo | Por qué |
|---|---|
| **Que MB-PDS se aplique encima sin reconciliar** | Los equipos recibirían dos reglas contradictorias sobre autonomía de agentes y sobre separación física, y resolverían por conveniencia |
| **Que MB-PDS se perciba como capa burocrática sobre algo que ya funciona** | El maestro está en uso, con 12 decisiones tomadas y comandos guiados. MB-PDS no se ha usado nunca. La carga de la prueba la tiene MB-PDS, no al revés |
| **Que la densidad de MB-PDS lo haga inaplicable por su audiencia** | El maestro declara tres veces que el equipo no son desarrolladores profesionales y escribe en consecuencia. MB-PDS tiene 28.363 palabras solo de núcleo y anexos —36.896 con el kit y el registro— frente a las 13.915 del maestro |
| **Que la reconciliación duplique contenido** | Seguridad, datos y despliegue están en ambos. Sin regla de precedencia por materia, divergirán |
| **Que el maestro quede congelado por ser rango 4** | Si se le reconoce ese rango sin definir cómo se cambia, se vuelve intocable — y hoy tiene una contradicción interna sin resolver (B-C04) |

**El tercero es el que más me preocupa**, y conecta con §16.4 de MB-PDS. La revisión por dos personas ya no es una buena práctica: con este documento delante, es la única forma de saber si MB-PDS es legible por quienes deben aplicarlo. El maestro demuestra que el equipo **sí** puede seguir un estándar exigente cuando está escrito para ellos.

---

## 10. Recomendaciones

**Antes de declarar MB-PDS obligatoria sobre trabajo de Main Brain**, en este orden:

1. **Decidir el rango del documento maestro** (B-C02). Sin esto, ninguna otra reconciliación es estable.
2. **Reconciliar autonomía de agentes** (B-C01). Es el conflicto de mayor consecuencia y el más fácil de resolver mal por omisión.
3. **Resolver la contradicción interna del maestro** sobre monorepo y rutas de importación (B-C04). No requiere MB-PDS y es corrección pura.
4. **Decidir dónde se pilota el perfil Ligero** (B-C03), o aceptar pilotar en Estándar.
5. **Añadir la vía de excepción por decisión de producto** al umbral de separación física (§5).

**Recomendado, no bloqueante:**

6. Ampliar el Anexo C.10 de MB-PDS con lo que el maestro ya exige en privacidad (B-C05).
7. Añadir a MB-PDS un anexo de gobierno del diseño (B-C06).
8. Incorporar a MB-PDS el bloque de trabajo en equipo sobre el repositorio del maestro §0c, que MB-PDS no trata en absoluto.
9. Evaluar sustituir el formato de historia de MB-PDS por el del maestro, que es más corto y más completo (§7).
10. Registrar como aprendizaje para Digital Brains la propagación de solicitudes del titular por evento entre módulos (B-C05).

---

## 11. Dictamen

### `COMPLEMENTARIOS CON CONFLICTOS MATERIALES`

Los dos documentos operan en planos distintos y se necesitan. MB-PDS aporta quince capacidades de gobierno que el maestro no tiene y que se echarán de menos el primer día que algo falle. El maestro aporta la concreción, el cumplimiento legal y la coherencia visual que MB-PDS no tiene, y además está escrito para la audiencia real.

**No son sustituibles entre sí y no compiten.** Pero tampoco pueden convivir tal como están: hay una contradicción de primer orden sobre autonomía de agentes que la propia jerarquía de MB-PDS resuelve en su contra, una tensión arquitectónica que bloquearía el trabajo estándar de la agencia, y un perfil —el Ligero— que puede no existir en este contexto.

**MB-PDS no debe declararse obligatoria sobre trabajo de Main Brain hasta resolver los puntos 1 a 5 de §10.** No por prudencia formal: porque hacerlo antes pondría a los equipos frente a dos reglas incompatibles sobre lo que un agente puede ejecutar sin permiso, y esa es exactamente la clase de ambigüedad que se resuelve siempre a favor de avanzar.

**Y un reconocimiento que corresponde hacer.** El documento maestro es notablemente mejor de lo que su extensión sugiere. Está escrito para quien lo va a usar, dice explícitamente qué no hacer, tiene checklists que pueden fallar, y su regla de comunicación con el equipo es más humana y más ejecutable que cualquier cosa equivalente en MB-PDS. Si hay que elegir cuál de los dos ajusta su tono al otro, MB-PDS tiene más que aprender aquí que al revés.

---

## Anexo — Trazabilidad de este benchmark

Documentos comparados en su totalidad. No se consultaron LIP-001, la Guía Simple de Construcción ni Digital Brains, que siguen sin formar parte del material disponible; ninguna afirmación de este documento se extiende a ellos.

Los hallazgos B-C01 a B-C06 requieren decisión y no se cierran aquí. Conforme al criterio de revisión aplicado en todo este trabajo, ninguna observación se cierra sin evidencia y ninguna decisión de JC se da por tomada.
