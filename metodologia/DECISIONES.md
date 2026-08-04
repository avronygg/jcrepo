---
document_id: MB-PDS-DECISION-REGISTER
title: MB-PDS Decision Register
version: 0.5
status: ACTIVE
owner: Juan Carlos Carrasco Silva — propietario metodológico
maintainer: Juan Carlos Carrasco Silva — mantenedor documental provisional (DEC-153)
last_updated: 2026-08-04
supersedes: v0.4
change_request: CR-003
---

# MB-PDS — Registro consolidado de decisiones

Este registro separa las decisiones metodológicas del cuerpo normativo para reducir ruido editorial y mantener trazabilidad.

**Cambios en v0.2:** incorpora DEC-121 a DEC-137. MBPDS-DEC-004 pasa a `SUPERSEDED`. Trece decisiones anotadas como refinadas.

**Cambios en v0.3:** incorpora DEC-138 a DEC-151, resueltas mediante CR-001 — MB-PDS como base obligatoria de agencia. MBPDS-DEC-124 pasa a `SUPERSEDED`. Seis decisiones de v0.2 quedan refinadas. MBPDS-RISK-2026-0001 pasa de riesgo estructural a riesgo por proyecto.

**Cambios en v0.4:** incorpora DEC-154 y DEC-155, resueltas mediante CR-002 — convivencia con estándares técnicos preexistentes. DEC-034 y DEC-035 quedan refinadas por DEC-155. Se añade MBPDS-RISK-2026-0005.

**Cambios en v0.5:** incorpora DEC-156, resuelta mediante CR-003 — el estándar técnico pasa a ser de agencia y ambos documentos conviven en el repositorio `standards`. DEC-154 queda refinada. Se añade MBPDS-RISK-2026-0006.

---

## Bloque 1 — Decisiones v0.1 (DEC-001 a DEC-120)

| ID | Decisión | Estado |
|---|---|---|
| MBPDS-DEC-001 | Digital Brains es la fuente conceptual y de gobernanza principal. | Aprobada para v0.1 — refinada por DEC-154 |
| MBPDS-DEC-002 | LIP-001 ocurre antes de MB-PDS. | Aprobada para v0.1 |
| MBPDS-DEC-003 | La salida de LIP-001 es PROJECT_SEED.md. | Aprobada para v0.1 |
| MBPDS-DEC-004 | MB-PDS será transversal y no exclusivo de software. | **`SUPERSEDED` por MBPDS-DEC-124** |
| MBPDS-DEC-005 | El estándar general utilizará F0–F7. | CONFIRMED — formalizada por MBPDS-DEC-041 |
| MBPDS-DEC-006 | Las variantes sectoriales podrán dividir fases en subfases. | Aprobada para v0.1 |
| MBPDS-DEC-007 | La modularidad lógica será obligatoria. | Aprobada para v0.1 |
| MBPDS-DEC-008 | La separación física de módulos será condicional. | Aprobada para v0.1 |
| MBPDS-DEC-009 | El hub será un plano de control, no una megaaplicación universal. | Aprobada para v0.1 |
| MBPDS-DEC-010 | La IA no aprobará por sí sola cambios críticos o releases. | Aprobada para v0.1 — complementada por DEC-123 |
| MBPDS-DEC-011 | Se adopta una taxonomía oficial de componentes. | Aprobada para v0.1 |
| MBPDS-DEC-012 | Todo componente deberá declarar un tipo primario. | Aprobada para v0.1 |
| MBPDS-DEC-013 | Cada entidad tendrá un propietario y fuente de verdad definidos. | Aprobada para v0.1 |
| MBPDS-DEC-014 | Se prohíbe por defecto el acceso directo a datos privados de otro módulo. | Aprobada para v0.1 |
| MBPDS-DEC-015 | Las integraciones utilizarán contratos explícitos y versionados. | Aprobada para v0.1 |
| MBPDS-DEC-016 | Las dependencias circulares deberán eliminarse o justificarse formalmente. | Aprobada para v0.1 |
| MBPDS-DEC-017 | El hub no será una dependencia crítica universal por defecto. | Aprobada para v0.1 |
| MBPDS-DEC-018 | Los servicios compartidos requieren gate y propietario. | Aprobada para v0.1 |
| MBPDS-DEC-019 | MODULE_MANIFEST.md será obligatorio con profundidad proporcional. | Aprobada para v0.1 |
| MBPDS-DEC-020 | Se crea un Gate de Arquitectura Modular formal. | Aprobada para v0.1 — refinada por DEC-126 |
| MBPDS-DEC-021 | Los módulos deberán diseñar comportamiento ante fallos de dependencias. | Aprobada para v0.1 |
| MBPDS-DEC-022 | Los eventos críticos requerirán persistencia y reconciliación proporcional al riesgo. | Aprobada para v0.1 |
| MBPDS-DEC-023 | n8n no será responsable único de reglas o transacciones nucleares. | Aprobada para v0.1 |
| MBPDS-DEC-024 | Producción exigirá responsable operativo y observabilidad. | Aprobada para v0.1 |
| MBPDS-DEC-025 | MB-PDS utilizará perfiles Ligero, Estándar y Profundo. | Aprobada para v0.1 |
| MBPDS-DEC-026 | La profundidad se determinará mediante categorías explicables, no porcentajes ficticios. | Aprobada para v0.1 — ampliada por DEC-127 |
| MBPDS-DEC-027 | Una dimensión crítica podrá elevar el perfil completo o un control especializado. | Aprobada para v0.1 — ampliada por DEC-127 |
| MBPDS-DEC-028 | Se adopta el principio de menor carga suficiente. | Aprobada para v0.1 |
| MBPDS-DEC-029 | Los artefactos podrán consolidarse sin perder trazabilidad. | Aprobada para v0.1 |
| MBPDS-DEC-030 | Gate no será equivalente obligatorio a fase. | Aprobada para v0.1 |
| MBPDS-DEC-031 | Se adopta un catálogo inicial G0–G9, sujeto a ajuste al cerrar F0–F7. | CONFIRMED — refinada por MBPDS-DEC-046, 048, 054 y 126 |
| MBPDS-DEC-032 | Producción exigirá Gate de Producción para perfiles Estándar y Profundo. | Aprobada para v0.1 |
| MBPDS-DEC-033 | Proyectos profundos requerirán segregación o revisión independiente en acciones críticas. | Aprobada para v0.1 — refinada por DEC-121 |
| MBPDS-DEC-034 | Se adoptan niveles de autonomía IA A0–A4. | Aprobada para v0.1 — ampliada por DEC-127, refinada por DEC-155 |
| MBPDS-DEC-035 | La autonomía se asignará por proyecto, ambiente y acción; no se heredará globalmente. | Aprobada para v0.1 — refinada por DEC-155 |
| MBPDS-DEC-036 | Ningún agente aprobará autónomamente sus propios cambios críticos. | Aprobada para v0.1 — complementada por DEC-123 |
| MBPDS-DEC-037 | La coincidencia entre modelos no constituye validación suficiente. | Aprobada para v0.1 |
| MBPDS-DEC-038 | Cada artefacto deberá justificar el riesgo o decisión que controla. | Aprobada para v0.1 |
| MBPDS-DEC-039 | Se permitirán excepciones metodológicas documentadas y temporales. | Aprobada para v0.1 — ampliada por DEC-134 |
| MBPDS-DEC-040 | Todo gate deberá finalizar con una próxima acción exacta. | Aprobada para v0.1 |
| MBPDS-DEC-041 | Se adopta oficialmente el ciclo general F0–F7. | Aprobada para v0.1 |
| MBPDS-DEC-042 | LIP-001 permanece como pre-etapa externa a MB-PDS. | Aprobada para v0.1 |
| MBPDS-DEC-043 | Las variantes sectoriales utilizarán subfases sin cambiar el núcleo F0–F7. | Aprobada para v0.1 |
| MBPDS-DEC-044 | MB-PDS será iterativo y permitirá solapamiento controlado. | Aprobada para v0.1 |
| MBPDS-DEC-045 | Retroceder y reabrir gates será parte normal de la metodología. | Aprobada para v0.1 |
| MBPDS-DEC-046 | F2 utilizará un checkpoint Ready y no un gate funcional final. | Aprobada para v0.1 |
| MBPDS-DEC-047 | G5 se aplicará sobre funcionalidad implementada en F4. | Aprobada para v0.1 |
| MBPDS-DEC-048 | G3 Datos y Seguridad será progresivo y se cerrará con evidencia en F5. | Aprobada para v0.1 — refinada por DEC-125 |
| MBPDS-DEC-049 | F3 separará foundation y capacidades transversales de la construcción funcional. | Aprobada para v0.1 |
| MBPDS-DEC-050 | F4 utilizará vertical slices como unidad recomendada. | Aprobada para v0.1 |
| MBPDS-DEC-051 | F5 integrará validación y preparación de release. | Aprobada para v0.1 |
| MBPDS-DEC-052 | F6 será obligatoria en proyectos Profundos y condicional en los demás. | Aprobada para v0.1 |
| MBPDS-DEC-053 | F7 incluirá producción, operación inicial, evolución y retiro. | Aprobada para v0.1 |
| MBPDS-DEC-054 | G8 ocurrirá antes de producción y G9 después del período inicial. | Aprobada para v0.1 |
| MBPDS-DEC-055 | Las aprobaciones de gate podrán delimitarse por slice, módulo, release o producto. | Aprobada para v0.1 |
| MBPDS-DEC-056 | Se adoptan definiciones globales Ready, Done, Released y Operated. | Aprobada para v0.1 |
| MBPDS-DEC-057 | Una condición no podrá atravesar más de dos gates sin revalidación expresa. | Aprobada para v0.1 |
| MBPDS-DEC-058 | La evidencia será proporcional al riesgo y no podrá basarse solo en afirmaciones de IA. | Aprobada para v0.1 |
| MBPDS-DEC-059 | Cada proyecto deberá declarar una fuente única de verdad y jerarquía documental. | Aprobada para v0.1 |
| MBPDS-DEC-060 | Proyectos Estándar y Profundos utilizarán PROJECT_INDEX.md o equivalente. | Aprobada para v0.1 |
| MBPDS-DEC-061 | Se adopta una máquina de estados general del proyecto. | Aprobada para v0.1 |
| MBPDS-DEC-062 | El alcance aprobado tendrá baseline y control de cambios. | Aprobada para v0.1 |
| MBPDS-DEC-063 | Backlog, parking lot y elementos rechazados se gestionarán separadamente. | Aprobada para v0.1 |
| MBPDS-DEC-064 | Los cambios materiales utilizarán Change Request. | Aprobada para v0.1 |
| MBPDS-DEC-065 | La fase de retorno se determinará por causa raíz. | Aprobada para v0.1 |
| MBPDS-DEC-066 | Se utilizarán registros DEC y ADR diferenciados. | Aprobada para v0.1 |
| MBPDS-DEC-067 | Las decisiones sustituidas no se eliminarán. | Aprobada para v0.1 |
| MBPDS-DEC-068 | Se adopta gobierno documental con estados y versiones explícitas. | Aprobada para v0.1 |
| MBPDS-DEC-069 | Se reconoce deuda técnica, arquitectónica, funcional, de datos, seguridad, documental, operacional y metodológica. | Aprobada para v0.1 — ampliada por DEC-133 |
| MBPDS-DEC-070 | La deuda crítica de seguridad, datos o finanzas será bloqueante para producción. | Aprobada para v0.1 — reforzada por DEC-125 |
| MBPDS-DEC-071 | Todo riesgo relevante deberá tener propietario. | Aprobada para v0.1 — ampliada por DEC-133 |
| MBPDS-DEC-072 | Incidentes SEV-1 y SEV-2 generarán postmortem. | Aprobada para v0.1 — ampliada por DEC-137 |
| MBPDS-DEC-073 | Pausas deberán incluir estado, trigger de revisión y handoff. | Aprobada para v0.1 |
| MBPDS-DEC-074 | Todo proyecto deberá poder cerrarse, archivarse o retirarse formalmente. | Aprobada para v0.1 |
| MBPDS-DEC-075 | D8-lite será el formato mínimo de continuidad ejecutiva. | Aprobada para v0.1 |
| MBPDS-DEC-076 | Context Pack será obligatorio en proyectos Profundos y handoffs materiales. | Aprobada para v0.1 |
| MBPDS-DEC-077 | El handoff no concede autoridad implícita. | Aprobada para v0.1 |
| MBPDS-DEC-078 | Los aprendizajes deberán regresar a Digital Brains después de validación. | Aprobada para v0.1 |
| MBPDS-DEC-079 | Cada fase cerrará actualizando Project Index, decisiones, riesgos, deuda y D8-lite. | Aprobada para v0.1 |
| MBPDS-DEC-080 | La calidad se evaluará por atributos dominantes y riesgo. | Aprobada para v0.1 |
| MBPDS-DEC-081 | Toda capacidad tendrá aceptación, caso normal, error relevante y evidencia. | Aprobada para v0.1 |
| MBPDS-DEC-082 | Se adopta una matriz de pruebas por profundidad. | Aprobada para v0.1 |
| MBPDS-DEC-083 | Los datos productivos no se copiarán a ambientes inferiores sin controles. | Aprobada para v0.1 — ampliada por DEC-128 |
| MBPDS-DEC-084 | Seguridad se incorporará desde F0/F1 y se cerrará con evidencia. | Aprobada para v0.1 |
| MBPDS-DEC-085 | Las reglas críticas deberán aplicarse del lado servidor o capa confiable. | Aprobada para v0.1 |
| MBPDS-DEC-086 | Se adopta denegar por defecto y mínimo privilegio. | Aprobada para v0.1 |
| MBPDS-DEC-087 | Cuentas compartidas estarán prohibidas por defecto. | Aprobada para v0.1 |
| MBPDS-DEC-088 | Secretos no se almacenarán en código ni logs. | Aprobada para v0.1 |
| MBPDS-DEC-089 | Threat model será obligatorio en proyectos Profundos. | Aprobada para v0.1 |
| MBPDS-DEC-090 | Datos críticos tendrán owner, fuente de verdad y diccionario proporcional. | Aprobada para v0.1 |
| MBPDS-DEC-091 | Migraciones destructivas exigirán ensayo, backup y aprobación. | Aprobada para v0.1 |
| MBPDS-DEC-092 | Reconciliación será obligatoria en migraciones y procesos críticos. | Aprobada para v0.1 |
| MBPDS-DEC-093 | Un backup no se considerará operativo sin capacidad de restauración. | Aprobada para v0.1 |
| MBPDS-DEC-094 | Proyectos Profundos definirán RPO y RTO. | Aprobada para v0.1 |
| MBPDS-DEC-095 | Se adopta observabilidad mediante logs, métricas, trazas y health checks proporcionales. | Aprobada para v0.1 |
| MBPDS-DEC-096 | SLI/SLO se exigirán en servicios críticos, sin valores universales. | Aprobada para v0.1 |
| MBPDS-DEC-097 | Producción tendrá accesos, ambientes y cambios protegidos. | Aprobada para v0.1 |
| MBPDS-DEC-098 | Todo release tendrá versión, alcance, pruebas, riesgos y rollback. | Aprobada para v0.1 |
| MBPDS-DEC-099 | Feature flags tendrán propietario y fecha de eliminación. | Aprobada para v0.1 |
| MBPDS-DEC-100 | Dependencias y proveedores formarán parte del riesgo del producto. | Aprobada para v0.1 — ampliada por DEC-129 |
| MBPDS-DEC-101 | Privacidad se aplicará por minimización y propósito. | Aprobada para v0.1 — ampliada por DEC-128 |
| MBPDS-DEC-102 | Todo producto operativo tendrá soporte y runbook proporcional. | Aprobada para v0.1 |
| MBPDS-DEC-103 | Se adopta Definition of Evidence por profundidad. | Aprobada para v0.1 |
| MBPDS-DEC-104 | Se crean checklists base de G3, G4, G6, G8 y G9. | Aprobada para v0.1 |
| MBPDS-DEC-105 | Se adopta un catálogo maestro de artefactos por familia y fase. | Aprobada para v0.1 |
| MBPDS-DEC-106 | Los artefactos podrán implementarse en herramientas equivalentes si preservan trazabilidad. | Aprobada para v0.1 |
| MBPDS-DEC-107 | Se adopta una estructura de carpetas recomendada, no obligatoria literalmente. | Aprobada para v0.1 |
| MBPDS-DEC-108 | Proyectos Ligero podrán consolidar artefactos en cuatro o menos archivos principales. | Aprobada para v0.1 |
| MBPDS-DEC-109 | Se adoptan convenciones comunes de IDs y nombres. | Aprobada para v0.1 |
| MBPDS-DEC-110 | Se crea TEMPLATE_REGISTRY.md como índice de plantillas. | Aprobada para v0.1 |
| MBPDS-DEC-111 | Se incorporan plantillas base de Product Definition, Architecture, Quality, Tests, Release, Pilot, Gate y Traceability. | Aprobada para v0.1 |
| MBPDS-DEC-112 | Se adopta trazabilidad intención→operación→aprendizaje. | Aprobada para v0.1 |
| MBPDS-DEC-113 | MB-PDS será validado en casos Ligero, Estándar y Profundo antes de v1.0. | Aprobada para v0.1 — refinada por DEC-131 |
| MBPDS-DEC-114 | La adopción será incremental y no mediante migración masiva. | Aprobada para v0.1 — refinada por DEC-130 |
| MBPDS-DEC-115 | Los proyectos legacy utilizarán Gap Assessment en lugar de reconstrucción retrospectiva total. | Aprobada para v0.1 — refinada por DEC-130 |
| MBPDS-DEC-116 | PrimeOps, Finance OS y Digital Brains serán casos principales de adaptación. | Aprobada para v0.1 |
| MBPDS-DEC-117 | La Guía Simple será interfaz pedagógica subordinada a MB-PDS. | Aprobada para v0.1 |
| MBPDS-DEC-118 | v0.2 será VALIDATED DRAFT y v1.0 será ACTIVE/NORMATIVE. | Aprobada para v0.1 — refinada por §14.7: el hito depende del cierre del piloto, no del número de versión |
| MBPDS-DEC-119 | MB-PDS tendrá gobierno de cambios propio. | Aprobada para v0.1 — ampliada por DEC-122 |
| MBPDS-DEC-120 | El paquete para Claude incluirá documento, brief, anexos y salidas separadas. | Aprobada para v0.1 |

---

## Bloque 2 — Decisiones nacidas de la revisión externa (DEC-121 a DEC-137)

Resueltas por JC el 2026-08-04. Origen: la hoja de decisiones DEC-121 a 137, no versionada en este repositorio. Acta: `proceso/acta-decisiones-121-137.md`.

| ID | Decisión | Estado |
|---|---|---|
| MBPDS-DEC-121 | Se adopta segregación compensatoria para equipos pequeños: un control automatizado cuenta como revisión independiente si puede fallar sin intervención humana, deja evidencia según §10, y quien ejecutó la acción no puede modificar el control en el mismo cambio. Cuando no exista segunda persona ni control aplicable, la aprobación unipersonal se registra como deuda con responsable y trigger de cierre. Segunda firma humana irreducible en: migración destructiva en producción, cambio de tenancy o RLS en producción, creación o rotación de secretos de producción, compromiso financiero o legal externo. | `APPROVED` 2026-08-04 — refinada por DEC-139 |
| MBPDS-DEC-122 | JC es el mantenedor documental de MB-PDS. Puede ejecutar sin Change Request: correcciones editoriales, renumeración, unificación de taxonomías ya decididas, y plantillas que no cambien el significado de un control. Todo lo demás sigue §14.1 y §12.4. Revisión de MB-PDS al cierre de cada piloto y tras cada incidente SEV-1 o SEV-2 con aprendizaje metodológico. | `APPROVED` 2026-08-04 — refinada por DEC-140 |
| MBPDS-DEC-123 | El GO/NO-GO de producción lo emite siempre una persona identificada con autoridad de release. Ningún agente de IA puede emitirlo, en ningún nivel de autonomía, para ningún release, propio o ajeno. El agente puede preparar el release candidate, ejecutar el despliegue autorizado y verificar la salud posterior. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-124 | MB-PDS v0.2 aplica a iniciativas que incorporen un componente de sistema, datos o automatización. | **`SUPERSEDED` por MBPDS-DEC-148** |
| MBPDS-DEC-125 | G3.c deberá cerrarse antes de G8 sin excepción cuando el sistema trate datos personales, financieros, regulados o aplique aislamiento multiempresa. En cualquier otro caso, la excepción requerirá aprobación nominal del Decision Owner, control compensatorio verificado con evidencia y fecha de cierre. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-126 | G2 y G2-M se fusionan en un único G2 con dos bloques: arquitectura general y arquitectura modular. El bloque modular se marca `NOT_APPLICABLE — motivo` cuando no existan módulos, integraciones ni servicios compartidos. Los bloqueantes automáticos del bloque modular se conservan íntegros (§7.4). El catálogo pasa a diez gates numerados. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-127 | Se incorpora "Autonomía de agentes concedida" como duodécima dimensión de clasificación de profundidad, con niveles ninguna (A0–A1), reversible controlada (A2), operativa autorizada (A3) y supervisada en producción (A4). Una iniciativa no podrá mantenerse en perfil Ligero cuando se conceda autonomía A3 o superior en cualquier ambiente. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-128 | Los datos productivos no se copiarán a ambientes inferiores ni se enviarán a proveedores de IA o servicios externos de procesamiento sin aprobación, minimización, protección, propósito, retención y eliminación posterior. Se añade el ítem correspondiente al checklist G3. MBPDS-OBS-041 se reclasifica de especialización a transversal. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-129 | La verificación de licencias de dependencias será obligatoria en cualquier perfil para todo módulo comercializable o distribuible a terceros, y se registra como elevador automático. Se añade a G8 la verificación de licencias y el inventario de dependencias, y a G6 el tratamiento de vulnerabilidades de severidad alta o crítica. SBOM obligatorio solo para módulos distribuidos a terceros. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-130 | Los nueve artefactos del umbral de adaptación son la única precondición para proyectos en curso (Anexo G.3). Los planes de adaptación por proyecto se reclasifican como backlog priorizado por riesgo (Anexo G.4): primero riesgo activo, luego continuidad, al final documentación. La revisión G9 retroactiva de PrimeOps se sustituye por la primera revisión operativa bajo formato G9 en la próxima ventana. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-131 | El piloto metodológico se ejecutará en secuencia: Ligero primero y en solitario, después Estándar, después Profundo. Se mantienen las tres validaciones como requisito de v1.0. | `APPROVED` 2026-08-04 — refinada por DEC-149 |
| MBPDS-DEC-132 | La evaluación del piloto se basará en métricas preregistradas con línea base y umbral declarados antes de iniciarlo, y no la realizará únicamente quien redactó la metodología. Se admite como evaluador distinto una persona ajena a la redacción o un modelo con brief no confirmatorio equivalente. | `APPROVED` 2026-08-04 — refinada por DEC-150 |
| MBPDS-DEC-133 | Se fija una cadencia mínima de revisión de riesgos y deuda, adicional a los disparadores por evento: mensual en perfil Profundo, trimestral en Estándar, y al cierre de fase o de proyecto en Ligero. Se integra a las reglas de cierre de fase. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-134 | Las excepciones metodológicas sobre seguridad, datos, tenancy o producción requerirán aprobación del Decision Owner. Las excepciones sobre cualquier otra regla podrán ser aprobadas por el responsable técnico con registro en EXCEPTION_REGISTER.md. Se incorpora como acción en la matriz de aprobaciones. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-135 | Se adopta WCAG 2.2 nivel AA como referencia de accesibilidad para productos de cara a usuarios externos o clientes, y nivel A para herramientas internas, con excepciones registrables por criterio individual, con motivo y plazo. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-136 | El costo operativo entra como criterio de gate: en G2, modelo de costo estimado y su sensibilidad al crecimiento en usuarios, tenants o volumen; en G8, costo esperado en producción y umbral de alerta. Obligatorio en perfil Profundo y en módulos destinados a múltiples clientes; condicional en el resto. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-137 | Se adoptan valores por defecto de respuesta por severidad, ajustables por proyecto en el SUPPORT_MODEL.md: SEV-1 respuesta inmediata sin ventana horaria con Decision Owner informado y postmortem obligatorio; SEV-2 mismo día hábil con postmortem obligatorio; SEV-3 siguiente día hábil con postmortem opcional; SEV-4 siguiente ciclo de trabajo. | `APPROVED` 2026-08-04 — refinada por DEC-151 |

---

## Bloque 3 — Decisiones de contexto de agencia (DEC-138 a DEC-151)

Resueltas mediante `proceso/CR-001-contexto-agencia.md` el 2026-08-04.

| ID | Decisión | Estado |
|---|---|---|
| MBPDS-DEC-138 | MB-PDS no nombra personas. El Decision Owner se designa por proyecto y se registra en la clasificación. Los productos internos citados pasan a ejemplos ilustrativos. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-139 | Se invierte la jerarquía de DEC-121. La revisión por una segunda persona es la vía por defecto en todo proyecto Estándar y Profundo. La segregación compensatoria es la vía de excepción, aplicable solo cuando el proyecto declara en su clasificación que no dispone de revisor independiente, con motivo y duración. La lista irreducible de cuatro acciones con segunda firma humana se aplica en ambas vías sin excepción. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-140 | Se mantiene un mantenedor documental único con la autoridad de DEC-122 y se añade un canal formal para que cualquier equipo proponga cambios mediante Change Request. Las propuestas se resuelven en lote con cadencia declarada. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-141 | Tres gates bloqueantes: G1 antes de construir, G6 antes de liberar, G8 antes de producción. Los demás son obligatorios sin detener el avance físico. La verificación la ejerce un Revisor de Gate: cualquier persona con perfil adecuado que no haya participado en la implementación. El incumplimiento se escala y se corrige, no se sanciona. El Revisor registra el tiempo de verificación. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-142 | Los proyectos con cliente externo se gobiernan mediante un anexo normativo propio que cubre contrato, alcance contractual, aceptación, datos del cliente, propiedad intelectual, traspaso, garantía y soporte posterior. El núcleo no cambia. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-143 | Se crea G-ACC, gate de aceptación del cliente, obligatorio y bloqueante en todo proyecto con cliente externo. Se ejecuta antes de G8 cuando hay entrega y antes del cierre cuando no hay despliegue. Verifica correspondencia con el alcance contractual y aceptación por escrito. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-144 | Se añade el alcance contractual como baseline distinta de la de producto. Todo Change Request en proyecto con cliente evalúa ambos impactos por separado. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-145 | Los datos del cliente son de su propiedad. Se declara base de tratamiento, finalidad, clasificación, ubicación, acceso, uso por agentes de IA con autorización explícita del cliente, retención, y devolución o eliminación al cierre. La devolución o eliminación es requisito de cierre del proyecto. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-146 | Cada proyecto con cliente declara antes de construir qué se entrega, en qué formato, con qué licencia o cesión, qué queda en la agencia y qué componentes de terceros van incorporados con su licencia. La verificación de licencias es obligatoria en cualquier perfil cuando hay entrega a un tercero. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-147 | Toda persona que vaya a liderar un gate lee antes el núcleo normativo y el brief de una página, y observa al menos una verificación previa del mismo gate. No se crea certificación formal. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-148 | Se restaura la transversalidad del alcance. MB-PDS es la base obligatoria para todo desarrollo de la agencia. Las iniciativas sin componente de sistema aplican el mismo ciclo, perfiles y gates, sustituyendo los controles técnicos por las equivalencias operativas del Anexo J. Sustituye a MBPDS-DEC-124. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-149 | Los pilotos Ligero, Estándar y Profundo pueden ejecutarse en paralelo si los lleva un equipo distinto cada uno. Se mantiene la recomendación de que el Ligero arranque primero para calibrar volumen. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-150 | El evaluador del piloto es una persona de un equipo distinto al que lo ejecutó. Se mantienen las métricas preregistradas. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-153 | Juan Carlos Carrasco Silva asume además el rol de **mantenedor documental con carácter provisional**, por ser hasta la fecha la única persona con conocimiento suficiente del documento. Al coincidir propietario y mantenedor no existe separación entre quien edita y quien aprueba, por lo que se aplican los controles compensatorios de §8.4 y §14.1. **Condición de término:** al cerrar la revisión por dos personas de equipos distintos, se evalúa designar mantenedor entre ellas. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-152 | Se designa a Juan Carlos Carrasco Silva como **propietario metodológico** de MB-PDS. Aprueba los cambios que alteran controles, conforme a §14.1 y §14.2. La designación consta en el front matter de la versión vigente y en este registro; el cuerpo normativo no nombra personas, conforme a DEC-138. El rol de **mantenedor documental** permanece sin designar. | `APPROVED` 2026-08-04 — **refinada por DEC-153**, que sí lo designa |
| MBPDS-DEC-151 | El compromiso de respuesta inmediata a SEV-1 exige turno declarado con responsable primario y respaldo. Sin turno declarado, SEV-1 se define dentro de un horario extendido explícito. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-154 | *(Refinada por DEC-156.)* Los estándares técnicos preexistentes de la agencia **no se fusionan con MB-PDS ni son absorbidos por él**. Se inscriben como especializaciones sectoriales en el registro del Anexo H.6, permanecen en el repositorio o carpeta del dominio que gobiernan, y su relación con MB-PDS se resuelve mediante la tabla de precedencia por materia de H.7. Una especialización puede concretar y puede ser más estricta; no puede ser menos estricta sin excepción registrada (§12.6). Se inscribe el estándar técnico y operativo de Main Brain con rango 4, **condicionado** a que declare su mecanismo de cambio; mientras no lo declare, la inscripción consta pero el rango no se aplica. Refina a MBPDS-DEC-001. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-156 | El estándar técnico deja de ser de un producto y pasa a ser **de agencia**: stack, contrato de enchufe, datos, seguridad, privacidad, pruebas, observabilidad, despliegue y la **forma** del sistema de diseño son comunes a todo desarrollo. Los **valores de marca** —paleta, tipografía, logotipo— no son de agencia y viven en la especialización de cada producto o cliente. Ambos documentos se distribuyen en el repositorio `standards`, que cada proyecto incluye como submódulo; convivencia en el mismo repositorio no es fusión: cada uno conserva carpeta, registro de decisiones y propietario propios. Se añade la regla de promoción: lo que resulta cierto de un segundo proyecto sube de la especialización al estándar de agencia. Refina a MBPDS-DEC-154. | `APPROVED` 2026-08-04 |
| MBPDS-DEC-155 | Los niveles de autonomía A0–A4 son un **techo**, no una concesión: definen el máximo que MB-PDS permite otorgar y no autorizan nada por sí solos. Cualquier regla de rango superior en §2.2 puede fijar un techo más bajo en su ámbito, sin que ello constituya contradicción ni requiera excepción registrada. Donde rija una regla de aprobación paso a paso, el proyecto opera en A1. Refina a MBPDS-DEC-034 y MBPDS-DEC-035; no las sustituye. | `APPROVED` 2026-08-04 |

---

## Registro de cambios ejercidos como editoriales

Mientras propietario y mantenedor coincidan, todo cambio aplicado sin Change Request se anota aquí. Su función es que un mantenedor futuro pueda auditar si la distinción entre editorial y normativo se respetó.

| Fecha | Qué se cambió | Por qué es editorial | Linter ejecutado |
|---|---|---|---|
| 2026-08-04 | Designación de propietario y mantenedor en front matter e índice | Registro de un rol, no altera ningún control | Sí — 0 errores |
| 2026-08-04 | Cinco referencias cruzadas que aún citaban la numeración de v0.1 actualizadas a la de v0.3, en DEC-126, DEC-130 y las reglas del registro | Corrección de referencias cruzadas, §14.2. No cambia lo que exige ninguna decisión | Sí — detectadas por el linter |
| 2026-08-04 | `ADDENDUM_CLIENTE.md` añadido a la estructura de carpetas del perfil Ligero | El archivo ya existía y estaba referenciado; faltaba en la estructura | Sí — detectado por el linter |

> Si al revisar esta tabla alguien encuentra una fila que sí alteraba un control, ese es exactamente el hallazgo que la tabla existe para producir. No se corrige borrándola.

---

## Reglas del registro

- Una decisión sustituida no se elimina. Cambia a `SUPERSEDED` y enlaza la decisión que la reemplaza (§12.5).
- Una decisión refinada o ampliada **no** cambia de estado. Se anota la decisión que la refina.
- Los cambios deberán señalar la decisión que confirman, refinan o reemplazan.
- La aprobación para v0.1 no equivale todavía a vigencia normativa v1.0.
- Las decisiones DEC-121 a DEC-137 están aprobadas como resolución de revisión externa. Su vigencia normativa sigue condicionada al piloto, conforme a MBPDS-DEC-118.

## Riesgos aceptados vinculados

| Riesgo | Origen | Propietario |
|---|---|---|
| MBPDS-RISK-2026-0001 — Aprobación unipersonal en acciones críticas de perfil Profundo | DEC-121, acotado por DEC-139 | Decision Owner del proyecto que declare vía compensatoria |
| MBPDS-RISK-2026-0002 — MB-PDS mantenido por su propio autor, sin separación entre edición y aprobación | DEC-122, DEC-152 y DEC-153; mitigado por DEC-140, DEC-150 y los controles compensatorios de §14.1 | Juan Carlos Carrasco Silva. **Trigger de reapertura:** cierre de la revisión por equipos |
| MBPDS-RISK-2026-0003 — Compromiso de respuesta inmediata a SEV-1 sin capacidad de guardia confirmada | DEC-137, se cierra al declarar turno según DEC-151 | Propietario metodológico |
| MBPDS-RISK-2026-0004 — Cumplimiento aparente derivado de la obligatoriedad | CR-001 | Propietario metodológico |
| MBPDS-RISK-2026-0006 — Estándar técnico de agencia derivado de un solo producto. Nueve de sus reglas nacieron de las necesidades de un producto de marketing modular; algunas pueden no generalizar a otros tipos de desarrollo, y no hay forma de saber cuáles hasta que un segundo proyecto lo use | DEC-156, CR-003 | Propietario del estándar técnico. **Control:** el registro de fricción del segundo proyecto que lo aplique |
| MBPDS-RISK-2026-0005 — Deriva silenciosa entre MB-PDS y una especialización inscrita. La tabla de precedencia de H.7 no se mantiene sola: si la especialización aprueba decisiones sin declarar si contradicen MB-PDS, ambos documentos divergen y nadie lo detecta hasta que dos equipos hacen lo contrario amparados en documentos distintos | DEC-154, CR-002 | Responsable de mantenimiento de cada especialización inscrita. **Control:** la pregunta de contradicción incorporada a la plantilla de decisiones de la especialización |
