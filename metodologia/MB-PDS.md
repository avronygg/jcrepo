---
document_id: MB-PDS
title: Main Brain Product Development System
version: 0.5
status: REVIEW_CANDIDATE
owner: Juan Carlos Carrasco Silva — propietario metodológico
maintainer: Juan Carlos Carrasco Silva — mantenedor documental provisional (DEC-153)
governance_origin: Digital Brains / Cerebros Digitales
method_type: Metodología transversal de desarrollo, validación, despliegue y evolución
supersedes: v0.4
decision_basis: metodologia/DECISIONES.md (DEC-001 a DEC-156)
change_request: CR-003 — Estándar Técnico de Agencia
review_basis: MB-PDS_Claude_Architecture_Review_v0.1.md y anexos
last_updated: 2026-08-04
language: es-CL
---

# MB-PDS — Main Brain Product Development System

## Estado del documento

**Estado actual:** `REVIEW_CANDIDATE`

MB-PDS es la base obligatoria para el inicio de todo desarrollo de la agencia, incluido el trabajo para clientes externos, con verificación en gates (CR-001). **No es todavía normativa activa.** Alcanzará `VALIDATED DRAFT` cuando se complete el piloto Ligero, y `ACTIVE / NORMATIVE` cuando se cumplan las condiciones de v1.0 (§14.7).

**Versión 0.5.** El Anexo H define cómo convive MB-PDS con el Estándar Técnico de Agencia y con las especializaciones de producto, sin fusionarlos ni absorberlos: regla de dirección, registro de especializaciones inscritas y tabla de precedencia por materia. Y §9.1 establece que los niveles de autonomía A0–A4 son un techo, no una concesión, de modo que un estándar de rango superior puede bajarlo sin generar contradicción.

**Origen del cambio.** El benchmark contra el estándar técnico existente detectó que MB-PDS concedía autonomía A2 y A3 en un ámbito donde una regla de rango 4 exige aprobación paso a paso, y que no existía ninguna regla que dijera cuál de los dos documentos manda en cada materia. Decisiones DEC-154, DEC-155 y DEC-156; solicitudes de cambio CR-002 y CR-003, en `proceso/`.

Pendiente antes de iniciar el piloto: fijar las cinco métricas con línea base (DEC-132) y designar evaluador distinto del redactor.

---

## Cómo está organizado este documento

MB-PDS se organiza en tres partes según **el momento en que se usa cada contenido**, no por materia. Esta división responde a que el ejecutor previsto incluye agentes de IA con ventana de contexto finita: cargar el documento completo compite con el contexto del proyecto.

| Parte | Qué contiene | Cuándo se carga |
|---|---|---|
| **I — Núcleo normativo** | Principios, perfiles, ciclo, gates, roles, autonomía, evidencia, gobierno, obligatoriedad, incorporación y cartera | Siempre. Es lo que hay que tener presente antes de proponer cualquier acción. |
| **II — Anexos normativos** | Arquitectura modular, datos, seguridad, calidad, operación, supply chain, adopción, proyectos con cliente externo, equivalencias operativas | Bajo demanda, según la fase, el área de trabajo y el tipo de proyecto. |
| **III — Plantillas y checklists** | Formatos de artefacto y listas de verificación de gate | Solo al producir ese artefacto o ejecutar ese gate. |

Las tres partes tienen la misma autoridad normativa. La diferencia es operativa, no jerárquica.

**Regla editorial de esta versión, aplicable a toda modificación futura:**

> Ningún contenido normativo aparece dos veces. Si algo necesita repetirse, se referencia.

Es la aplicación a MB-PDS de su propia regla §11.2 (una fuente, múltiples usos). Doce de las contradicciones detectadas en v0.1 provenían de contenido copiado en lugar de referenciado.

**Numeración.** Las subsecciones heredan del número de su sección contenedora: la sección 5 contiene 5.1, 5.2, etcétera. Los anexos usan letra: A.1, A.2. Las plantillas usan P seguido de número. Cualquier referencia cruzada resuelve de forma unívoca.

---

# PARTE I — NÚCLEO NORMATIVO

---

# 1. Propósito y alcance

## 1.1 Propósito

MB-PDS es el sistema común de Main Brain para convertir una iniciativa previamente encuadrada y aprobada en una capacidad definida, arquitecturada, construida, validada, pilotada, desplegada, operada, medida, documentada, mejorada y eventualmente pausada, reemplazada o cerrada.

Su función es evitar que las iniciativas pasen directamente de la idea al desarrollo sin comprensión, arquitectura, control, trazabilidad y validación suficientes.

## 1.2 Definición

> MB-PDS es la metodología transversal de Main Brain para desarrollar, validar, desplegar, operar y evolucionar productos, plataformas, módulos, sistemas y capacidades empresariales, derivada de los principios de Digital Brains y activada después del encuadre inicial realizado mediante LIP-001.

## 1.3 Alcance

**MB-PDS es la base obligatoria para el inicio de todo desarrollo de la agencia** (CR-001, DEC-148). Aplica a productos propios y a trabajo para clientes externos, con independencia de la tecnología, el tamaño o la duración.

Incluye software, plataformas digitales, módulos de negocio, herramientas internas, automatizaciones, productos comerciales, integraciones, capacidades de datos, cambios arquitectónicos y proyectos híbridos de negocio y tecnología.

**Desarrollos sin componente de sistema.** Las iniciativas que no incorporan sistema, datos ni automatización —procesos operativos, servicios estructurados, entregables de consultoría o contenido— aplican el mismo ciclo F0–F7, los mismos perfiles y los mismos gates, sustituyendo los controles técnicos por sus equivalencias operativas del **Anexo J**. No quedan fuera del estándar.

La razón de no excluirlas es directa: un estándar obligatorio que no cubre parte del trabajo genera excepciones desde el primer día, y una excepción rutinaria erosiona el estándar completo.

**Proyectos con cliente externo.** Añaden el **Anexo I**, que cubre contrato, alcance contractual, aceptación formal, datos del cliente, propiedad intelectual, traspaso, garantía y soporte posterior. El núcleo no cambia: el ciclo y los gates son los mismos.

## 1.4 Qué no es MB-PDS

No es una metodología exclusiva de un producto ni de un cliente, ni una variante de Scrum, ni una cascada rígida, ni una lista lineal de tareas, ni una instrucción exclusiva para un modelo concreto, ni un sustituto de LIP-001 ni de la gestión diaria. No obliga a generar documentación sin valor, no autoriza sobrearquitectura, no obliga a construir microservicios, no es excusa para retrasar la ejecución, y no quita al Decision Owner el control estratégico.

## 1.5 Relación con LIP-001

LIP-001 ocurre **antes** de MB-PDS y determina qué tipo de iniciativa existe, si debe convertirse en proyecto, qué contexto está disponible, qué profundidad corresponde, qué loops se necesitan, qué riesgos iniciales existen y si el Decision Owner aprueba su activación. Su salida oficial es `PROJECT_SEED.md`.

MB-PDS solo comienza cuando la iniciativa ha sido clasificada, el contexto mínimo recuperado, el Project Seed existe y el Decision Owner ha aprobado el encuadre.

**MB-PDS no repite LIP-001.** F0 toma el Project Seed como dado y trabaja sobre lo que falta: confirma la clasificación con información más completa, y profundiza solo donde el encuadre dejó supuestos materiales. Volver a preguntar lo que el Project Seed ya resolvió incumple el principio 4.2.

---

# 2. Fuentes y jerarquía documental

## 2.1 Fuentes

| Fuente | Rol dentro de MB-PDS | Autoridad |
|---|---|---|
| Digital Brains / Cerebros Digitales | Fuente conceptual, cognitiva y de gobernanza principal | Primaria |
| LIP-001 | Pre-etapa de clasificación, memoria, profundidad y Project Seed | Primaria de entrada |
| Proyectos de aplicación profunda | Origen de los gates técnicos, de datos, seguridad y operación | Aplicada |
| Proyectos en operación real | Aprendizaje sobre decisiones, control de acceso, costeo, piloto y producción | Evidencia práctica |
| Guía Simple de Construcción | Interfaz pedagógica y operativa subordinada al estándar | Complementaria |
| Reglas globales Main Brain | Jerarquía, seguridad, consistencia, control y modularidad | Transversal |
| DEC y ADR de proyectos | Evidencia de decisiones aprobadas y evolución | Específica por proyecto |

Los proyectos citados son las fuentes históricas de las que MB-PDS extrajo aprendizaje, no su ámbito de aplicación. Cualquier proyecto de la agencia genera la misma clase de evidencia y se incorpora por la misma vía.

En proyectos con cliente externo, el **contrato vigente** es fuente de autoridad de rango 2, por encima de MB-PDS. Ver Anexo I.1.

Cuando una fuente aplicada contradiga un principio o decisión superior, la contradicción deberá exponerse y resolverse mediante DEC o ADR. La existencia de una implementación previa no la convierte automáticamente en norma general.

## 2.2 Jerarquía de autoridad

Ante contradicción, el orden de precedencia es:

1. Decisiones formalmente aprobadas y vigentes por el Decision Owner del proyecto, o por la dirección de la agencia cuando el alcance las excede.
2. Obligaciones legales, regulatorias, contractuales y de seguridad aplicables.
3. Principios y arquitectura global vigente de Digital Brains.
4. Reglas globales de arquitectura y gobernanza de Main Brain.
5. MB-PDS vigente.
6. Estándares especializados aprobados.
7. Documentación aprobada del proyecto.
8. Briefs y especificaciones en revisión.
9. Backlog, ideas, prototipos y documentos legacy.
10. Código legacy no respaldado por una decisión vigente.

## 2.3 Tratamiento de contradicciones

Ante una contradicción **material** (§3.1), el sistema o agente debe identificarla, exponerla, indicar qué regla prevalece, explicar el impacto, proponer una resolución y registrar la decisión.

No se permite resolver contradicciones materiales de manera silenciosa.

---

# 3. Convenciones terminológicas

## 3.1 Términos que gobiernan controles

Estos dos términos activan la mayoría de los controles de MB-PDS. Sin definición operan simultáneamente como interruptor y como válvula de escape, por lo que se definen aquí de forma vinculante.

**Material.** Un cambio, contradicción, riesgo o decisión es **material** cuando cumple **al menos una** de estas tres condiciones:

1. Cambia una decisión aprobada, un contrato público, la propiedad de un dato, el modelo de permisos o el alcance aprobado.
2. Obliga a reabrir un gate ya aprobado.
3. Modifica el riesgo residual aceptado por el Decision Owner.

Si no cumple ninguna, no es material. La calificación se registra cuando se invoca para evitar un control.

**Proporcional.** El nivel de proceso, documentación, prueba o evidencia **exigido por el perfil aprobado del proyecto y sus controles especializados** (§5.4). No es un juicio caso a caso ni una autorización para reducir el nivel exigido.

## 3.2 Términos de dominio

- **Project Seed** — concepto de encuadre. Artefacto canónico: `PROJECT_SEED.md`.
- **Foundation** — base fundacional y capacidades transversales necesarias para construir y operar. No es el núcleo funcional del negocio.
- **Operacionalización** — preparación de personas, procesos, soporte, datos y controles para operar una capacidad en condiciones reales.
- **Gate** — control formal. No equivale necesariamente a una fase ni exige una reunión.
- **Checkpoint** — control ligero que verifica preparación, no resultado. No genera Gate Record formal.
- **Main Brain Hub** — plano de control del ecosistema. No es propietario universal de la lógica o los datos de los módulos.
- **Project Index** — mapa durable de fuentes vigentes, estado y gobierno del proyecto.
- **D8-lite** — snapshot breve y operativo para reanudar una sesión o realizar un handoff.
- **Módulo** — componente con responsabilidad y límites definidos. No implica microservicio ni despliegue independiente.
- **Vertical slice** — unidad de construcción que atraviesa todas las capas y entrega una capacidad verificable de extremo a extremo.
- **Walking skeleton** — vertical slice que atraviesa todas las capas con la mínima lógica posible y sin regla de negocio real. Es la unidad de F3, no de F4.
- **Agente** — sistema de IA que actúa dentro del proyecto con un nivel de autonomía concedido y registrado (§9).

## 3.3 Siglas

| Sigla | Significado |
|---|---|
| ADR | Architecture Decision Record |
| DEC | Decision Record |
| ERD | Entity Relationship Diagram |
| MFA | Autenticación multifactor |
| RLS | Row Level Security — seguridad a nivel de fila |
| RPO | Recovery Point Objective — pérdida de datos máxima aceptable |
| RTO | Recovery Time Objective — tiempo máximo aceptable de recuperación |
| SBOM | Software Bill of Materials — inventario de componentes |
| SEV | Severidad de incidente |
| SLA | Acuerdo de nivel de servicio, compromiso externo |
| SLI | Indicador de nivel de servicio, medido |
| SLO | Objetivo de nivel de servicio, interno |
| SSO | Inicio de sesión unificado |
| WCAG | Web Content Accessibility Guidelines |

---

# 4. Principios fundacionales

## 4.1 No comenzar construyendo

Antes de implementar hay que comprender problema, objetivo, usuario, contexto, restricciones, riesgos, dependencias, alcance, exclusiones y criterio de éxito.

## 4.2 No preguntar lo que ya se sabe

Antes de solicitar información deben revisarse memoria, decisiones, documentos, proyectos relacionados, reglas, restricciones, backlog y fuentes de verdad existentes.

## 4.3 Profundidad proporcional

El nivel de proceso y documentación depende de complejidad, impacto, riesgo, reversibilidad, sensibilidad de datos, dependencia de terceros, costo, alcance, criticidad operacional y autonomía concedida a agentes.

## 4.4 Estructura determinista, razonamiento adaptativo

Fases, gates y criterios de salida son explícitos. Preguntas, análisis, loops y propuestas se adaptan dentro de esos límites.

## 4.5 Control estratégico humano

La IA puede detectar, analizar, cuestionar, recomendar, documentar, comparar y ejecutar trabajo autorizado. La IA no puede aprobar sus propios cambios críticos, reemplazar decisiones de negocio, asumir compromisos irreversibles, modificar silenciosamente decisiones vigentes, emitir el GO/NO-GO de producción (§9.5), ni liberar a producción sin el gate correspondiente.

## 4.6 Arquitectura modular e interoperable

La modularidad lógica es obligatoria. La separación física es condicional y debe justificarse con evidencia observada (Anexo A.4).

## 4.7 Centralizar coordinación, no toda la lógica

El Main Brain Hub es plano de control del ecosistema, no depositario universal de lógica ni de datos.

## 4.8 Datos con propiedad explícita

Cada dominio o módulo declara qué datos posee. Ningún módulo modifica directamente las tablas privadas de otro.

## 4.9 Seguridad, privacidad y trazabilidad por diseño

No se agregan al final. Se consideran desde definición y arquitectura.

## 4.10 Evolución sin sobreconstrucción

La arquitectura permite evolución futura sin construir hoy capacidades sin valor proporcional ni evidencia suficiente.

## 4.11 No eliminación destructiva

Los datos y decisiones relevantes se versionan, anulan, archivan o cambian de estado, en lugar de eliminarse sin trazabilidad.

## 4.12 Validar antes de automatizar

Un proceso, loop o regla se valida manualmente antes de automatizarse de manera estructural.

## 4.13 Análisis con solución obligatoria

Toda observación crítica incluye impacto, prioridad y propuesta de solución.

## 4.14 Decisiones reversibles e irreversibles

Las reversibles se ejecutan con mayor autonomía. Las irreversibles o de alto impacto requieren aprobación explícita.

## 4.15 Un artefacto, una responsabilidad

No coexisten dos artefactos canónicos para la misma responsabilidad sin jerarquía declarada. Ningún contenido normativo se duplica.

## 4.16 Flujo macro

```text
INTENCIÓN
↓ Digital Brains recupera memoria y contexto
↓ LIP-001 clasifica y encuadra
↓ PROJECT_SEED
↓ Aprobación del Decision Owner
↓ MB-PDS F0–F7
↓ Producción y operación
↓ Métricas, incidentes y aprendizajes
↓ Retorno a Digital Brains
```

---

# 5. Perfiles y profundidad adaptativa

## 5.1 Los tres perfiles

Toda iniciativa se clasifica como `LIGERO`, `ESTÁNDAR` o `PROFUNDO`. El perfil determina extensión del análisis, artefactos mínimos, roles requeridos, gates aplicables, nivel de revisión, pruebas, trazabilidad y autonomía permitida.

## 5.2 Dimensiones de clasificación

Doce dimensiones. Se evalúan todas; **no se promedian**.

| # | Dimensión | Niveles |
|---|---|---|
| 1 | Claridad | Clara / Parcial / Incierta |
| 2 | Contexto | Suficiente / Incompleto / Contradictorio |
| 3 | Complejidad | Baja / Media / Alta |
| 4 | Impacto | Bajo / Medio / Alto |
| 5 | Reversibilidad | Alta / Media / Baja |
| 6 | Riesgo | Bajo / Medio / Alto / Crítico |
| 7 | Criticidad operacional | No crítica / Importante / Crítica / Esencial |
| 8 | Sensibilidad de datos | Baja / Interna / Confidencial / Alta |
| 9 | Alcance organizacional | Local / Proyecto / Multiárea / Ecosistema |
| 10 | Dependencias externas | Mínimas / Controladas / Relevantes / Críticas |
| 11 | Inversión y costo de error | Bajo / Medio / Alto / Crítico |
| 12 | **Autonomía de agentes concedida** | Ninguna (A0–A1) / Reversible controlada (A2) / Operativa autorizada (A3) / Supervisada en producción (A4) |

La dimensión 12 se incorpora en v0.2 (DEC-127): un proyecto donde un agente opera con autonomía ejecutiva tiene un perfil de riesgo distinto a uno íntegramente manual, con independencia de su complejidad funcional.

Notas de aplicación:

- Una iniciativa con claridad **incierta** no avanza a construcción. Se convierte primero en investigación, discovery o experimento.
- Un contexto **contradictorio** obliga a registrar y resolver los conflictos materiales antes del gate afectado.
- La cantidad de pantallas no determina por sí sola la complejidad.

## 5.3 Principio de dimensión dominante

No se utiliza un promedio que oculte un riesgo crítico. **Una sola dimensión alta puede elevar la profundidad requerida.**

Ejemplos: una función técnicamente simple que procesa pagos puede requerir perfil Profundo. Una interfaz grande con datos ficticios y totalmente reversible puede mantenerse en Estándar. Un cambio pequeño en permisos multiempresa puede requerir controles de seguridad Profundos.

## 5.4 Perfil global y controles especializados

Un proyecto puede tener un perfil global y controles especializados superiores para un área concreta:

```text
Perfil global: ESTÁNDAR
Seguridad: PROFUNDA
Datos: ESTÁNDAR
Experiencia visual: LIGERA
```

Esto evita elevar todo el proyecto sin rebajar un riesgo específico.

## 5.5 Selección del perfil

**Ligero** cuando predominen complejidad baja, impacto bajo, alta reversibilidad, riesgo bajo, datos no sensibles, dependencias mínimas, alcance local y autonomía A0–A2.

**Estándar** cuando exista complejidad media, impacto medio o alto controlable, varias reglas o flujos, integración moderada, uso operativo real, datos internos o confidenciales, o necesidad de continuidad y soporte.

**Profundo** cuando exista al menos una condición material como riesgo alto o crítico, baja reversibilidad, impacto o alcance de ecosistema, datos personales, financieros o regulados, multiempresa con aislamiento de datos, arquitectura central, migraciones relevantes, pagos o cálculos financieros, compromisos externos relevantes, dependencia operacional crítica, cambio de identidad o autorización, sistema destinado a múltiples clientes, o alta inversión.

## 5.6 Elevadores automáticos

Una iniciativa **no puede mantenerse en Ligero** cuando incluya cualquiera de:

- producción con datos reales sensibles;
- permisos multiempresa;
- pagos;
- secretos;
- migraciones destructivas;
- acceso administrativo;
- obligaciones legales;
- publicaciones reputacionales relevantes;
- acciones irreversibles;
- **autonomía de agentes A3 o superior en cualquier ambiente** (DEC-127).

Elevadores que aplican **con independencia del perfil**:

| Condición | Control que se vuelve obligatorio |
|---|---|
| Criticidad operacional Crítica o Esencial | RPO y RTO definidos, y prueba de restauración (Anexo E.6) |
| Módulo comercializable o distribuible a terceros | Verificación de licencias de dependencias, en cualquier perfil (DEC-129) |
| Datos personales, financieros, regulados o tenancy multiempresa | Cierre de G3.c sin excepción antes de G8 (DEC-125) |
| Uso de datos productivos por agentes de IA | Los seis controles de datos productivos (Anexo C.7, DEC-128) |

## 5.7 Regla de menor carga suficiente

El perfil seleccionado debe ser el menor capaz de controlar adecuadamente los riesgos reales. No se eleva una iniciativa solo para producir más documentación.

## 5.8 Registro de clasificación

LIP-001 recomienda una profundidad inicial. MB-PDS la confirma en F0 con información más completa. La clasificación se registra:

```markdown
## Clasificación MB-PDS
- Perfil propuesto:
- Perfil aprobado:
- Dimensiones dominantes:
- Autonomía de agentes concedida:
- Controles especializados:
- Elevadores automáticos aplicables:
- Motivo:
- Fecha / Responsable:
```

## 5.9 Cambio de profundidad

**Se eleva** cuando crezca el alcance materialmente, se incorporen datos más sensibles, se pase de interno a cliente, se agregue multiempresa, se incorporen pagos o finanzas, se transforme en servicio compartido, aumente la dependencia externa, se reduzca la reversibilidad, se conceda mayor autonomía a agentes, o un incidente revele riesgo superior.

**Se reduce** cuando el alcance se limite, se convierta en experimento, se usen datos ficticios, se eliminen dependencias críticas, no llegue a producción, o el riesgo se aísle técnicamente.

Todo cambio registra perfil anterior, perfil nuevo, motivo, impacto documental, gates que deben abrirse, decisiones pendientes y aprobación.

**No se reduce la profundidad solo para acelerar una fecha si los riesgos permanecen.**

## 5.10 Overhead indicativo por perfil

Estimación de trabajo estrictamente metodológico —no de proyecto— publicada para que la regla 5.7 sea aplicable como criterio comparativo. Es indicativa y se corrige con los datos del piloto.

| Perfil | Overhead metodológico indicativo |
|---|---|
| Ligero | Horas, no días. Si supera un día de trabajo, el perfil o la aplicación están mal calibrados. |
| Estándar | Del orden de días distribuidos a lo largo del proyecto. |
| Profundo | Del orden de semanas distribuidas, concentradas en F1 y F5. |

Si el overhead observado excede sistemáticamente el indicativo, se abre una observación metodológica: es señal de sobrearquitectura, no de indisciplina.

---

# 6. Ciclo F0–F7

## 6.1 Secuencia

```text
PRE-ETAPA — LIP-001 / PROJECT_SEED
↓ F0 — DEFINICIÓN
↓ F1 — ARQUITECTURA Y RIESGO
↓ F2 — DISEÑO FUNCIONAL Y PLAN DE ENTREGA
↓ F3 — FOUNDATION Y CAPACIDADES TRANSVERSALES
↓ F4 — CONSTRUCCIÓN FUNCIONAL Y OPERACIONALIZACIÓN
↓ F5 — VALIDACIÓN Y PREPARACIÓN DE RELEASE
↓ F6 — PILOTO Y ADOPCIÓN CONTROLADA
↓ F7 — PRODUCCIÓN, OPERACIÓN Y EVOLUCIÓN
```

Las especializaciones sectoriales pueden dividir una fase en subfases, agregar checkpoints, activar gates especializados o ampliar artefactos, **sin alterar la secuencia central**.

## 6.2 Naturaleza iterativa

MB-PDS usa fases ordenadas pero no es una cascada. Dentro de cada fase existen ciclos de análisis, diseño, implementación, prueba, revisión y corrección.

**Solapamiento controlado.** Una fase posterior puede comenzar parcialmente cuando sus dependencias mínimas estén aprobadas, no existan bloqueantes críticos, el riesgo esté registrado y el avance sea reversible.

**Prohibido el solapamiento silencioso.** No puede usarse para construir sobre arquitectura no resuelta, eludir un gate, ocultar deuda, usar datos reales sin control ni liberar capacidades no validadas.

**Orden mínimo garantizado.** G5 no se aprueba sobre un alcance cuya foundation no haya pasado G4, al menos con condiciones no bloqueantes. Es la única restricción de orden entre gates; el resto admite solapamiento.

## 6.3 Retorno de fase

Retroceder no constituye fracaso. **Es obligatorio retornar** cuando cambie materialmente el problema, el alcance, la arquitectura, la propiedad de datos, la seguridad, el modelo multiempresa, una regla crítica, el piloto o la viabilidad.

**Regla de causa raíz:** la fase de retorno corresponde a la causa, no al lugar donde se detectó el problema. Un error visible en F7 puede originarse en una regla mal definida en F2; una pérdida de datos puede originarse en F1; una baja adopción puede originarse en F0.

**Matriz de fase de retorno.** Fuente normativa única:

| Tipo de cambio | Fase mínima de retorno |
|---|---|
| Texto, estilo o ajuste visual sin lógica | F2 o F4 |
| Regla funcional o criterio de aceptación | F2 |
| Flujo, estado o rol funcional | F2 |
| Nueva capacidad dentro del alcance existente | F0 o F2 según impacto |
| Cambio de alcance o de usuario | F0 |
| Nuevo módulo o dominio | F0 / F1 |
| Cambio de dependencia o contrato | F1 |
| Cambio de fuente de verdad | F1 |
| Cambio de modelo de datos | F1 / F3 |
| Cambio de permisos o tenancy | F1 / F3 |
| Cambio de tecnología estructural | F1 |
| Cambio de foundation | F3 |
| Refactor sin cambio funcional | F3 / F4 |
| Defecto funcional | F4 |
| Defecto detectado en pruebas | F4 / F5 |
| Falla de piloto | F2–F5 según causa |
| Incidente productivo | F1–F7 según causa raíz |
| Cambio regulatorio | F0 / F1 + gate especializado |
| Retiro o reemplazo | F7E |

**Cambio acumulativo.** Varios cambios menores pueden constituir en conjunto un cambio material. El responsable revisa periódicamente el efecto acumulado.

## 6.4 Regla común para todas las fases

Cada fase documenta, con profundidad proporcional: objetivo, entradas, preguntas críticas, actividades, artefactos, roles, riesgos, gate o checkpoint, criterios de salida, decisiones y siguiente acción exacta.

**Cierre de fase.** Una fase se considera completa cuando sus criterios de salida están satisfechos, los bloqueantes cerrados, las condiciones aceptadas registradas, los artefactos vigentes identificados y el siguiente paso es ejecutable. Al cerrar se actualizan: artefactos vigentes, decisiones nuevas, riesgos y condiciones, deuda introducida, estado de gate, Project Index, D8-lite y la siguiente acción exacta.

**Cierre parcial.** Se permite para un módulo, una vertical slice, una organización, una integración o una capacidad, delimitando claramente qué parte fue aprobada. No se presenta una aprobación parcial como aprobación del sistema completo.

## 6.5 Las ocho fases

### PRE-ETAPA — LIP-001 y Project Seed

**Objetivo.** Determinar si una intención debe convertirse en proyecto y preparar su entrada a MB-PDS.
**Responsable metodológico.** Digital Brains, mediante LIP-001.
**Salida.** `PROJECT_SEED.md` con aprobación del Decision Owner designado.
**Gate.** G0 — Conversión y encuadre.
**Rutas alternativas.** La iniciativa puede terminar como experimento, backlog, parking lot, rechazada o proyecto activo.

### F0 — Definición

> ¿Qué problema resolveremos, para quién, con qué valor, dentro de qué límites y cómo sabremos si funcionó?

**Entradas.** Project Seed, contexto recuperado, decisiones previas, reglas vigentes, hipótesis, restricciones, perfil preliminar.

**Actividades.** Definir problema, usuarios, propuesta de valor, resultado esperado, alcance y exclusiones, capacidades nucleares y criterios de éxito. Evaluar viabilidad funcional, técnica, operacional, financiera, comercial, legal y temporal. Confirmar el perfil y los controles especializados, clasificar el tipo de componente y establecer dependencia preliminar del hub. Definir MVP, piloto y evolución, separando núcleo de extras.

**Gate.** G1 — Definición.

**Criterios de salida.** G1 aprobado o aprobado con condiciones no bloqueantes; definición vigente identificada; preguntas críticas materiales resueltas o convertidas en experimento; arquitectura autorizada para comenzar; siguiente acción exacta en F1.

**Retorno a pre-etapa** si no existe problema suficientemente relevante, conviene un experimento en vez de un proyecto, la iniciativa debe volver a backlog, contradice una decisión estratégica, no existe responsable o capacidad de ejecución, o el costo supera claramente el valor esperado.

**Antipatrones.** Definir el producto como una lista de pantallas. Asumir que el solicitante es el usuario. Confundir deseo con evidencia. Incluir funcionalidades futuras dentro del MVP. Comenzar por el stack. Crear un nuevo módulo sin revisar capacidades existentes.

### F1 — Arquitectura y riesgo

> ¿Cómo estará organizado el sistema, qué dominios y datos existen, cómo se conectan y qué riesgos deben controlarse antes de construir?

**Actividades.** Identificar dominios y responsabilidades, detectar duplicidades, definir dependencias permitidas y eliminar ciclos. Clasificar componentes, definir integración con el hub, establecer el manifest, definir APIs, eventos, webhooks o paquetes, clasificar dependencia H0–H3 y decidir separación física o lógica. Definir entidades, relaciones, fuente de verdad, integridad, tenancy, retención, migraciones y respaldos. Identificar activos y amenazas; definir autenticación, autorización, roles, scopes, RLS, secretos y auditoría. Seleccionar stack proporcional, ambientes, despliegue, observabilidad, continuidad y proveedores. Actualizar la matriz de riesgos, identificar experimentos técnicos y registrar riesgos aceptados. Crear ADR o DEC y clasificar decisiones reversibles e irreversibles.

**Gates.** G2 — Arquitectura, con su bloque modular (§7.4). G3.a — Datos y Seguridad, checkpoint de diseño.

**Criterios de salida.** G2 aprobado; G3.a aprobado o condicionado sin bloqueantes críticos; arquitectura vigente identificada; experimentos técnicos críticos resueltos; decisiones irreversibles aprobadas; diseño funcional autorizado.

**Retorno a F0** si la arquitectura revela inviabilidad, el costo excede el valor, el alcance necesita reducción material, existe duplicación con otro producto, no puede controlarse un riesgo crítico, o la solución no corresponde al problema.

**Antipatrones.** Seleccionar microservicios por moda. Diseñar una plataforma universal. Permitir tablas sin propietario. Usar una base compartida como sustituto de contratos. Tratar la seguridad como tarea futura. Elegir tecnología antes de entender dominio y operación.

### F2 — Diseño funcional y plan de entrega

> ¿Cómo funcionará realmente el producto y en qué orden construiremos valor comprobable?

**Actividades.** Definir actores, objetivos, precondiciones, flujo principal, variantes, errores y postcondiciones. Modelar estados, transiciones, invariantes, validaciones, cálculos y autorizaciones. Diseñar arquitectura de información, navegación, pantallas, formularios, estados vacíos, errores, responsive y accesibilidad. Descomponer en vertical slices, priorizar núcleo / usable / extra, definir criterios de aceptación y Definition of Ready. Derivar casos positivos, negativos, de permisos, de borde e integración. Diseñar roles operativos, soporte, tareas manuales, excepciones y conciliaciones.

**Control.** Checkpoint de Diseño y Preparación Funcional (Ready). No reemplaza a G5. Verifica que una unidad está preparada para entrar a construcción.

**Definition of Ready.** Una unidad está lista cuando tiene propósito, actor, alcance, criterios de aceptación, dependencias, datos, permisos, estados, errores, diseño suficiente, pruebas previstas, y no contiene una decisión bloqueante no resuelta.

**Criterios de salida.** Núcleo funcional diseñado; backlog priorizado; primeras vertical slices listas; criterios de aceptación verificables; riesgos funcionales tratados; diseño compatible con la arquitectura; F3 y F4 pueden comenzar sin inventar reglas durante la implementación.

**Antipatrones.** Historias sin criterio de aceptación. Pantallas sin flujo. Reglas críticas implícitas. Priorización solo por facilidad técnica. Diseño que contradice permisos. Copiar interfaces sin validar operación real. Planificar todo el futuro antes de la primera vertical slice.

### F3 — Foundation y capacidades transversales

> ¿Cuál es la base mínima sólida que habilita el producto sin construir todavía toda su funcionalidad?

**Criterio de pertenencia a F3.** Una capacidad pertenece a F3 **si y solo si** la consumirán dos o más vertical slices funcionales previstas en el plan de entrega, o la exige un control de G3 o G4.

**F3 no implementa reglas de dominio.** La primera slice de F3 es un *walking skeleton*: atraviesa todas las capas con la mínima lógica posible y sin regla de negocio real.

**Componentes posibles.** Repositorio, estructura modular, convenciones, CI/CD, ambientes, configuración, gestión de secretos, identidad, tenancy, roles base, RLS, auditoría, observabilidad, manejo de errores, health checks, migraciones, backups, app shell, navegación, design system, contratos iniciales y datos semilla. No todos son obligatorios en todos los proyectos.

**Gates.** G4 — Foundation. G3.b — Datos y Seguridad, checkpoint de controles implementados.

**Criterios de salida.** Foundation aprobada; núcleo transversal operativo; el equipo puede construir sin improvisar bases repetidamente; el walking skeleton funciona; los controles críticos tienen evidencia.

**Retorno a F1** si la foundation revela acoplamiento no previsto, tenancy inviable, tecnología incompatible, costos o disponibilidad inaceptables, o seguridad no solucionable.

**Antipatrones.** Construir framework propio sin necesidad. Crear design system completo antes del producto. Implementar todas las integraciones futuras. Usar datos reales sin control. Ocultar configuración manual no documentada. Declarar CI/CD cuando el despliegue no es reproducible. **Implementar reglas de dominio en foundation.**

### F4 — Construcción funcional y operacionalización

> ¿Cómo transformamos diseño y arquitectura en capacidades completas, utilizables, probadas y operables?

**Unidad recomendada.** La vertical slice: interfaz + aplicación + dominio + datos + permisos + pruebas + observabilidad + documentación.

**Actividades.** Construir por prioridad manteniendo límites y estándares; registrar decisiones; actualizar contratos; crear pruebas; documentar cambios. Revisión técnica y funcional, pruebas, accesibilidad, responsive, seguridad y consistencia visual. Operacionalización: procedimientos, roles, datos iniciales, importaciones, soporte, capacitación, conciliación, reportes y administración. Controlar alcance, mantener backlog, registrar deuda, resolver condiciones de gates y actualizar D8-lite.

**Definition of Done.** Una unidad está terminada cuando cumple criterios de aceptación, tiene pruebas proporcionales, respeta permisos, maneja errores, registra eventos o auditoría cuando corresponde, es observable, está documentada, no introduce defectos críticos conocidos, y fue revisada según el perfil.

**Gate.** G5 — Funcional. Puede aplicarse por vertical slice, por módulo, por release candidate o por producto, declarando siempre el alcance. Requiere G4 aprobado para el alcance sobre el que se construye.

**Criterios de salida.** Núcleo funcional completo según alcance; G5 aprobado para el release candidate; datos y operación preparados; defectos críticos cerrados; documentación suficiente; candidato listo para validación integral.

**Antipatrones.** Marcar una historia como completa por tener interfaz. Posponer pruebas para el final. Introducir reglas no aprobadas en código. Crear deuda sin registrarla. Construir extras antes del núcleo. Omitir operación y soporte. Aprobar el propio cambio crítico sin revisión.

### F5 — Validación y preparación de release

> ¿Qué evidencia demuestra que esta versión es suficientemente correcta, segura y recuperable?

**Actividades.** Pruebas unitarias, de integración, de contrato, end-to-end, de permisos, RLS, regresión, performance, carga, accesibilidad, dispositivos, recuperación y restauración. Migración de ensayo, reconciliación, integridad, duplicados, idempotencia, retención y exportación. Revisión de permisos, secretos, exposición, amenazas, dependencias, vulnerabilidades, logs y accesos. Runbook, alertas, soporte, escalamiento, rollback, backup, capacitación y checklist. Versión, notas, cambios, deprecaciones, compatibilidad y feature flags.

**Gates.** G6 — Validación. G3.c — cierre de Datos y Seguridad con evidencia.

**Producción directa sin piloto.** Solo se permite cuando el cambio sea Ligero o Estándar de riesgo controlado, altamente reversible, no requiera aprendizaje con usuarios reales, exista rollback probado y G8 lo autorice. **No está disponible para perfil Profundo.**

**Antipatrones.** Considerar staging equivalente a validación. Aceptar pruebas manuales sin evidencia en sistemas críticos. No probar restauración. Medir solo el happy path. Liberar con permisos no verificados. Ocultar defectos para cumplir una fecha.

### F6 — Piloto y adopción controlada

> ¿Funciona correctamente en la realidad y genera el valor esperado sin producir riesgos inaceptables?

**Diseño del piloto.** Define alcance, participantes, empresas, duración, datos, funciones habilitadas, restricciones, responsable, soporte, métricas, riesgos, criterios de éxito, criterios de pausa y salida.

**Tipos.** Interno, cliente controlado, shadow mode, paralelo con el sistema anterior, por organización, por función, por porcentaje o por período.

**Gate.** G7 — Piloto.

**Resultados posibles.** Avanzar a producción, extender piloto, reducir alcance, corregir, volver a validación, replantear producto, pausar o cerrar.

**Antipatrones.** Piloto sin criterio de éxito. Usar a todos los usuarios como piloto. Confundir demo con operación real. Ignorar feedback porque "no era parte del alcance". Ampliar producción para compensar baja adopción. Mantener el piloto indefinido.

### F7 — Producción, operación y evolución

> ¿Cómo liberamos, sostenemos, medimos y mejoramos esta capacidad durante su vida útil?

**Subetapas.**

- **F7A — Preparación y autorización.** Checklist, ventana, versión, backup, migración, comunicación, feature flags, responsables y go/no-go.
- **F7B — Despliegue.** Ejecutar release, verificar salud, validar datos, comprobar funciones críticas, activar monitoreo reforzado.
- **F7C — Operación inicial.** Hypercare, incidentes, soporte, métricas, adopción, deuda y correcciones.
- **F7D — Operación estable.** Mantenimiento, soporte, revisiones, capacidad, costos, seguridad y evolución.
- **F7E — Retiro o reemplazo.** Deprecación, migración, exportación, archivo, eliminación controlada, comunicación y cierre.

**Gates.** G8 — Producción, antes del despliegue. G9 — Operación inicial, después de un período definido.

**Entrada a F7.** G6 aprobado, y G7 aprobado o excepción de piloto conforme a F5, que no está disponible para perfil Profundo.

**Criterios de salida de la implementación inicial.** G9 aprobado; producto en operación estable; ownership transferido; roadmap de evolución; aprendizajes registrados y conocimiento retornado a Digital Brains.

F7 no termina mientras el producto exista. Lo que termina es la etapa de lanzamiento inicial.

**Evolución.** Toda evolución se clasifica como mantenimiento, mejora Ligera, release Estándar, iniciativa Profunda, nuevo módulo o cambio arquitectónico. No toda mejora recorre todas las fases con igual profundidad.

**Retiro.** Un producto se retira cuando deja de aportar valor, no tiene propietario, el costo supera el beneficio, existe reemplazo, no puede mantenerse seguro o incumple requisitos. El retiro protege datos, contratos, usuarios, integraciones y trazabilidad.

**Antipatrones.** Declarar terminado al desplegar. No asignar operación. Acumular deuda invisible. No medir valor. Mantener productos sin dueño. Hacer cambios productivos no versionados. Depender de memoria personal para el soporte.

## 6.6 Tratamiento por profundidad

**Ligero** puede consolidar F0–F2 en un brief, combinar F3–F4, usar checklists, omitir piloto si el riesgo es bajo, y cerrar G6 y G8 mediante revisión breve. No puede omitir controles materiales.

**Estándar** recorre todas las fases, pero puede solaparlas, consolidar documentos, usar piloto limitado y aplicar gates con evidencia proporcional.

**Profundo** requiere fases explícitas, gates formales, especialistas, evidencia, segregación, staging, piloto y operación inicial controlada. Puede usar subfases y múltiples gates por dominio.

**Trazabilidad mínima, en cualquier profundidad.** Debe ser posible reconstruir qué se decidió, por qué, quién aprobó, qué se construyó, qué se probó, qué versión se liberó y qué ocurrió después.
---

# 7. Gates

## 7.1 Definición

Un gate es un punto formal de control que determina si el proyecto puede avanzar, avanzar con condiciones, retroceder, realizar un experimento, pausarse o detenerse.

**Un gate no es** una reunión obligatoria, una firma burocrática, una revisión estética genérica, ni la exigencia de que todo esté perfecto.

**Gate no equivale a fase.** Un gate puede cerrar una fase, controlar un riesgo transversal o activarse por un evento. No es necesario que exista exactamente un gate por fase.

**Gate por alcance.** Un gate puede aprobar una vertical slice, un módulo, una integración, un release o el producto completo. El alcance aparece siempre en el Gate Record.

## 7.2 Taxonomía única de estado de gate

Esta lista es la **única** válida. Ninguna otra sección define estados de gate.

`NOT_REVIEWED` · `IN_REVIEW` · `APPROVED` · `APPROVED_WITH_CONDITIONS` · `REWORK_REQUIRED` · `EXPERIMENT_REQUIRED` · `PAUSED` · `REJECTED` · `BUSINESS_DECISION_REQUIRED` · `SPECIALIST_REVIEW_REQUIRED` · `REOPENED`

Cuando el resultado sea `SPECIALIST_REVIEW_REQUIRED`, la especialidad se indica como **campo** del Gate Record —seguridad, legal, privacidad, financiera, accesibilidad— y no como un estado distinto. De lo contrario la taxonomía crecería una entrada por especialidad.

## 7.3 Evidencia y condiciones

Cada gate deja evidencia mínima de fecha, alcance revisado, artefactos y versiones, riesgos, bloqueantes, condiciones, responsables, resultado y siguiente acción exacta. El formato canónico es P1 — Gate Record.

**Condiciones.** Una aprobación condicionada incluye condición, responsable, fecha o evento de cierre, riesgo aceptado y gate en que se verificará.

**Condición bloqueante — no puede trasladarse** si afecta seguridad crítica, acceso cruzado, integridad financiera, pérdida de datos, obligación legal, migración, rollback o responsabilidad operativa.

**Límite de arrastre.** Una condición no permanece abierta más allá del **cierre de la fase siguiente o de una fecha explícita, lo que ocurra primero**, sin reaprobación nominal o conversión en riesgo aceptado por el Decision Owner. Los checkpoints nominados de un gate progresivo (§7.5) no constituyen arrastre.

## 7.4 Catálogo de gates

Diez gates numerados. En v0.2 se fusionan G2 y G2-M (DEC-126).

| Gate | Nombre | Verifica |
|---|---|---|
| **G0** | Conversión y encuadre | Tipo de iniciativa, contexto, profundidad, Project Seed, aprobación del Decision Owner |
| **G1** | Definición · **BLOQUEANTE** | Problema, usuario, valor, alcance, exclusiones, métricas, restricciones, viabilidad inicial, criterio de detención |
| **G2** | Arquitectura | Dos bloques: general y modular. Ver detalle abajo |
| **G3** | Datos y Seguridad | Progresivo, en tres checkpoints. Ver §7.5 |
| **G4** | Foundation | Repositorio, ambientes, CI/CD, identidad, configuración, migraciones, observabilidad, base técnica, ausencia de reglas de dominio |
| **G5** | Funcional | Flujos, reglas, roles, estados, errores, experiencia, criterios de aceptación |
| **G6** | Validación · **BLOQUEANTE** | Pruebas, regresión, seguridad, contratos, vulnerabilidades, rendimiento, recuperación, defectos conocidos |
| **G7** | Piloto | Usuarios reales controlados, datos reales supervisados, conciliación, soporte, operación, aprendizaje |
| **G8** | Producción · **BLOQUEANTE** | Release, documentación, rollback, monitoreo, backup, soporte, responsable, licencias, costo, capacitación, autorización humana |
| **G9** | Operación inicial | Estabilidad, incidentes, métricas, adopción, deuda, soporte, costos, necesidad de ajustes |

**G2 — bloque general.** Estructura, dominios, stack justificado, integraciones, decisiones registradas, evolución posible, riesgos técnicos tratados, ambientes y operación contemplados, modelo de costo operativo estimado y su sensibilidad al crecimiento.

**G2 — bloque modular.** Se marca `NOT_APPLICABLE — motivo` cuando no existan módulos, integraciones ni servicios compartidos. Criterios: dominio y responsabilidad comprensibles; sin duplicación injustificada de una capacidad existente; propietario de datos; fuente de verdad identificada; dependencias declaradas; sin ciclos no resueltos; contratos definidos al nivel proporcional; integración con el hub clasificada H0–H3; separación física o integración justificada con evidencia observada; estrategia de seguridad y tenancy; comportamiento previsto ante fallos; responsable técnico y funcional; arquitectura que permite evolución sin sobreconstrucción; decisiones relevantes registradas; riesgos críticos con tratamiento.

**G2 — bloqueantes automáticos.** El gate se bloquea si un módulo accede directamente a datos privados de otro sin excepción aprobada; no existe fuente de verdad; la responsabilidad mezcla dominios incompatibles; existe dependencia circular crítica; la seguridad multiempresa no está definida; el hub absorbe lógica de dominio sin justificación; se propone un servicio compartido sin propietario; se exige separación física sin dos criterios de extracción y evidencia observada de al menos uno; se pretende publicar sin estrategia de fallos; o no existe responsable operativo.

## 7.5 G3 es progresivo, con checkpoints nominados

| Checkpoint | Fase | Verifica |
|---|---|---|
| **G3.a** | F1 | Diseño: datos clasificados, fuente de verdad, tenancy definido, permisos diseñados, amenazas relevantes identificadas, secretos y auditoría contemplados, cifrado en reposo definido, migraciones y recuperación consideradas |
| **G3.b** | F3 | Implementación de controles: identidad y tenancy base, RLS o equivalente, gestión de secretos, auditoría inicial, aislamiento probado |
| **G3.c** | F5 | Cierre con evidencia: pruebas de acceso permitido y denegado, pruebas multiempresa, revisión independiente cuando corresponde, riesgos residuales aceptados |

Cada checkpoint aprueba o rechaza **su propio alcance**. Por construcción, ninguno arrastra condiciones a través de otros gates.

**Cierre de G3.c.** Debe cerrarse antes de G8 **sin excepción** cuando el sistema trate datos personales, financieros, regulados o aplique aislamiento multiempresa (DEC-125). En cualquier otro caso, la excepción requiere aprobación nominal del Decision Owner, control compensatorio verificado con evidencia y fecha de cierre.

## 7.6 Checkpoint de F2

El **Checkpoint de Diseño y Preparación Funcional (Ready)** verifica preparación, no resultado. No genera Gate Record formal, pero exige evidencia de que las unidades cumplen la Definition of Ready antes de entrar a construcción.

## 7.7 Gates y checkpoints mínimos por perfil

**Fuente canónica única.** Ninguna otra sección define gates mínimos.

Leyenda: `O` obligatorio · `C` condicional · `I` integrado en otro documento · `N` normalmente no requerido.

| Control | Ligero | Estándar | Profundo | Condición de obligatoriedad |
|---|:---:|:---:|:---:|---|
| G0 Encuadre | I | O | O | En Ligero se integra en el brief único |
| G1 Definición | I | O | O | En Ligero se integra en el brief único |
| G2 Arquitectura | C | O | O | Ligero: obligatorio si hay integración, datos propios o despliegue |
| — bloque modular | C | C | O | Obligatorio siempre que existan módulos, integraciones o servicios compartidos |
| G3.a Datos y Seguridad, diseño | C | O | O | Ligero: obligatorio si hay datos reales, permisos o secretos |
| G3.b Datos y Seguridad, controles | N | C | O | Obligatorio si existe tenancy, RLS o gestión de secretos |
| G3.c Datos y Seguridad, cierre | C | O | O | Sin excepción con datos personales, financieros, regulados o multiempresa |
| Checkpoint Ready (F2) | I | O | O | En Ligero se integra en el brief único |
| G4 Foundation | C | O | O | Ligero: obligatorio si existe repositorio o despliegue propio |
| G5 Funcional | O | O | O | Siempre |
| G6 Validación | I | O | O | En Ligero puede resolverse con checklist breve |
| G7 Piloto | C | C | O | Obligatorio en Profundo. En Estándar, obligatorio con datos reales de terceros o cambio de proceso operativo |
| G8 Producción | C | O | O | Obligatorio siempre que se despliegue |
| G9 Operación inicial | C | O | O | Obligatorio siempre que quede en operación con usuarios |

## 7.8 Gates especializados condicionales

Se activan por evento, no por memoria. Tabla de activación:

| Gate especializado | Se activa cuando |
|---|---|
| Legal / Compliance | Existen datos regulados, contratos, pagos, impuestos, salud, empleo, menores, decisiones automatizadas relevantes o transferencia internacional |
| Financiero | El sistema calcula, mueve o concilia dinero |
| Privacidad | Se tratan datos personales, se cambia el propósito de un tratamiento, o se envían datos a un tercero |
| Migración | Existe migración de datos productivos |
| Performance | Existe requisito explícito de latencia, throughput o concurrencia |
| Proveedor | Se adopta una dependencia externa crítica o se cambia de proveedor |
| Accesibilidad | El producto tiene interfaz de cara a usuarios externos |
| Comercial | El módulo será comercializado o distribuido a terceros |
| Cambio arquitectónico | Se modifica un contrato público, la propiedad de un dato o el modelo de despliegue |
| **G-ACC Aceptación del cliente** | **El proyecto tiene cliente externo. Obligatorio y bloqueante.** Ver Anexo I.3 |
| Cierre o retiro | Se deprecia, reemplaza o retira una capacidad |

## 7.9 Proporcionalidad del gate

Un gate Ligero puede resolverse con un checklist breve. Un gate Profundo requiere evidencia formal. La no aplicabilidad de un ítem se registra como `NOT_APPLICABLE — motivo`; una casilla vacía no equivale a no aplicable.

## 7.10 Reapertura

Un gate se reabre cuando cambie materialmente el dominio, el modelo multiempresa, la propiedad de datos, una dependencia crítica, un contrato público, la separación física, un servicio compartido, la identidad, la seguridad o la integración con el hub. La reapertura identifica fase afectada, gate, artefactos a actualizar, riesgo introducido y responsable.

---

# 8. Roles, segregación y aprobaciones

## 8.1 Naturaleza de los roles

Los roles representan **responsabilidades**, no necesariamente personas distintas.

| Rol | Responsable de |
|---|---|
| Propietario estratégico / Decision Owner | Propósito, prioridad, inversión, riesgo aceptado, decisiones irreversibles, aprobación final. **Se designa por proyecto** y se registra en la clasificación (§5.8) |
| Sponsor | Respaldo organizacional, recursos, resolución de bloqueos, alineación |
| Product Owner | Valor, alcance funcional, prioridades, usuarios, backlog, aceptación |
| Responsable funcional | Reglas del proceso, flujos reales, excepciones, criterios de aceptación, coherencia con la operación |
| Arquitecto | Límites, dominios, dependencias, decisiones técnicas, evolución, integraciones, consistencia |
| Responsable de datos | Modelo, calidad, fuentes de verdad, migraciones, retención, integridad, recuperación |
| Responsable de seguridad | Threat model, identidad, permisos, secretos, aislamiento, controles, revisión de riesgos |
| Implementador | Construcción, pruebas propias, documentación técnica, cumplimiento del alcance autorizado. Puede ser persona, equipo o agente supervisado |
| Revisor técnico | Revisar cambios, detectar defectos, verificar estándares, cuestionar decisiones |
| QA / Validador | Estrategia de pruebas, evidencia, regresión, criterios de aceptación, defectos |
| Responsable de release | Versión, checklist, despliegue, rollback, coordinación, evidencia. **Emite el GO/NO-GO** |
| Revisor de Gate | Verificar el cumplimiento de un gate bloqueante y detener el avance si no se cumple. Lo ejerce cualquier persona con perfil adecuado **que no haya participado en la implementación** (§15.3) |
| Responsable operativo | Monitoreo, soporte, incidentes, continuidad, usuarios, operación posterior |
| Especialista legal, financiero u otro | Decisiones que no pueden resolverse solo mediante arquitectura o producto |
| Agente de IA | Analista, documentador, arquitecto asistente, implementador, revisor, generador de pruebas o asistente operativo. Su autoridad depende del nivel concedido y registrado (§9), nunca de su capacidad técnica aparente |

## 8.2 Combinación de roles

**Ligero.** Una persona puede ejercer propietario, producto, implementación y validación si el riesgo es bajo, la acción reversible y se mantiene evidencia mínima.

**Estándar.** Puede existir combinación, pero se recomienda diferenciar quien define o aprueba, quien implementa y quien valida.

**Profundo.** Las siguientes responsabilidades se separan o se someten a revisión independiente o a segregación compensatoria (§8.4): implementación y aprobación de producción; diseño de permisos y validación de seguridad; migración y aceptación de reconciliación; cambio financiero y aprobación funcional; creación de secretos y revisión de acceso; modificación arquitectónica transversal y aprobación.

## 8.3 Principio de segregación

La misma entidad no debería proponer un cambio crítico, implementarlo, validarlo, aprobarlo y liberarlo sin ningún control independiente.

**Acciones que requieren segregación:** cambios de permisos, acceso administrativo, migraciones productivas, pagos, cálculos financieros, eliminación o anonimización, cambios de seguridad, contratos públicos incompatibles, cambios de identidad, secretos, despliegue productivo crítico, y cambios legales o reputacionales.

**Conflicto de interés.** Cuando una persona o agente tenga incentivos para aprobar su propio resultado, debe existir revisión independiente, evidencia objetiva, o aprobación explícita del Decision Owner.

## 8.4 Vías de segregación

Existen dos vías. **La revisión por una segunda persona es la vía por defecto** en todo proyecto Estándar y Profundo (DEC-139). La segregación compensatoria es la vía de excepción y solo se usa cuando el proyecto declara que no dispone de revisor independiente.

### 8.4.0 Cuándo aplica cada vía

| Vía | Cuándo | Qué exige |
|---|---|---|
| **Revisión por segunda persona** | Por defecto en Estándar y Profundo | Que quien revisa no haya implementado. Basta con eso; no exige un rol dedicado |
| **Segregación compensatoria** | Solo cuando el proyecto declara en su clasificación (§5.8) que no dispone de revisor independiente, con motivo y duración | Los controles de §8.4.1, la revisión diferida de §8.4.2 y el registro del riesgo residual de §8.4.4 |

La declaración de la vía compensatoria es explícita y acotada en el tiempo. No es un estado permanente: cuando el proyecto incorpora una segunda persona, vuelve a la vía por defecto y el riesgo residual se cierra.

**La lista irreducible de §8.4.3 se aplica en ambas vías, sin excepción posible.**

### 8.4.1 Controles automatizados con valor de revisión independiente

Un control automatizado cuenta como revisión independiente **si y solo si** cumple las tres condiciones:

1. **Puede fallar sin intervención humana** — bloquea el merge, el pipeline o el release por sí mismo.
2. **Su resultado constituye evidencia** según §10.
3. **Quien ejecutó la acción no puede modificar el control dentro del mismo cambio.**

La tercera condición es la que hace que el mecanismo funcione: sin ella, el mismo agente que introduce el defecto puede desactivar el test que lo detectaría.

**Tabla de equivalencias.** Se amplía conforme se construyan controles; cada incorporación requiere aprobación del Decision Owner.

| Acción crítica | Control equivalente | Evidencia exigida |
|---|---|---|
| Cambio de política RLS o de tenancy | Suite de tests de acceso cruzado que falla el pipeline, con casos permitido y denegado por organización y por empresa, incluyendo rol suspendido y servicio autorizado | Salida del pipeline enlazada al Gate Record |
| Migración no destructiva | Dry run en staging con reconciliación de conteos y sumas, más verificación de idempotencia | Reporte de reconciliación con diferencias resueltas o aceptadas |
| Cambio de permisos de aplicación | Tests de matriz de permisos por acción, con casos permitido, denegado, expirado y suspendido | Reporte de tests con cobertura de la matriz declarada |
| Cambio de esquema de datos | Migración versionada y reversible con verificación automática de integridad referencial | Salida de la verificación y plan de reversión probado |

### 8.4.2 Revisión diferida

Cuando no exista segunda persona **ni** control automatizado aplicable, la acción puede aprobarse de forma unipersonal registrando simultáneamente un ítem de deuda con severidad, responsable y trigger de cierre.

No es una excepción metodológica: es deuda gobernada bajo §12.5. La diferencia importa, porque una excepción recurrente obliga a cambiar el estándar mientras que la deuda se planifica y se cierra.

### 8.4.3 Lista irreducible

**Ningún control automatizado ni revisión diferida sustituye la segunda firma humana** en:

1. Migración destructiva en producción.
2. Cambio de política de tenancy o RLS en producción.
3. Creación o rotación de secretos de producción.
4. Compromiso financiero o legal externo.

### 8.4.4 Riesgo residual

La segregación compensatoria es una mitigación, no una equivalencia. El riesgo residual —la revisión diferida detecta tarde— se registra **por proyecto** como riesgo aceptado con Decision Owner, duración, compensaciones y trigger de reapertura. Se cierra cuando el proyecto vuelve a la vía por defecto.

## 8.5 Matriz de acciones y aprobaciones

| Acción | Propuesta | Ejecución | Aprobación mínima |
|---|---|---|---|
| Redacción de documentos | Equipo o agente | Equipo o agente | Responsable del documento |
| Cambio editorial menor | Equipo o agente | Equipo o agente | Revisión posterior |
| Cambio de alcance | PO, equipo o agente | No aplica | Product Owner / Decision Owner |
| Nueva dependencia | Técnico o agente | Implementador | Responsable técnico |
| Dependencia crítica | Arquitecto o agente | Implementador | Arquitectura + seguridad u operación |
| Cambio de arquitectura | Arquitecto o agente | Equipo | Decision Owner + arquitectura |
| Nuevo servicio compartido | Equipo o agente | Equipo | G2, bloque modular |
| Cambio de esquema | Datos, técnico o agente | Equipo | Responsable de datos |
| Migración destructiva | Datos o técnico | Equipo | Datos + operación + Decision Owner. **Segunda firma humana** |
| Cambio de RLS o permisos en producción | Seguridad o técnico | Equipo | Seguridad + revisor independiente. **Segunda firma humana** |
| Uso de datos reales | Funcional o datos | Equipo | Datos, seguridad y propietario |
| Envío de datos productivos a proveedor de IA | Cualquiera | Equipo o agente | Datos + seguridad, con los seis controles (Anexo C.7) |
| Nuevo secreto de producción | Técnico | Responsable autorizado | Seguridad u operación. **Segunda firma humana** |
| Merge normal | Implementador | Equipo o agente autorizado | Revisión y checks automáticos |
| Merge crítico | Implementador | Equipo | Revisor independiente o control equivalente (§8.4.1) |
| Deploy development | Equipo o agente | Equipo o agente | Reglas automáticas |
| Deploy staging | Equipo o agente | Equipo o agente | Responsable técnico |
| Deploy producción | Release owner | Equipo o agente controlado | G8. **GO/NO-GO humano obligatorio** (§9.5) |
| Rollback | Release u operación | Equipo o agente controlado | Autoridad predefinida en el plan de rollback |
| Concesión de autonomía A2 | Técnico | — | Responsable técnico, con registro |
| Concesión de autonomía A3 o A4 | Técnico | — | **Decision Owner**, con registro y expiración |
| Excepción metodológica sobre seguridad, datos, tenancy o producción | Cualquiera | Responsable designado | **Decision Owner** |
| Excepción metodológica sobre otra regla | Cualquiera | Responsable designado | Responsable técnico, con registro |
| Comunicación pública | Equipo o agente | Persona autorizada | Decision Owner o comunicaciones |
| Compromiso financiero | Equipo o agente propone | Persona autorizada | Decision Owner. **Segunda firma humana** |
| Acción legal o regulatoria | Especialista | Persona autorizada | Decision Owner + especialista |
| Eliminación de datos | Datos o seguridad | Equipo | Política + aprobación + evidencia |
| Cierre de proyecto | PO u operación | Responsable | Decision Owner |

**Principio de aprobación por riesgo.** Las aprobaciones no se basan en el tamaño del cambio. Un cambio de pocas líneas puede requerir máxima aprobación si afecta identidad, permisos, dinero, datos, contratos o producción.

## 8.6 Revisión independiente e intermodelo

Un segundo modelo puede usarse para detectar contradicciones, revisar arquitectura, cuestionar supuestos, generar casos negativos y verificar cobertura.

**Limitación.** La coincidencia entre dos modelos no constituye prueba suficiente. Debe complementarse con fuentes, tests, reglas, evidencia operativa, revisión humana o especialistas.

**Instrucción al revisor.** El agente revisor recibe instrucciones explícitas de no confirmar automáticamente, identificar riesgos, separar hechos de supuestos, proponer soluciones y registrar divergencias.

**Prohibición de consenso artificial.** No se orienta a varios agentes hacia la misma respuesta para luego presentar la coincidencia como validación independiente.

---

# 9. Gobierno de agentes de IA

## 9.1 Niveles de autonomía

La autonomía se otorga **por proyecto, ambiente y tipo de acción**. No se hereda.

**Los niveles son un techo, no una concesión.** A0–A4 definen el máximo que MB-PDS permite otorgar; no obligan a otorgarlo, y no autorizan nada por sí solos. Cualquier regla de rango superior en §2.2 —una decisión aprobada, una obligación contractual, una especialización sectorial registrada— puede fijar un techo más bajo en su ámbito, y ese techo se aplica sin que exista contradicción con esta sección.

En concreto: donde rija una regla de aprobación paso a paso, el proyecto opera en A1 con independencia de lo que este catálogo permita. No es una excepción ni requiere registrarse como tal. Es el techo funcionando.

**A0 — Consulta.** Explicar, analizar, comparar y proponer. No modifica archivos ni sistemas.

**A1 — Preparación.** Redactar documentos, generar propuestas, crear borradores, preparar código no aplicado, producir planes. Todo resultado requiere revisión antes de incorporarse.

**A2 — Ejecución reversible controlada.** Crear archivos nuevos, editar ramas o entornos no productivos, ejecutar pruebas, refactorizar dentro de alcance, aplicar cambios reversibles. Debe mantener trazabilidad, explicar cambios materiales y no modificar decisiones aprobadas sin señalarlo.

**A3 — Ejecución operativa autorizada.** Merges bajo reglas, despliegues a development o staging, migraciones no destructivas probadas, generación de releases candidatos, automatizaciones operativas controladas. Requiere límites explícitos, validaciones automáticas, rollback, logs y autoridad concedida.

**A4 — Automatización supervisada en producción.** Solo para acciones repetibles, observables, reversibles o recuperables, con reglas deterministas y aprobadas previamente: health checks, escalamiento de alertas, tareas de mantenimiento aprobadas, generación de reportes, activación de procesos operativos acotados.

**A4 no autoriza** cambiar arquitectura, aprobar releases propios ni ajenos, asumir gastos, modificar permisos críticos, realizar acciones legales, publicar comunicaciones reputacionales ni tomar decisiones estratégicas.

## 9.2 Autonomía por ambiente

| Acción | Development | Staging | Production |
|---|---|---|---|
| Leer y analizar | A0–A4 | A0–A4 | A0–A4, con los controles de datos del Anexo C.7 |
| Crear documentos | A1–A4 | A1–A4 | Solo repositorio o documentación controlada |
| Modificar código | A2–A4 | A2–A4 | No directamente; vía release aprobado |
| Migración no destructiva | A2 | A3 | A3/A4 solo si preaprobada |
| Migración destructiva | Propuesta y prueba | Ensayo | Aprobación humana obligatoria, segunda firma |
| Despliegue | A2/A3 | A3 | A3/A4 bajo gate, con GO/NO-GO humano |
| Permisos | Pruebas | Pruebas | Aprobación especializada, segunda firma |
| Secretos | No exponer | Gestión controlada | Gestión controlada y auditada, segunda firma |

## 9.3 Registro de autonomía

Toda concesión de autonomía **A2 o superior** se registra en `AI_AUTONOMY_REGISTER.md` (plantilla P11). Es obligatorio en todo perfil Profundo, con independencia del nivel.

Sin registro, la regla de no herencia es inverificable: no hay forma de responder qué autonomía tenía un agente cuando ejecutó una acción.

**Concesión.** A2 la aprueba el responsable técnico. **A3 y A4 las aprueba el Decision Owner**, con fecha de expiración explícita.

**Expiración.** Toda concesión A3 o A4 expira por fecha, por fin de proyecto o por cambio de ambiente, lo que ocurra primero. La renovación es explícita, nunca tácita.

## 9.4 Trazabilidad de acciones de agentes

Los eventos auditables incluyen **acción ejecutada por agente de IA con nivel A2 o superior**.

Cuando el actor sea un agente, el evento de auditoría registra además de los campos generales:

- `actor_type`: `human` | `service` | `agent`
- `agent_id`
- `model` y versión o identificador de configuración
- `autonomy_level`
- `grant_id` de la concesión vigente
- humano responsable de la concesión

Sin estos campos, un postmortem no puede atribuir una acción ejecutada por un agente, y la línea de tiempo que §12.7 exige queda incompleta.

## 9.5 GO/NO-GO de producción

> El GO/NO-GO de producción lo emite siempre una persona identificada con autoridad de release. Ningún agente de IA puede emitirlo, en ningún nivel de autonomía, para ningún release, propio o ajeno.

Un agente puede preparar el release candidate, ejecutar el despliegue autorizado y verificar la salud posterior. No puede autorizar el paso.

## 9.6 Modelos y prompts como dependencias

Los modelos de IA, sus versiones o identificadores, y los prompts de sistema o skills asociados **forman parte del inventario de dependencias** del proyecto y se tratan como dependencia versionada (Anexo F).

Un cambio de modelo del proveedor se registra como evento relevante del proyecto. Sin esto, un cambio en el comportamiento del implementador es indetectable y no correlacionable con la calidad de los entregables.

## 9.7 Regeneración de artefactos

Un artefacto en estado `APPROVED` o `ACTIVE` **no puede regenerarse automáticamente**. Una regeneración produce una nueva versión en estado `DRAFT` que requiere aprobación explícita para reemplazar a la vigente.

La razón es que la alternativa —"revisión cuando el cambio sea material"— deja que el propio agente califique la materialidad de su propio cambio, que es la autoevaluación que §8.3 prohíbe.

## 9.8 Handoff entre agentes

El agente emisor transfiere contexto, decisiones, restricciones, fuentes, estado y autorización, distinguiendo explícitamente hechos, decisiones aprobadas, propuestas, hipótesis, opiniones y elementos descartados.

El receptor **no debe** reinterpretar silenciosamente, asumir que un borrador está aprobado, repetir preguntas ya respondidas, ni iniciar implementación sin verificar fase, gate y autonomía vigente.

**Recibir contexto no concede autoridad.** El handoff no permite modificar producción, cambiar decisiones, ampliar alcance ni cerrar gates.

---

# 10. Evidencia

## 10.1 Definition of Evidence

Establece qué prueba mínima debe existir para considerar una afirmación verificada.

**Ligero.** Checklist, captura, prueba manual, demo, log, aceptación. Identifica versión, responsable, resultado y fecha.

**Estándar.** Casos, resultados, ambiente, pruebas automatizadas o manuales, defectos, revisión y vínculo con los criterios de aceptación.

**Profundo.** Además: trazabilidad, evidencia reproducible, logs, reportes, reconciliación, seguridad, restauración, aprobación independiente o control equivalente, y riesgo residual.

## 10.2 Evidencia no suficiente por sí sola

No constituye evidencia completa:

- "Claude dijo que funciona"
- "se ve bien"
- "no apareció error"
- "probé una vez"
- "la lógica parece correcta"
- "dos modelos coincidieron"

## 10.3 Regla de suficiencia

Una afirmación como *"RLS está correcto"* no es evidencia. Una evidencia válida indica políticas, actores, tenants, casos permitidos, casos denegados, ambiente, resultado y revisión.

## 10.4 Proporcionalidad

El nivel de evidencia depende del riesgo. Una mejora visual se valida con revisión visual. Un cálculo financiero requiere datos, casos y reconciliación.

## 10.5 Estados de resultado de prueba

`PASS` · `PASS_WITH_KNOWN_ISSUES` · `FAIL` · `BLOCKED` · `NOT_RUN` · `NOT_APPLICABLE`

Un `PASS_WITH_KNOWN_ISSUES` enlaza defectos, severidad, responsable, riesgo, aceptación y plan.

---

# 11. Artefactos

## 11.1 Principio

Todo artefacto debe responder qué decisión habilita, qué riesgo controla, quién lo usa y cuándo debe actualizarse. Si no hay respuesta clara, se combina, se simplifica o se elimina.

## 11.2 Una fuente, múltiples usos

La misma información se reutiliza en gates, manifest, arquitectura, pruebas y handoffs, **sin copiar versiones divergentes**. Los artefactos pueden consolidarse en un mismo archivo si cada sección es identificable, existe control de versión, no se pierde trazabilidad y no se mezclan decisiones vigentes con borradores.

## 11.3 Artefacto canónico y equivalencia

Un artefacto canónico es la representación reconocida como fuente de verdad para una responsabilidad. Puede implementarse en una herramienta equivalente si preserva estructura mínima, trazabilidad, permisos, vigencia y portabilidad.

**No coexisten dos artefactos canónicos para la misma responsabilidad** sin jerarquía, sincronización o decisión explícita.

## 11.4 Matriz de artefactos por perfil

Leyenda: `O` obligatorio · `C` condicional · `I` integrado en otro documento · `N` normalmente no requerido. La condicionalidad se expresa en columna propia, nunca en el símbolo.

| Artefacto | Ligero | Estándar | Profundo | Condición de obligatoriedad |
|---|:---:|:---:|:---:|---|
| `PROJECT_SEED.md` | I | O | O | — |
| Definición del producto | I | O | O | — |
| Alcance, exclusiones y criterios de éxito | I | O | O | — |
| Criterio de detención | N | O | O | Obligatorio desde G1 en Estándar y Profundo |
| `ARCHITECTURE.md` | I | O | O | — |
| `MODULE_MANIFEST.md` (lite o completo) | C | C | O | Obligatorio cuando el componente posee datos propios, expone interfaz consumida por otro, o tiene responsable operativo distinto. Lite para módulos internos; completo para aplicaciones independientes, servicios compartidos y módulos interoperables |
| Modelo de dominio | N | C | O | Obligatorio con más de un dominio o reglas de negocio complejas |
| Modelo de datos / ERD | I | C | O | Obligatorio cuando existan datos propios persistentes |
| `AI_AUTONOMY_REGISTER.md` | C | C | O | Obligatorio al conceder A2 o superior, y siempre en Profundo |
| Registro de decisiones | I | O | O | — |
| Backlog priorizado | C | O | O | Obligatorio con más de una vertical slice |
| Historias o casos de uso | C | O | O | — |
| Criterios de aceptación | O | O | O | Siempre |
| Matriz de roles y permisos | C | C | O | Obligatorio con más de un rol o con tenancy |
| Threat model | N | C | O | Obligatorio con datos sensibles, exposición externa o tenancy |
| Revisión legal o compliance | C | C | C | Según la tabla de activación §7.8 |
| Plan de pruebas | I | O | O | — |
| Pruebas de contrato | N | C | O | Obligatorio cuando el componente integra con otro |
| Plan de migración | C | C | O | Obligatorio siempre que exista migración de datos, en cualquier perfil |
| Plan de piloto | C | C | O | Obligatorio siempre que exista piloto |
| Plan de release | I | O | O | Obligatorio siempre que se despliegue |
| Plan de rollback | I | O | O | Obligatorio siempre que se despliegue. Ensayado antes del primer G8 en Estándar y Profundo |
| Runbook | C | O | O | Obligatorio siempre que quede en operación. Versión breve admisible en Estándar simple |
| Plan de observabilidad | C | O | O | — |
| Backup y restauración | C | O | O | Obligatorio con datos persistentes propios |
| RPO y RTO | C | C | O | Obligatorio cuando la criticidad operacional sea Crítica o Esencial, en cualquier perfil |
| Plan de incidentes | N | C | O | Obligatorio siempre que esté en producción con usuarios |
| Capacitación | N | C | C | Obligatorio cuando cambie un proceso operativo de personas |
| `PROJECT_INDEX.md` | I | O | O | En Ligero se integra en `PROJECT.md` |
| `D8_LITE.md` | C | O | O | Obligatorio al pausar, cambiar de agente o hacer handoff |
| Registro de deuda | C | O | O | — |
| Registro de riesgos | I | O | O | — |
| Informe de cierre | I | O | O | — |

## 11.5 Estructura de carpetas

```text
PROJECT_ROOT/
├── 00_GOVERNANCE/
│   ├── PROJECT_INDEX.md
│   ├── PROJECT_SEED.md
│   ├── MBPDS_CLASSIFICATION.md
│   ├── D8_LITE.md
│   ├── AI_AUTONOMY_REGISTER.md
│   ├── TEMPLATE_REGISTRY.md
│   ├── DECISIONS/          · ADR/
│   ├── GATES/              · RISKS/
│   ├── CHANGES/            · EXCEPTIONS/EXCEPTION_REGISTER.md
│   └── HANDOFFS/HANDOFF_RECORD.md
├── 01_DEFINITION/
│   ├── PRODUCT_DEFINITION.md   · SCOPE_BASELINE.md
│   ├── NON_GOALS.md            · SUCCESS_METRICS.md
│   ├── STAKEHOLDER_MAP.md      · BUSINESS_CASE.md
├── 02_ARCHITECTURE/
│   ├── ARCHITECTURE.md         · DOMAIN_MODEL.md
│   ├── DATA_MODEL.md           · DATA_DICTIONARY.md
│   ├── THREAT_MODEL.md         · ACCESS_CONTROL_MATRIX.md
│   ├── INTEGRATION_MAP.md
│   ├── MODULES/<module_id>/MODULE_MANIFEST.md
│   └── CONTRACTS/{apis,events,webhooks,schemas}/
├── 03_FUNCTIONAL_DESIGN/
├── 04_BUILD/
├── 05_VALIDATION/
├── 06_RELEASE_PILOT/
├── 07_OPERATIONS/
├── 08_CLOSURE/
└── 99_ARCHIVE/
```

`02_ARCHITECTURE/CONTRACTS/` es la **única** ubicación canónica de contratos. `MODULES/<module_id>/` soporta múltiples módulos por proyecto.

**Proyectos Ligeros** pueden usar cuatro archivos, más el addendum de cliente cuando lo haya:

```text
PROJECT_ROOT/
├── PROJECT.md            # definición, diseño, alcance, clasificación, estado
├── DECISIONS.md          # decisiones y riesgos
├── TEST_AND_RELEASE.md   # pruebas, evidencia, release y rollback
├── D8_LITE.md
├── ADDENDUM_CLIENTE.md   # solo si hay cliente externo
└── ARCHIVE/
```

## 11.6 Convenciones de nombres

| Elemento | Formato | Ejemplo |
|---|---|---|
| Proyecto | `PROJECT_CODE` | `FINOS`, `PRIMEOPS`, `DBRAIN`, `MBHUB` |
| Documento **fuera de control de versiones** | `PROJECTCODE_NOMBRE_vMAJOR.MINOR_ESTADO.md` | `FINOS_ARCHITECTURE_v0.3_REVIEW_CANDIDATE.md` |
| Documento **en un repositorio git** | Nombre estable, sin versión | `ARCHITECTURE.md` |
| Registro | `PROJECTCODE-TIPO-AÑO-SECUENCIA` | `FINOS-DEC-2026-0001` |
| Módulo | `DOMINIO-SECUENCIA` | `CORE-01`, `FIN-03` |
| Contrato | `PROVEEDOR.CONTRATO.VERSION` | `finance-os.invoice-issued.v1` |

Tipos de identificador: `DEC`, `ADR`, `RISK`, `DEBT`, `CHANGE`, `GATE`, `INC`, `ISSUE`, `REL`, `PILOT`, `EXC`, `REQ`, `US`, `TEST`, `GRANT`.

**Versionado.** Semantic Versioning para contratos, APIs, eventos y código. Para documentos: `v0.x` en definición y validación, `v1.0` para la primera versión estable, incremento menor para cambios compatibles y mayor para cambios estructurales.

**Dónde vive la versión.** Fuera de un repositorio, en el nombre del archivo, porque no hay otro sitio. **Dentro de un repositorio git, en el front matter y en la etiqueta** — nunca en el nombre. Un nombre con versión obliga a renombrar el archivo en cada incremento, lo que rompe todos los enlaces que apuntaban a él y convierte el diff en un borrado más un alta, perdiendo la historia de la línea. El historial lo lleva git, y lo lleva mejor que una carpeta de versiones anteriores.

## 11.7 Metadatos

```yaml
---
document_id:      project_id:       title:
version:          status:           owner:
approver:         current_phase:    related_gate:
created_at:       updated_at:
supersedes:       superseded_by:
source_of_truth:  classification:
---
```

Obligatorios en **Ligero**: título, fecha, estado, responsable. En **Estándar**: además ID, versión, propietario, actualización y proyecto. En **Profundo**: además aprobador, fase, gate, sustituciones, clasificación y fuente.

Fechas en formato ISO `YYYY-MM-DD`. Los estados pertenecen a las taxonomías declaradas en §12.9; no se inventan por archivo.
---

# 12. Gobierno del proyecto

## 12.1 Fuente única de verdad

Todo proyecto declara una fuente principal y vigente de verdad. No implica que toda la información viva en un solo archivo, sino que debe existir una estructura oficial que permita determinar cuál es el estado vigente, qué documentos están aprobados, qué decisiones prevalecen, qué versión está activa, qué se está construyendo, qué está pendiente y cuál es la siguiente acción.

**Regla de vigencia.** Cada referencia indica archivo, versión, estado y fecha de aprobación. Un documento no se considera vigente solo por ser el más reciente cronológicamente.

**Prohibiciones.** No se mantienen varias fuentes contradictorias sin jerarquía; no se usan mensajes aislados como única evidencia de una decisión; no se declara vigente un prototipo no aprobado; **no se permite que un agente escoja silenciosamente entre documentos incompatibles**.

El artefacto canónico es `PROJECT_INDEX.md` (plantilla P3), obligatorio en Estándar y Profundo, integrado en `PROJECT.md` en Ligero.

## 12.2 Estados del proyecto

`IDEA` · `CANDIDATE` · `FRAMING` · `APPROVAL_REQUIRED` · `EXPERIMENT` · `ACTIVE` · `BLOCKED` · `PAUSED` · `PILOT` · `PRODUCTION` · `MAINTENANCE` · `CLOSING` · `CLOSED` · `ARCHIVED` · `RETIRED` · `REJECTED`

`EXPERIMENT` se incorpora en v0.2: una iniciativa aprobada, acotada, reversible, con criterio de término y sin compromiso de continuidad. Antes se registraba como `ACTIVE`, indistinguible de un proyecto comprometido, lo que distorsionaba las métricas de gobierno.

`BLOCKED` no se usa para falta general de avance: debe existir un bloqueante específico registrado.

Todo cambio de estado registra estado anterior, estado nuevo, motivo, fecha, responsable, condiciones y próxima acción.

## 12.3 Gestión de alcance

**Baseline.** Aprobado G1, el proyecto tiene una baseline con objetivos, capacidades incluidas, exclusiones, restricciones, supuestos, métricas y criterios de éxito.

**No objetivos.** Capacidades deliberadamente excluidas. Cada una indica capacidad excluida, motivo, horizonte posible, dependencia y condición de reconsideración. Solo se incorporan mediante solicitud de cambio aprobada.

**Criterio de detención.** Desde G1, en Estándar y Profundo, se declara al menos una condición explícita bajo la cual el proyecto no continúa. Sin criterio de abandono definido de antemano, la decisión de cancelar se toma siempre contra la inversión ya realizada.

**Núcleo primero.** La prioridad es `NÚCLEO → USABLE → EXTRAS`. Las capacidades Extra no desplazan integridad, seguridad, operación, pruebas ni finalización del núcleo.

**Congelamiento por release.** Antes de F5, cada release candidate tiene alcance congelado. Los cambios posteriores se limitan a defectos, bloqueantes, seguridad, cumplimiento o decisiones expresamente aprobadas.

**Trigger de expansión excesiva.** Se activa cuando el alcance crece materialmente, aparecen varios dominios nuevos, aumenta la duración o el costo, se incorporan integraciones no previstas, o el MVP deja de ser reconocible. Exige congelar la incorporación, registrar las ideas, revisar F0 y decidir si corresponde nuevo proyecto, módulo, release o backlog.

**Backlog, parking lot y rechazados** se gestionan separadamente. Las ideas rechazadas conservan razón, fecha, decisión y condición de reapertura, para no reabrir discusiones sin información nueva.

Estados de elemento de backlog: `CAPTURED` · `NEEDS_REVIEW` · `READY` · `PLANNED` · `IN_PROGRESS` · `BLOCKED` · `DONE` · `DEFERRED` · `PARKING_LOT` · `REJECTED` · `CANCELLED`

## 12.4 Solicitudes de cambio

Una solicitud de cambio es obligatoria cuando el cambio altera una decisión aprobada, incorpora una capacidad material, cambia una fuente de verdad, modifica permisos, afecta datos, introduce una dependencia, altera una API o evento, cambia el modelo comercial, o reabre un gate.

**Cambios menores** se tratan sin documento separado si son reversibles, no alteran decisiones, no afectan contratos, no cambian riesgos y quedan trazados en issue, PR o registro equivalente.

**Cambios urgentes** pueden ejecutarse con proceso abreviado ante incidente, vulnerabilidad, pérdida de operación o riesgo crítico. Después completan registro, revisión, causa, evidencia y acciones preventivas.

## 12.5 Decisiones, riesgos y deuda

### Decisiones

Toda decisión material debe poder reconstruirse: qué se decidió, por qué, quién decidió, qué alternativas existían, qué evidencia se utilizó, qué impacto produce y si sigue vigente.

`DEC` para negocio, producto, alcance, operación, riesgo, prioridad o gobierno. `ADR` para arquitectura, datos, seguridad, integración, tecnología, infraestructura y contratos.

Estados: `PROPOSED` · `UNDER_REVIEW` · `APPROVED` · `APPROVED_WITH_CONDITIONS` · `REJECTED` · `SUPERSEDED` · `DEPRECATED` · `REOPENED`

Una decisión sustituida **no se elimina**: cambia a `SUPERSEDED` y enlaza la nueva. Una decisión refinada o ampliada **no cambia de estado**; se anota la decisión que la refina. Toda decisión temporal indica vigencia, condición de término, riesgo aceptado y revisión.

### Riesgos

Un riesgo es un evento incierto que puede afectar valor, alcance, tiempo, costo, seguridad, datos, operación, reputación, cumplimiento o continuidad.

Se evalúa con categorías explicables: probabilidad baja/media/alta; impacto bajo/medio/alto/crítico; exposición controlada/relevante/alta/inaceptable; reversibilidad alta/media/baja. Tratamientos: evitar, reducir, transferir, aceptar, experimentar, monitorear o detener.

**Todo riesgo alto o crítico aceptado** indica Decision Owner, motivo, duración, compensaciones y trigger de reapertura. **Un riesgo relevante sin responsable constituye bloqueante.**

Los gates no eliminan riesgos: verifican que estén identificados, tratados, asignados y aceptados correctamente.

### Deuda

La deuda es una diferencia conocida entre el estado actual y el estado necesario. No toda deuda es un error: puede ser una decisión consciente si es visible, se conoce su costo, existe responsable y no compromete un riesgo inaceptable.

Tipos: técnica, arquitectónica, funcional, de datos, de seguridad, documental, operacional y metodológica.

Estados: `IDENTIFIED` · `ACCEPTED` · `PLANNED` · `IN_PROGRESS` · `BLOCKED` · `RESOLVED` · `WONT_FIX` · `SUPERSEDED`

**Deuda bloqueante.** No se traslada a producción deuda que comprometa acceso cruzado, pérdida de datos, integridad financiera, cumplimiento, rollback o seguridad crítica.

Los productos operativos reservan capacidad para mantenimiento, actualización, pruebas, documentación y reducción de deuda.

### Cadencia mínima de revisión

Adicional a los disparadores por evento —antes de cada release relevante, después de incidentes, en G9 y en revisiones operativas—:

| Perfil | Cadencia mínima de revisión de riesgos y deuda |
|---|---|
| Ligero | Al cierre de fase o de proyecto, lo que ocurra primero |
| Estándar | Trimestral |
| Profundo | Mensual |

La revisión puede resolverse en minutos si no hay cambios. Su función es que un proyecto en construcción larga no pase meses sin que ningún disparador se active.

## 12.6 Excepciones metodológicas

Una excepción permite apartarse de una regla MB-PDS sin modificar el estándar general. Indica regla afectada, motivo, alcance, duración, riesgo, compensación, responsable, aprobación y condición de cierre.

**Autoridad de aprobación:**

| Materia de la excepción | Aprueba |
|---|---|
| Seguridad, datos, tenancy o producción | Decision Owner |
| Cualquier otra regla | Responsable técnico, con registro en `EXCEPTION_REGISTER.md` |

**Excepciones permanentes.** Una excepción recurrente se evalúa como cambio de estándar, perfil especializado o deuda metodológica. No se mantiene como práctica.

**Prohibición.** No se utilizan excepciones para ocultar falta de tiempo, falta de responsable, riesgo no aceptado o incumplimiento conocido.

## 12.7 Issues, defectos, incidentes y problemas

**Issue** — asunto que requiere análisis o acción. **Defecto** — comportamiento que incumple requisito, criterio, contrato, regla o expectativa aprobada. **Incidente** — evento que afecta o amenaza disponibilidad, seguridad, integridad, operación o usuarios. **Problema** — causa subyacente de uno o más incidentes.

### Severidad y respuesta

Valores por defecto, ajustables por proyecto en el `SUPPORT_MODEL.md`:

| Severidad | Descripción | Primera respuesta objetivo | Responsable | Postmortem |
|---|---|---|---|---|
| **SEV-1** | Interrupción crítica, pérdida o exposición material, impacto amplio | Inmediata **si hay turno declarado** con responsable primario y respaldo. Sin turno declarado, dentro de un horario extendido explícito (DEC-151) | Responsable operativo, con Decision Owner informado | Obligatorio |
| **SEV-2** | Función crítica degradada o riesgo alto con alcance limitado | Mismo día hábil | Responsable operativo | Obligatorio |
| **SEV-3** | Impacto moderado, workaround disponible | Siguiente día hábil | Soporte | Opcional |
| **SEV-4** | Impacto bajo o cosmético | Siguiente ciclo de trabajo | Soporte | No |

Los tiempos son cualitativos de forma deliberada: no se inventan objetivos numéricos sin necesidad, datos, capacidad y costo. Un compromiso de guardia que el equipo no pueda sostener se declara explícitamente como riesgo, no como estándar.

### Respuesta a incidentes

Detectar → clasificar → contener → comunicar → recuperar → verificar → investigar → corregir → aprender → actualizar Digital Brains y MB-PDS cuando corresponda.

Prioridad durante el incidente: `SEGURIDAD → CONTENCIÓN → INTEGRIDAD → RECUPERACIÓN → COMUNICACIÓN → CAUSA RAÍZ → MEJORA`.

**Postmortem** obligatorio en SEV-1 y SEV-2, sin búsqueda de culpables (plantilla P13). Un incidente relevante evalúa si requiere nueva regla, nuevo test, cambio arquitectónico, actualización de runbook, cambio de gate, capacitación o automatización.

## 12.8 Bloqueos, pausa, cancelación y cierre

**Bloqueo.** Impide avanzar con seguridad o utilidad. Registra descripción, impacto, responsable, acción necesaria, fecha y escalamiento. Se escala cuando afecta un gate, excede el plazo acordado, compromete el release, aumenta el riesgo o requiere autoridad superior.

**Pausa.** No es abandono. Antes de pausar se registra estado, motivo, fase, gate, trabajo completado, bloqueantes, riesgos, artefactos vigentes, fecha o trigger de revisión y próxima acción de reactivación. Se asegura código versionado, datos protegidos, ambientes controlados, secretos vigentes o revocados, costos suspendidos y handoff.

**Cancelación** se aplica a un proyecto aprobado que no continuará. **Rechazo** a una iniciativa que no fue aprobada. Ambos registran razón, inversión realizada, activos reutilizables, datos, contratos, aprendizajes, deuda y obligaciones pendientes. No se mantiene un proyecto artificialmente activo para evitar reconocer su cancelación.

**Cierre.** Formaliza que la etapa de proyecto terminó; no necesariamente que el producto deja de operar. Un proyecto puede cerrar cuando los entregables fueron aceptados, los gates aplicables cerraron, la operación tiene propietario, la documentación está vigente, la deuda está registrada, los riesgos residuales aceptados, el conocimiento transferido y la siguiente etapa definida.

**Archivo.** Conserva documentos vigentes y superseded, decisiones, arquitectura, contratos, código, releases, incidentes, datos o referencias, cierre y aprendizajes. Debe permitir que otra persona comprenda qué era, cómo funcionaba, por qué se decidió y qué ocurrió. **No se archivan secretos activos.**

## 12.9 Índice de taxonomías de estado

Todas las taxonomías de estado de MB-PDS, en un solo lugar. Los estados no se inventan por archivo.

| Taxonomía | Definida en | Aplica a |
|---|---|---|
| Estado de proyecto | §12.2 | El proyecto como conjunto |
| Estado de gate | §7.2 | Cada instancia de gate, con su alcance |
| Estado de decisión | §12.5 | DEC y ADR |
| Estado de elemento de backlog | §12.3 | Ítems del backlog |
| Hito de versión de MB-PDS | §14.7 | La metodología como documento. `VALIDATED DRAFT` y `ACTIVE / NORMATIVE` son **hitos**, no estados documentales: el `status` del archivo sigue siendo uno de §11.7 |
| Estado de deuda | §12.5 | Ítems del Debt Register |
| Resultado de prueba | §10.5 | Ejecuciones de prueba |
| Estado documental | §11.7 | Documentos: `DRAFT` · `REVIEW_CANDIDATE` · `APPROVED` · `ACTIVE` · `SUPERSEDED` · `DEPRECATED` · `ARCHIVED` |
| Resultado de release | Anexo E.4 | `SUCCESS` · `SUCCESS_WITH_ISSUES` · `ROLLED_BACK` · `FAILED` |
| Go/no-go | Anexo E.4 | `GO` · `GO_WITH_CONDITIONS` · `NO_GO` · `ROLLBACK_PREPARED` · `DEFERRED` |
| Decisión de piloto | Anexo E.5 | `ADVANCE` · `EXTEND` · `REDUCE_SCOPE` · `REWORK` · `PAUSE` · `CLOSE` |

**El estado de fase se deriva de sus gates y no constituye taxonomía independiente.** Una fase está activa mientras alguno de sus gates permanezca abierto o condicionado; completa cuando todos sus gates aplicables estén aprobados y sus criterios de salida satisfechos.

En perfil **Ligero** solo son obligatorias las taxonomías de estado de proyecto y de resultado de gate. Las demás son opcionales.

## 12.10 Métricas de gobierno

MB-PDS puede medir cambios de alcance después de G1, gates reabiertos, condiciones arrastradas, deuda creada y resuelta, incidentes, tiempo bloqueado, **decisiones identificadas en retrospectiva sin DEC o ADR previo**, documentos desactualizados, handoffs fallidos, retrabajo y proyectos sin responsable.

Estas métricas no se usan para castigar la reapertura legítima. Su función es detectar mala definición, arquitectura insuficiente, falta de continuidad o burocracia improductiva.

---

# 13. Continuidad y transferencia

## 13.1 Tres artefactos, no seis

v0.2 reduce los artefactos de continuidad a tres, más un procedimiento. La versión anterior tenía seis con solapamiento no jerarquizado, lo que garantizaba que el receptor de un handoff leyera el que le pasaran y no el vigente.

| Artefacto | Función | Naturaleza |
|---|---|---|
| `PROJECT_INDEX.md` | Estado durable y jerarquía de fuentes. **Único lugar donde vive el estado.** | Se mantiene |
| `D8_LITE.md` | Snapshot operativo de reanudación. Enlaza al Index, no lo duplica. | Se regenera |
| `HANDOFF_RECORD.md` | Registro del evento de transferencia. | Se acumula |
| *Context Pack* | **Procedimiento**, no artefacto: Project Index vigente + D8-lite + lista de documentos que el receptor debe leer + instrucciones de §13.4. Se genera en el momento del handoff y no se mantiene. | Se genera |

`SESSION_LOG.md` y `CURRENT_STATE.md` quedan eliminados del catálogo. En perfil Ligero, `PROJECT.md` cumple la función de estado actual.

## 13.2 D8-lite

Se utiliza al finalizar una sesión relevante, al cambiar de modelo o de agente, al realizar handoff, al pausar, al cerrar un bloque y antes de una interrupción prolongada. Plantilla P4.

**Regla de exactitud.** No reemplaza la documentación completa. Enlaza fuentes; no resume decisiones de forma que cambie su significado.

**Próxima acción exacta.** Debe ser ejecutable.

Incorrecto: `Continuar con el proyecto.`
Correcto: `Abrir ARCHITECTURE_v0.3, resolver ADR-2026-0007 y actualizar el modelo de tenancy antes de reabrir G2.`

## 13.3 Cuándo generar un Context Pack

Cuando cambia el agente principal, cambia el equipo, se inicia una nueva fase, existe pausa prolongada, o el proyecto es Profundo.

## 13.4 Instrucciones al receptor

El receptor de un handoff verifica fuentes, señala contradicciones, declara supuestos y confirma el siguiente paso antes de ejecutar acciones materiales.

**Recibir contexto no concede autoridad** para modificar producción, cambiar decisiones, ampliar alcance ni cerrar gates. La autonomía de un agente receptor es la que conste en el `AI_AUTONOMY_REGISTER`, no la que tuviera el emisor.

## 13.5 Handoff entre equipos humanos

Contenido mínimo: objetivo, estado, alcance, responsables, documentos, accesos, ambientes, releases, riesgos, soporte y próxima acción.

La transferencia operacional no está completa hasta que el nuevo responsable pueda operar, diagnosticar, recuperar, desplegar o escalar, y acceder a la documentación.

**Conocimiento tácito.** Los procedimientos que solo conoce una persona se documentan, se automatizan o se transfieren.

## 13.6 Retorno de conocimiento a Digital Brains

Cada proyecto produce aprendizaje reutilizable. Se evalúan para retorno: decisiones, patrones, errores, reglas, plantillas, métricas, riesgos, arquitectura, procesos y preferencias de trabajo.

**Un aprendizaje no se convierte automáticamente en regla global.** Debe demostrar repetición o valor, revisarse, declarar alcance y aprobarse.

```markdown
## Aprendizajes para Digital Brains
- Aprendizaje:
- Evidencia:
- Alcance:
- Recomendación:
- Destino:
- Estado de aprobación:
```

---

# 14. Gobierno del propio MB-PDS

## 14.1 Propiedad y mantenimiento

**Propietario metodológico.** Designado por la dirección de la agencia. Aprueba los cambios que alteran controles. Consta en el front matter de esta versión y en el Decision Register.
**Custodia conceptual.** Digital Brains / Cerebros Digitales.
**Mantenedor documental.** Designado. Ejerce la autoridad editorial de §14.2 (DEC-122).
**Canal de propuestas.** Cualquier equipo puede proponer un cambio mediante Change Request. Las propuestas se resuelven **en lote con cadencia declarada**, no una a una, para que el mantenedor no se convierta en cuello de botella (DEC-140).

**Coincidencia de roles.** Cuando propietario metodológico y mantenedor documental sean la misma persona, no existe separación entre quien edita y quien aprueba, y se aplican los controles compensatorios de §8.4:

1. **Control automatizado.** El validador estructural se ejecuta antes de publicar cualquier versión y su resultado se conserva como evidencia. Quien edita el documento no modifica el validador en el mismo cambio.
2. **Regla de duda.** Todo cambio que toque una frase normativa pasa por Change Request, aunque parezca editorial. Si hay duda sobre si un cambio es editorial, no lo es.
3. **Trazabilidad posterior.** Los cambios ejercidos como editoriales se registran con fecha, alcance y motivo, de forma que un mantenedor futuro pueda auditarlos.
4. **Caducidad.** La coincidencia se declara provisional, con condición de término explícita. No es un estado permanente.

## 14.2 Autoridad del mantenedor

**Puede ejecutar sin Change Request:** correcciones editoriales, renumeración, unificación de taxonomías ya decididas, actualización de plantillas que no cambien el significado de un control, e incorporación de referencias cruzadas.

**Requiere Change Request, DEC y aprobación del Decision Owner:** crear o eliminar un control, cambiar la obligatoriedad de un artefacto o gate, modificar límites de autonomía, y alterar la jerarquía documental.

## 14.3 Cadencia de revisión

Al cierre de cada piloto, y tras cada incidente SEV-1 o SEV-2 que produzca aprendizaje metodológico.

## 14.4 Compatibilidad entre versiones

Una nueva versión explica qué cambia, qué proyectos afecta, qué plantillas cambian y si requiere migración. Los proyectos pueden seguir una versión anterior durante un release activo si cambiar de versión genera riesgo innecesario.

## 14.5 Aplicación de MB-PDS a sí mismo

MB-PDS se somete a sus propias reglas. En particular:

- El riesgo de que su mantenedor sea también su autor está registrado como riesgo aceptado con propietario y control compensatorio, conforme a §12.5.
- La evaluación del piloto no la realiza únicamente quien redactó la metodología (§14.6).
- Ningún contenido normativo se duplica (§4.15).

## 14.6 Plan de validación

### Hipótesis

- **H1** — Los proyectos encuadrados con MB-PDS tendrán menos cambios materiales tardíos.
- **H2** — Los handoffs requerirán menos reconstrucción de contexto.
- **H3** — Los riesgos críticos se detectarán antes de producción.
- **H4** — Los artefactos proporcionales no aumentarán innecesariamente el tiempo total.
- **H5** — La arquitectura modular facilitará integración y evolución.

### Métricas

Cinco métricas instrumentables, una por hipótesis. **La línea base y el umbral se declaran antes de iniciar el piloto**; una línea base retrospectiva no es línea base. Detalle en `metodologia/METRICAS_PILOTO.md`.

| Hipótesis | Métrica |
|---|---|
| H1 | Número de cambios de alcance aprobados después de G1 |
| H2 | Tiempo hasta la primera acción productiva tras un handoff, medido con reloj |
| H3 | Hallazgos de seguridad o datos detectados antes de G6, frente a después |
| H4 | Horas dedicadas a artefactos MB-PDS como fracción del total del proyecto |
| H5 | Contratos rotos o accesos directos a datos ajenos detectados |

Cada hipótesis se clasifica como soportada, parcialmente soportada, no soportada o evidencia insuficiente, **contra el umbral preregistrado**.

### Secuencia

Se **recomienda arrancar por el Ligero**: su resultado calibra volumen y overhead antes de comprometer los siguientes. Los tres pueden ejecutarse en paralelo si cada uno lo lleva un equipo distinto (DEC-149). Las tres validaciones siguen siendo requisito de v1.0.

### Evaluador

La evaluación **no la realiza únicamente quien redactó la metodología**. Se admite una persona ajena a la redacción o un modelo con brief no confirmatorio equivalente al de la revisión externa de v0.1.

## 14.7 Criterios de versión

**La versión vigente → `VALIDATED DRAFT`** cuando se complete el piloto Ligero con métricas preregistradas y evaluación independiente.

**v1.0 → `ACTIVE / NORMATIVE`** requiere: aplicación Ligera validada; aplicación Estándar validada; aplicación Profunda validada; revisión externa resuelta; Guía Simple alineada línea por línea; plantillas principales congeladas; jerarquía documental aprobada; mantenedor designado; repositorio oficial; plan de adopción; aprobación expresa del propietario metodológico; y fecha de entrada en vigencia.

## 14.8 Criterio de detención de la propia metodología

MB-PDS aplica a sí mismo su regla de valor marginal: **el trabajo de redacción se detiene cuando una corrección más ya no cambia materialmente el alcance, el riesgo, la prioridad ni la siguiente acción.**

A partir de ese punto, lo que queda por resolver solo lo responde el uso. Seguir puliendo sin usar es la forma metodológica del bucle que MB-PDS existe para evitar.
---

---

# 15. Obligatoriedad, verificación y cumplimiento

## 15.1 Qué significa que sea obligatoria

MB-PDS es la base obligatoria para el inicio de todo desarrollo de la agencia. Obligatoria significa tres cosas concretas, no una declaración de intenciones:

1. Todo proyecto **declara su perfil** y mantiene los artefactos mínimos que ese perfil exige.
2. Tres gates son **bloqueantes**: el proyecto no puede avanzar físicamente sin ellos.
3. Existe **quién verifica** y puede detener.

Lo que no significa: que todo gate frene el trabajo, que exista una autoridad central que audite cada proyecto, ni que el incumplimiento se sancione. Las tres cosas producirían cumplimiento aparente, que es el modo de fallo que §15.7 trata explícitamente.

## 15.2 Gates bloqueantes

| Gate | Bloquea | Por qué este y no otro |
|---|---|---|
| **G1 — Definición** | Empezar a construir | Construir sin problema, usuario, alcance y criterio de éxito definidos es la causa de retrabajo más cara y más frecuente |
| **G6 — Validación** | Liberar un release candidate | Es el punto donde la evidencia existe o no existe. Después ya es tarde |
| **G8 — Producción** | Desplegar a producción | Es la última frontera reversible a bajo costo |

En proyectos con cliente externo se añade **G-ACC — Aceptación del cliente**, también bloqueante, antes de G8 cuando hay entrega y antes del cierre cuando no hay despliegue (Anexo I.3).

**Los demás gates y checkpoints siguen siendo obligatorios**, pero no detienen el avance físico: su incumplimiento se detecta en revisión y se corrige. Tres puntos de bloqueo cubren el riesgo material —empezar sin definición, liberar sin validar, producir sin autorización— sin convertir la metodología en un peaje.

## 15.3 Revisor de Gate

**Quién.** Cualquier persona con perfil adecuado **que no haya participado en la implementación** del alcance evaluado (DEC-141). No es un rol dedicado ni un cargo: es una función que se ejerce por gate.

**Qué puede.** Aprobar, aprobar con condiciones, exigir retrabajo o detener el avance. La lista completa de resultados es la de §7.2.

**Qué no puede.** Cambiar el criterio. El Revisor verifica contra el checklist del gate; si considera que el criterio está mal, propone un cambio a MB-PDS por el canal de §14.1, no lo reinterpreta en el momento.

**Por qué distribuido y no centralizado.** Concentrar la verificación en una persona o comité produce dos efectos indeseados: se convierte en cuello de botella, y la metodología pasa a percibirse como control externo en lugar de como práctica del equipo. La contrapartida es que el checklist debe ser suficientemente objetivo para que dos revisores distintos lleguen al mismo resultado. **Si dos revisores discrepan sistemáticamente sobre un ítem, el problema es el ítem**, y se registra como fricción.

## 15.4 Se verifica evidencia, no existencia

Un gate no se aprueba porque el documento exista. Se aprueba porque la evidencia que el documento debe contener existe y es verificable según §10.

Ejemplos de lo que **no** pasa un gate:

- Un `PROJECT.md` completo con la columna de criterios de aceptación vacía.
- Un checklist con todas las casillas marcadas y ninguna evidencia enlazada.
- Un `NOT_APPLICABLE` sin motivo.
- Una prueba registrada como `PASS` sin indicar versión, ambiente ni resultado.
- Un rollback declarado posible sin haberse verificado.

Esta es la única defensa real contra el cumplimiento formal, y es la razón por la que los checklists de la Parte III piden evidencia enlazada y no confirmación.

## 15.5 Qué ocurre cuando un proyecto no cumple

**Se escala y se corrige. No se sanciona.**

| Situación | Qué ocurre |
|---|---|
| Gate bloqueante no cumplido | El proyecto no avanza. Se registra qué falta y la próxima acción exacta. No requiere justificación ante nadie: requiere completar lo que falta |
| Gate no bloqueante incumplido | Se registra como deuda metodológica con responsable y trigger de cierre. No detiene el trabajo |
| Incumplimiento reiterado del mismo control | Se escala al propietario metodológico. La primera hipótesis a evaluar **no** es indisciplina del equipo: es que el control no aporta valor proporcional o está mal formulado |
| Desacuerdo entre Revisor y equipo | Resuelve el Decision Owner del proyecto. Si el desacuerdo es sobre el criterio y no sobre el caso, se registra como propuesta de cambio |

Un régimen punitivo produce proyectos que se ven conformes y no lo están, que es peor que el incumplimiento visible: elimina la señal.

## 15.6 Registro de cumplimiento

Cada proyecto mantiene en su `PROJECT_INDEX.md` —o en `PROJECT.md` en perfil Ligero— el estado de sus gates. No hace falta nada más: el registro de cumplimiento de la agencia es la suma de esos estados, consultable desde el índice de cartera (§17).

No se crea un sistema de auditoría paralelo. Si el estado del proyecto está al día, el cumplimiento es observable sin preguntar.

## 15.7 Coste de la verificación

**El Revisor registra cuánto tardó en verificar cada gate bloqueante.** Un solo número, en el Gate Record.

No es burocracia añadida: es la señal que detecta el fallo más probable de un régimen obligatorio. Si verificar un gate cuesta más que construir lo que verifica, el problema es el gate y no quien lo verifica. Sin ese dato, esa conclusión tarda meses en aparecer y llega como frustración difusa en lugar de como observación corregible.

## 15.8 Fricción como artefacto obligatorio

Todo proyecto mantiene un registro de fricción metodológica: cada vez que MB-PDS hizo perder tiempo, obligó a algo que no aportaba, o resultó ambiguo.

| Fecha | Qué produjo fricción | Sección de MB-PDS | Qué se habría preferido |
|---|---|---|---|

Se entrega al cerrar el proyecto y alimenta el backlog de la siguiente versión.

**Un proyecto que no reporta ninguna fricción es una señal de alarma, no de éxito.** Lo más probable no es que la metodología haya sido perfecta, sino que no se esté usando o que nadie se sienta autorizado a decirlo.

---

# 16. Incorporación de personas

## 16.1 Qué lee alguien que se incorpora

En este orden, y nada más:

1. **`MB-PDS_AGENT_BRIEF`** (P15) — una página. Sirve igual para personas que para agentes.
2. **Parte I, núcleo normativo** — secciones 1 a 17.
3. El **anexo** correspondiente a su área de trabajo, cuando lo necesite.
4. Las **plantillas** de los artefactos que vaya a producir, en el momento de producirlos.

No se pide leer el documento completo. Nadie lo hace, y pedirlo produce la ficción de que se hizo.

## 16.2 Qué se exige antes de liderar un gate

Antes de ejercer como **Revisor de Gate** en un gate bloqueante, la persona debe haber leído la Parte I y el checklist del gate concreto, y haber participado como observador en al menos una verificación previa del mismo gate.

No existe certificación formal ni examen. La observación previa cumple la función y cuesta media hora.

## 16.3 Qué se exige antes de ser Decision Owner

Haber leído la Parte I y comprender qué decisiones no puede delegar: las de la lista irreducible de §8.4.3, el GO/NO-GO de producción (§9.5), la concesión de autonomía A3 o A4 (§9.3), y las excepciones sobre seguridad, datos, tenancy o producción (§12.6).

## 16.4 Riesgo de adopción a vigilar

MB-PDS fue redactado sin la participación de la mayoría de quienes deben aplicarlo. Ese origen no lo invalida, pero crea un riesgo específico: los equipos tienden a cumplir de forma, no de fondo, lo que no ayudaron a construir.

Mitigación mínima antes de declarar una versión obligatoria: que al menos dos personas de equipos distintos lean la Parte I y registren dónde estorba. No para votar el contenido, sino para detectar lo que desde dentro no se ve. Su fricción entra directamente en §15.8.

---

# 17. Cartera de proyectos

## 17.1 Alcance de esta sección

MB-PDS gobierna **un proyecto**. Con varios proyectos simultáneos hace falta además una vista transversal mínima. Esto no es una metodología de portafolio: es el índice que hace utilizable el estándar cuando hay más proyectos de los que caben en la cabeza de una persona.

## 17.2 Índice de cartera

Una tabla, mantenida por el mantenedor documental o por quien la dirección designe, alimentada por el `PROJECT_INDEX.md` de cada proyecto.

| Proyecto | Perfil | Cliente | Fase | Gate abierto | Vía de segregación | Bloqueantes | Próxima acción | Responsable |
|---|---|---|---|---|---|---|---|---|

**No se duplica información.** Cada celda refleja lo que el proyecto ya declara en su propio índice. Si divergen, prevalece el del proyecto.

## 17.3 Para qué sirve

Responder cuatro preguntas sin abrir cada proyecto: qué está bloqueado y por qué; qué proyectos comparten un recurso o una dependencia crítica; qué proyectos operan bajo vía de segregación compensatoria y desde cuándo; y qué proyectos llevan más tiempo del previsto en un mismo gate.

La última es la más útil: un proyecto detenido semanas en el mismo gate rara vez es un problema del proyecto.

## 17.4 Priorización entre proyectos

MB-PDS no decide prioridades entre proyectos: eso es una decisión de negocio. Lo que sí exige es que, cuando dos proyectos compitan por un recurso crítico o por la disponibilidad de un revisor, la decisión se registre como DEC en el proyecto que cede, con motivo y fecha de revisión.

Sin ese registro, un proyecto puede quedar detenido indefinidamente sin que exista constancia de por qué.

## 17.5 Revisión de cartera

Cadencia mínima mensual. Contenido: proyectos bloqueados, gates con demora, vías compensatorias vigentes y su antigüedad, riesgos sin propietario, y fricción metodológica acumulada.

Su resultado no es un informe: es un conjunto de acciones con responsable.

# PARTE II — ANEXOS NORMATIVOS

Misma autoridad normativa que la Parte I. Se cargan bajo demanda según la fase y el área de trabajo.

---

# Anexo A — Arquitectura modular

## A.1 Objetivos

La arquitectura modular debe permitir construir una capacidad sin rehacer el ecosistema; incorporar módulos progresivamente; habilitar o deshabilitar módulos por organización, empresa, cliente o plan; conectar productos propios entre sí; reutilizar capacidades transversales sin duplicarlas; mantener límites de seguridad y datos; desplegar componentes de forma independiente cuando genere valor; sustituir una implementación sin reconstruir sus consumidores; comercializar módulos individualmente o en suite; evitar que el hub se transforme en megaaplicación; evitar microservicios prematuros; mantener operación parcial ante fallo de una dependencia no crítica; facilitar auditoría, observabilidad y soporte; y permitir la evolución de herramienta interna a producto multiempresa o SaaS.

## A.2 Taxonomía de componentes

| Tipo | Definición | Autonomía esperada | Ejemplo |
|---|---|---|---|
| **Control Plane / Hub** | Coordina acceso, catálogo, habilitación, navegación y estado del ecosistema | Alta en coordinación, baja en lógica de dominio | Main Brain Hub |
| **Aplicación independiente** | Producto con dominio, interfaz, operación y ciclo de vida propios | Alta. Puede desplegarse por separado | Una plataforma de gestión; una aplicación entregada a un cliente |
| **Módulo interno** | Capacidad delimitada dentro de una plataforma mayor | Lógica obligatoria; física opcional | El módulo de facturación dentro de una plataforma financiera |
| **Módulo interoperable** | Capacidad integrable al hub y consumible por otros componentes | Media o alta según despliegue | CRM modular |
| **Servicio compartido** | Capacidad transversal usada por varios productos | Contrato estable y gobernanza propia | Identidad, notificaciones |
| **Adaptador o conector** | Traduce contratos entre el ecosistema y un sistema externo o legacy | Delimitado; no contiene el dominio principal | Conector con un ERP, una pasarela de pago o un sistema del cliente |
| **Automatización periférica** | Orquesta tareas no críticas o integra servicios de soporte | Dependiente y reversible | Flujo n8n de notificaciones |
| **Extensión** | Agrega una capacidad acotada a un módulo existente sin crear dominio nuevo | Baja o media | Add-on de reportes |

**Regla de clasificación.** Cada iniciativa declara tipo primario, componentes secundarios, dominio propietario, grado de autonomía, dependencia del hub y modelo previsto de despliegue. "Módulo" no es clasificación suficiente: debe indicarse qué clase de módulo.

La frontera entre *módulo interoperable* y *aplicación independiente* depende del modelo de despliegue, que la metodología recomienda no fijar temprano. Elegir por criterio y corregir después es aceptable y esperable; lo que no es aceptable es no declarar el tipo.

**Regla de reutilización.** Antes de crear un componente se verifica si la capacidad ya existe, si puede ampliarse un módulo actual, si corresponde un servicio compartido, si se trata solo de una integración, o si existe realmente un dominio nuevo con responsabilidad propia.

## A.3 Independencia lógica

Todo componente de dominio tiene responsabilidad definida, límites explícitos, reglas encapsuladas, datos propietarios identificados, interfaces públicas, dependencias controladas, pruebas propias, observabilidad y responsable operativo.

Un componente **no necesita** comenzar como repositorio, aplicación, base de datos, servicio o despliegue separado. La hipótesis inicial preferente es la alternativa más simple que preserve límites reales.

## A.4 Separación física

**Criterios de extracción.** La extracción se evalúa ante: necesidad de despliegue independiente; escalabilidad significativamente distinta; seguridad o aislamiento superior; datos especialmente sensibles; disponibilidad diferenciada; equipo propietario independiente; ciclo comercial propio; uso por varias aplicaciones; integración externa directa; costos operacionales diferenciados; tecnologías incompatibles; o frecuencia de cambios que genere fricción.

**Umbral de extracción (v0.2).** Para aprobar una separación física se exige:

1. **Al menos dos** criterios de la lista anterior.
2. **Evidencia observada y no proyectada** para al menos uno de ellos.
3. Un ADR con la alternativa "mantener integrado" evaluada explícitamente.

Con umbral de uno y sin exigencia de evidencia, la lista justificaba casi cualquier extracción.

**Motivos que no justifican una separación:** "se ve más moderno"; preferencia personal por microservicios; expectativa vaga de crecimiento; posibilidad hipotética de venderlo algún día; una sola integración menor; deseo de usar otra tecnología sin beneficio medible.

**Ruta de evolución.** `Capacidad interna → Módulo con límites claros → Contrato estable → Uso y necesidad demostrados → Evaluación de extracción → Aplicación o servicio independiente`

## A.5 Main Brain Hub

> Descubrir, habilitar, organizar y supervisar módulos; no ejecutar toda la lógica de negocio del ecosistema.

**Responsabilidades obligatorias.** Catálogo de módulos, identificador único, versiones registradas, estado de disponibilidad, organizaciones y empresas habilitadas, módulos contratados o autorizados, navegación unificada, contexto organizacional activo, enlaces profundos, permisos o scopes transversales, metadatos de integración, responsable de cada módulo, ambiente y endpoints publicados, estado de salud resumido, avisos de mantenimiento y trazabilidad de acceso.

**Responsabilidades condicionales.** SSO, administración de suscripciones, configuración transversal, centro de notificaciones, panel de observabilidad, soporte centralizado, facturación, configuración de marca, administración de integraciones. **No se incorporan automáticamente:** cada una requiere valor, alcance y responsable definidos.

**Prohibido por defecto.** Contener la lógica específica de todos los negocios; ser dueño universal de los datos; acceder directamente a tablas privadas de cada módulo; convertirse en intermediario obligatorio de cada transacción; exigir despliegue coordinado para cualquier cambio; mantener copias no gobernadas de datos sensibles; transformarse en punto único de falla sin mitigación.

**Dependencia operacional.** Cada módulo declara su nivel:

| Nivel | Comportamiento |
|---|---|
| **H0** | Sin dependencia de ejecución. El hub solo permite descubrir o abrir el módulo |
| **H1** | Dependencia de acceso. El hub entrega contexto o acceso inicial; el módulo continúa una sesión activa |
| **H2** | Dependencia operativa parcial. Algunas funciones requieren servicios del hub |
| **H3** | Dependencia operativa crítica. El módulo no puede operar sin el hub |

**H3 es excepcional y requiere:** aprobación nominal del Decision Owner, registro como riesgo con propietario, y controles de continuidad verificados en G6.

**Registro de módulos.** El hub no infiere informalmente la existencia de un módulo. Todo módulo publicable se registra con `module_id`, nombre, tipo, propietario, versión, ambiente, estado, endpoints, scopes, dependencias, health check y referencia a su `MODULE_MANIFEST`.

## A.6 Servicios compartidos

**Gate para crear uno.** Debe demostrarse que resuelve una necesidad transversal real; que su centralización reduce complejidad o riesgo; que su contrato puede estabilizarse; que existe un propietario; que existe estrategia de disponibilidad; que los consumidores no quedan innecesariamente acoplados; que el costo de centralizar es menor que el de mantener soluciones locales; que **no corresponde simplemente a una biblioteca reutilizable**; y que **no se está anticipando una escala inexistente**.

**Servicio o biblioteca.** Es **biblioteca** cuando se ejecuta localmente, no necesita estado central, no requiere operación propia y puede versionarse con cada consumidor. Es **servicio** cuando necesita fuente de verdad central, consistencia transversal, información compartida, operación independiente, o seguridad, auditoría y disponibilidad propias.

Un servicio compartido debe **reducir** el acoplamiento global, no aumentarlo. Si su caída paraliza innecesariamente todo el ecosistema, se rediseña o se justifica como dependencia crítica.

Todo servicio compartido define consumidores, SLI y SLO cuando sea crítico, compatibilidad, disponibilidad, rate limits, seguridad, tenancy, deprecación y fallback.

## A.7 Dependencias

**Permitidas.** Contratos públicos, APIs, eventos, webhooks, paquetes compartidos versionados, servicios compartidos aprobados, adaptadores explícitos.

**Prohibidas salvo excepción documentada.** Acceso directo a base de datos ajena; importación de código interno de otra aplicación; dependencia de rutas o estructuras privadas; secretos compartidos manualmente; credenciales administrativas reutilizadas; tablas globales sin propietario; dependencias circulares; integraciones sin responsable; URLs productivas hardcodeadas; cambios coordinados obligatorios sin justificación.

**Ciclos.** Una dependencia circular se resuelve mediante redefinición de límites, extracción de una capacidad común, eventos, inversión de dependencia o cambio de responsabilidad. No se aprueban ciclos silenciosos.

**Mapa de dependencias.** Todo proyecto Estándar o Profundo mantiene un mapa con proveedor, consumidor, contrato, criticidad, dirección, propietario, versión y estrategia de fallo.

## A.8 Resiliencia

Cada dependencia se clasifica como no crítica, degradable, crítica recuperable o crítica bloqueante. Según criticidad se evalúan timeout, reintentos con espera, circuit breaker, cola, caché, fallback, operación diferida, reconciliación, health check, alertas y recuperación manual.

**Degradación controlada.** Ante fallo de una dependencia no crítica, el módulo mantiene funciones independientes, informa el estado, evita pérdida silenciosa, registra la operación pendiente y permite reintento.

**Fallo del hub.** Cada módulo documenta si puede abrirse sin el hub, si una sesión activa puede continuar, qué permisos valida localmente, cuánto tiempo tolera la indisponibilidad y cómo recupera consistencia.

**Consistencia.** Cada integración declara si necesita consistencia inmediata, eventual, confirmación humana o reconciliación posterior. No se usa consistencia eventual en operaciones críticas sin explicar sus efectos.

## A.9 Automatizaciones periféricas

Herramientas como n8n pueden usarse para notificaciones, sincronizaciones periféricas, tareas administrativas, enriquecimiento, integración con herramientas externas y procesos recuperables.

**No deben ser la única capa responsable** de integridad financiera, autorización, control de acceso, cálculos críticos, transacciones nucleares o fuente única de verdad.

Toda automatización define propietario, disparador, entradas, salidas, credenciales, errores, reintentos, registro y forma de reejecución.

---

# Anexo B — Datos y contratos

## B.1 Propiedad de datos

Cada entidad relevante tiene un sistema o módulo propietario definido:

```text
Cliente comercial       → CRM
Factura                 → Plataforma financiera
Costo de producción     → Plataforma de operaciones
Identidad de usuario    → Servicio de identidad
Habilitación de módulos → Hub
```

En proyectos con cliente externo se declara además qué datos son **del cliente** y no de la agencia. Ver Anexo I.4.

Para cada dato se declara propietario, fuente de verdad, consumidores, forma de acceso, frecuencia de actualización, nivel de sensibilidad, retención y procedimiento de corrección.

**Prohibición de acceso directo.** Un módulo no escribe en tablas privadas de otro, no depende de su esquema interno, no ejecuta migraciones sobre datos ajenos ni usa credenciales administrativas de otro componente.

**Duplicación controlada.** Se permiten cachés, proyecciones, índices, snapshots o modelos de lectura cuando la fuente de verdad esté declarada, exista estrategia de actualización, se conozca la tolerancia a desactualización, la copia pueda reconstruirse, y la copia secundaria no modifique la verdad original.

**Datos multiempresa.** Todo componente multiempresa define `organization_id`, `company_id` cuando corresponda, reglas de pertenencia, aislamiento, políticas de acceso, pruebas de acceso cruzado, exportación, retención y eliminación o anonimización.

**Un dato no es "global" solo por ser útil para varios módulos.** Se evalúa si pertenece a un dominio, si es dato maestro, si requiere sincronización, si necesita identificador canónico y quién resuelve conflictos.

**Clasificación.** Cada módulo clasifica sus datos al menos como públicos, internos, confidenciales, sensibles, financieros, personales o regulados. La clasificación determina controles, cifrado, logs, acceso y retención.

## B.2 Gobierno de datos

**Diccionario de datos.** Los sistemas Estándar o Profundos documentan los campos críticos —los que participan en cálculos, permisos, integraciones o reportes externos— con significado, tipo, fuente, validación, sensibilidad y uso.

**Identificadores.** Estables, únicos dentro de su alcance, no reutilizables y compatibles con integración.

**Campos transversales**, cuando corresponda: id, tenant, creación, creador, actualización, actualizador, estado, versión, anulación y trazabilidad.

**Integridad.** Se aplican constraints, foreign keys, validaciones, transacciones y reglas de dominio. La integridad crítica se protege en capas confiables, nunca solo en la interfaz.

## B.3 Contratos

Un contrato describe qué ofrece un componente, quién puede consumirlo, qué datos recibe y entrega, qué errores produce, cómo se autentica, cómo evoluciona y qué nivel de servicio se espera.

**Tipos.** API sincrónica cuando el consumidor necesita respuesta inmediata. Evento asincrónico para informar que algo ya ocurrió. Webhook para notificar a un consumidor externo o desacoplado. Importación o exportación por lote para cargas masivas, conciliaciones, migraciones y sistemas sin integración en línea. Deep link para abrir un módulo con contexto permitido. Biblioteca o paquete para código reutilizable sin estado central.

**Contenido mínimo.** Identificador, propietario, consumidores previstos, versión, propósito, esquema de entrada, esquema de salida, autenticación, autorización, tenant o alcance, errores, idempotencia, timeout, reintentos, límites, trazabilidad, compatibilidad, deprecación y contacto operativo.

**Versionado.** Los cambios se clasifican como compatibles, compatibles con adaptación, o incompatibles. Los incompatibles requieren nueva versión, plan de migración, consumidores identificados, período de coexistencia cuando corresponda, fecha de deprecación y evidencia de pruebas.

**Ubicación canónica.** `02_ARCHITECTURE/CONTRACTS/{apis,events,webhooks,schemas}/`

**Pruebas de contrato.** Los módulos que intercambian información verifican estructura, permisos, errores, compatibilidad, tenancy y comportamiento ante cambios. En proyectos críticos se usan pruebas de contrato entre consumidor y proveedor.

**Retiro.** No se retira una API, evento o capacidad sin identificar consumidores, definir fecha, comunicar y ofrecer estrategia de transición.

## B.4 APIs

Las APIs exponen capacidades, no tablas. Validan autenticación y autorización en servidor, aplican mínimo privilegio, respetan el contexto de organización y empresa, usan identificadores estables, devuelven errores estructurados, evitan filtrar datos internos, limitan volumen y frecuencia cuando corresponde, registran operaciones críticas y mantienen documentación versionada.

Las APIs de escritura críticas consideran claves de idempotencia, prevención de duplicados, control de concurrencia, validación de estados y auditoría.

**No se construye una API genérica con acceso irrestricto a cualquier entidad para acelerar integraciones.**

## B.5 Eventos

Un evento informa un hecho ocurrido. Se nombra en pasado: `customer.created`, `invoice.approved`, `payment.received`, `module.enabled`.

**Sobre mínimo:**

```json
{
  "event_id": "uuid",
  "event_type": "invoice.issued",
  "event_version": "1",
  "occurred_at": "ISO-8601",
  "producer": "finance-os",
  "organization_id": "uuid",
  "company_id": "uuid",
  "actor_id": "uuid-or-system",
  "actor_type": "human|service|agent",
  "correlation_id": "uuid",
  "data": {}
}
```

Los eventos son inmutables, tienen identificador único, indican productor, incluyen versión, permiten trazabilidad, evitan secretos, minimizan datos sensibles y soportan procesamiento duplicado. Los consumidores son idempotentes cuando corresponde, registran fallos, permiten reintentos y mantienen reconciliación en procesos críticos.

**Eventos críticos.** Cuando la pérdida de un evento pueda generar daño financiero, operacional o legal, se evalúan patrón outbox, persistencia, confirmación, cola de errores, reenvío, reconciliación y monitoreo.

## B.6 Migraciones

**Tipos.** Esquema, contenido, transformación, importación, consolidación, traslado entre sistemas.

**Plan mínimo.** Origen, destino, alcance, mapeo, limpieza, reglas, ensayos, ventana, rollback, reconciliación y responsable.

Las migraciones son versionadas y reproducibles. Las **destructivas** requieren aprobación con segunda firma humana, backup, ensayo, evidencia, rollback o compensación, y ventana controlada.

**Compatibilidad progresiva.** Se prefiere `expand → migrate → verify → contract`.

Las migraciones reejecutables son idempotentes. Los proyectos Profundos ejecutan al menos un dry run representativo.

**No se declara rollback posible si la migración no puede revertirse.** En ese caso debe existir compensación, restore o roll-forward probado.

## B.7 Reconciliación

Verifica que los datos y resultados del sistema coincidan con una fuente o expectativa confiable. Es especialmente relevante en finanzas, inventarios, migraciones, importaciones, eventos y sincronizaciones.

**Tipos.** Conteos, sumas, saldos, estados, hashes, muestreo, comparación registro a registro.

Toda diferencia se registra, clasifica, investiga y resuelve o acepta. La evidencia conserva fuente, período, reglas, resultado, diferencias y aprobador.

## B.8 Retención, eliminación y anonimización

Cada tipo de dato tiene política de retención según propósito, operación, contrato y regulación.

**La eliminación no se realiza solo porque un usuario pulse un botón.** Considera relaciones, auditoría, obligación, backup, integración y recuperación.

El *soft delete* sirve para operación pero no sustituye políticas reales de eliminación. La anonimización debe impedir reidentificación razonable. Cuando aplique un derecho o solicitud de eliminación, debe existir proceso, verificación, alcance, evidencia y comunicación.

---

# Anexo C — Seguridad y privacidad

## C.1 Principios

La seguridad se incorpora desde F0 y F1; no es una revisión final aislada. Objetivos: proteger identidad, limitar acceso, preservar integridad, evitar exposición, mantener trazabilidad, reducir superficie de ataque y permitir respuesta.

**Denegar por defecto.** Cuando no exista permiso explícito, el acceso se deniega.
**Mínimo privilegio.** Usuarios, agentes y servicios reciben solo las acciones, datos, tenants y duración necesarios.
**Secure defaults.** La configuración inicial es la opción más restrictiva razonable.
**Seguridad del lado servidor.** Las reglas críticas no dependen de la interfaz, botones ocultos, rutas visuales ni validaciones del navegador. La autorización se aplica en servidor, base de datos, servicio o punto de control confiable.

**Controles fundamentales.** Autenticación; autorización; mínimo privilegio; segregación; **cifrado en tránsito y en reposo**; gestión de secretos; validación de entrada; auditoría; sesiones; rate limiting cuando corresponda; aislamiento; backups; monitoreo.

## C.2 Cifrado

**En tránsito.** Obligatorio en toda frontera, incluida la comunicación interna entre módulos. La comunicación interna no se considera confiable por defecto.

**En reposo.** Obligatorio para datos clasificados como sensibles, financieros, personales o regulados, o justificada su ausencia con aprobación registrada. La clasificación de datos (Anexo B.1) determina el requisito.

Los backups aplican el mismo criterio que los datos que contienen.

## C.3 Identidad, autenticación y sesiones

Cada actor tiene identidad trazable: usuario, servicio, agente, automatización o administrador.

La autenticación considera riesgo, tipo de usuario, proveedor, recuperación, MFA y continuidad. Se define duración de sesión, renovación, revocación, cierre, dispositivos y comportamiento ante cambio de permisos.

**MFA** obligatoria o fuertemente recomendada en administradores, finanzas, seguridad, producción y acceso sensible.

**Cuentas compartidas prohibidas por defecto.** Toda excepción operativa se justifica, se limita, se audita y tiene plan de eliminación.

La recuperación de cuenta se diseña para evitar suplantación, bloqueo permanente y exposición de información.

## C.4 Autorización, roles y tenancy

MB-PDS diferencia rol, permiso, scope, tenant y condición.

**Permisos atómicos** que representen acciones reales: `invoice.read`, `invoice.create`, `invoice.approve`, `invoice.void`, `payment.reverse`, `audit.read`.

Los roles agrupan permisos pero no sustituyen la evaluación de alcance. Toda consulta y operación aplica el contexto correcto de organización, empresa, cliente, proyecto o recurso.

**Overrides** individuales: visibles, justificados, auditados y revisados. **Permisos temporales**: expiran o se revisan.

**Pruebas de permisos críticos:** permitido, denegado, expirado, suspendido y acceso cruzado.

## C.5 Row Level Security

Cuando la tecnología lo permita y el riesgo lo justifique, se usan controles de fila o equivalentes. **RLS no reemplaza** autorización de aplicación, restricciones, validaciones ni auditoría.

**Pruebas RLS obligatorias:** usuario sin membresía, organización distinta, empresa distinta, rol suspendido, servicio autorizado y administrador.

Las funciones con privilegios elevados son mínimas, revisadas, restringidas y auditadas. Todo bypass es excepcional y controlado.

## C.6 Secretos

Incluyen claves, tokens, contraseñas, certificados, firmas y credenciales de servicio.

**No se almacenan en código, no se suben a repositorios, no se envían por canales inseguros, no se reutilizan entre ambientes y no se incluyen en logs.** Se almacenan en sistemas apropiados, se limitan por scope, se rotan, se revocan y se auditan.

Una exposición se trata como incidente, incluso sin evidencia de uso.

**Agentes.** No reciben secretos que no necesiten. Las salidas de un agente se revisan para evitar que reproduzcan credenciales.

## C.7 Datos productivos y proveedores de IA

Los datos productivos **no se copian a ambientes inferiores ni se envían a proveedores de IA o servicios externos de procesamiento** sin los seis controles:

1. **Aprobación** del responsable de datos o de seguridad.
2. **Minimización** — solo los campos y registros necesarios.
3. **Protección** — anonimización, seudonimización o enmascaramiento cuando sea suficiente para el propósito.
4. **Propósito** declarado y acotado.
5. **Retención** definida.
6. **Eliminación posterior** verificada.

**Procedimiento abreviado para incidentes.** Durante un incidente productivo puede autorizarse acceso acotado con registro y eliminación posterior obligatoria, sin el ciclo completo previo. Se registra como excepción con cierre en el postmortem. Sin esta vía, el control se saltaría justo cuando más urge.

Cuando un **producto** use IA, define además datos enviados, proveedor, retención, entrenamiento, prompts, logs y controles.

## C.8 Threat model

Obligatorio en perfil Profundo; condicional en Estándar según la matriz de artefactos.

**Método por defecto:** STRIDE por frontera de confianza.

**Criterio de suficiencia:** cada frontera de confianza identificada en la arquitectura tiene al menos una amenaza evaluada por categoría. No es exhaustivo; es verificable, que es lo que un checklist necesita.

**Contenido.** Activos, actores, fronteras, entradas, amenazas, abusos, controles, riesgo residual y propietario.

**Escenarios a considerar.** Acceso indebido, escalamiento de privilegio, fuga, manipulación, repetición, denegación, abuso interno, dependencia comprometida y automatización mal configurada.

Se revisa cuando cambien arquitectura, datos, integración, identidad, permisos o exposición.

## C.9 Auditoría y trazabilidad

**Eventos auditables**, según el dominio: login, cambio de permisos, exportación, creación, aprobación, anulación, reverso, eliminación, cambio de configuración, acción administrativa y **acción ejecutada por agente de IA con nivel A2 o superior**.

**Contenido del evento.** Actor, `actor_type`, acción, recurso, tenant, fecha, origen, resultado, correlation ID y motivo cuando corresponda. Cuando el actor sea un agente, además los campos de §9.4.

Los logs de auditoría no son modificables por usuarios normales. No incluyen secretos ni contenido sensible innecesario. La retención se define según operación, riesgo, contrato y regulación.

## C.10 Privacidad por diseño

**Principios.** Minimización, propósito, transparencia, acceso limitado, retención controlada, seguridad y derechos aplicables.

Solo se recopilan datos necesarios. No se reutilizan datos para un propósito materialmente distinto sin evaluación. Usuarios y responsables comprenden, según contexto, qué se recopila, para qué y cómo se utiliza. Los datos sensibles requieren controles reforzados. La exportación respeta permisos, tenant y trazabilidad. La analítica evita exponer información individual innecesaria.

**Gate de Privacidad.** Se activa cuando se tratan datos personales, se cambia el propósito de un tratamiento, o se envían datos a un tercero, incluidos proveedores de IA. Resultado posible: aprobado, aprobado con condiciones, requiere cambio, requiere consentimiento, requiere contrato, o no permitido.

## C.11 Cumplimiento y revisión especializada

MB-PDS no reemplaza asesoría legal, contable, tributaria, regulatoria ni de seguridad especializada.

Se activa revisión ante datos regulados, contratos, pagos, impuestos, salud, empleo, menores, decisiones automatizadas relevantes o transferencia internacional. Las conclusiones especializadas conservan alcance, fuente, fecha, responsable y limitaciones.

---

# Anexo D — Calidad y pruebas

## D.1 Modelo de calidad

La calidad no se limita a que una función entregue el resultado esperado en un caso ideal. Se evalúa por atributos: corrección funcional, integridad de datos, seguridad, privacidad, confiabilidad, disponibilidad, recuperabilidad, rendimiento, mantenibilidad, modularidad, compatibilidad, usabilidad, accesibilidad, observabilidad, operabilidad, portabilidad y trazabilidad.

**Atributos dominantes.** Cada proyecto identifica los suyos. La inversión en calidad se concentra donde un fallo produce mayor daño; **no se distribuyen pruebas uniformemente por simetría**.

```text
Sistema financiero        → integridad financiera, seguridad, trazabilidad, recuperabilidad, aislamiento multiempresa
Herramienta de contenidos → usabilidad, velocidad de entrega, mantenibilidad, compatibilidad visual
Base de conocimiento      → consistencia contextual, trazabilidad, memoria validada, seguridad, modularidad
Entregable a cliente      → corrección funcional, cumplimiento del alcance contractual, mantenibilidad por el receptor
```

Los proyectos Estándar y Profundos mantienen un plan de calidad, independiente o integrado, con atributos dominantes, riesgos, niveles de prueba, ambientes, responsables, evidencia, criterios de aprobación, defectos aceptables y controles post-release.

## D.2 Origen de las pruebas

Las pruebas se derivan de requisitos, criterios de aceptación, riesgos, contratos, permisos, estados, reglas, incidentes previos y condiciones operativas. **No se comienza preguntando qué tests podemos escribir.**

## D.3 Capas de prueba

**Unitarias** — cálculos, transformaciones, validaciones, estados, reglas y funciones deterministas.
**Integración** — módulos, base de datos, servicios, almacenamiento, colas y proveedores.
**Contrato** — que productor y consumidor comparten esquema, versión, errores, permisos y comportamiento.
**End-to-end** — flujos completos desde la perspectiva del usuario o proceso.
**Aceptación** — cumplimiento de objetivo, reglas y criterios aprobados.
**Exploratorias** — fallos no cubiertos por casos definidos.
**Regresión** — que los cambios no rompan capacidades aprobadas.
**Seguridad** — identidad, permisos, aislamiento, secretos, entradas, sesiones, auditoría y superficies de ataque.
**Rendimiento** — latencia, throughput, concurrencia, uso de recursos y comportamiento bajo carga.
**Resiliencia** — fallos de dependencias, reintentos, timeouts, recuperación, degradación y reconciliación.
**Backup y restauración** — que el respaldo puede recuperarse.
**Migración** — transformación, integridad, compatibilidad, rollback y reconciliación.
**Accesibilidad** — teclado, lectores, contraste, foco, etiquetas y dispositivos.
**Compatibilidad** — navegadores, dispositivos, resoluciones, versiones e integraciones.

## D.4 Matriz de pruebas por perfil

Leyenda: `O` obligatorio · `C` condicional · `N` normalmente no requerido.

| Tipo de prueba | Ligero | Estándar | Profundo | Condición de obligatoriedad |
|---|:---:|:---:|:---:|---|
| Aceptación | O | O | O | Siempre |
| Unitarias | C | O | O | Obligatorio cuando exista lógica de cálculo, validación o estado |
| Integración | C | O | O | Obligatorio cuando el componente integre con otro |
| Contrato | N | C | O | Obligatorio cuando exista contrato publicado y consumido |
| End-to-end | C | O | O | Obligatorio en los flujos principales del alcance aprobado |
| Regresión | C | O | O | Obligatorio a partir del segundo release |
| Seguridad | C | O | O | Ligero: obligatorio si hay datos reales o permisos. Profundo: revisión formal |
| Permisos y tenancy | C | O | O | Obligatorio siempre que exista más de un rol o más de un tenant |
| Rendimiento | N | C | O | Obligatorio cuando exista requisito explícito o volumen relevante |
| Resiliencia | N | C | O | Obligatorio cuando exista dependencia crítica o degradable |
| Migración | C | O | O | Obligatorio siempre que exista migración, en cualquier perfil |
| Backup y restauración | C | O | O | Obligatorio con datos persistentes propios |
| Rollback | C | O | O | Ensayado al menos una vez antes del primer G8 en Estándar y Profundo |
| Accesibilidad | C | O | O | Según D.7 y el gate de accesibilidad de §7.8 |
| Exploratoria | O | O | O | Siempre, con alcance proporcional |

**Prueba mínima no negociable.** Toda capacidad tiene al menos criterio de aceptación, caso normal, caso de error relevante y evidencia de resultado.

## D.5 Diseño de casos

Cada flujo relevante evalúa happy path, datos inválidos, límites, duplicados, concurrencia, permisos insuficientes, dependencia caída, reintento, cancelación, reversión y recuperación.

**Casos financieros o de cálculo:** valores normales, cero, negativos cuando apliquen, redondeos, impuestos, límites, acumulaciones, anulaciones, reversos y reconciliación.

**Casos multiempresa:** acceso permitido dentro de la organización, denegación entre organizaciones, denegación entre empresas cuando corresponda, comportamiento de administradores, servicio a servicio y exportaciones.

**Trazabilidad.** En proyectos Profundos se mantiene la relación `REQUISITO → RIESGO → CASO DE PRUEBA → EVIDENCIA → RESULTADO` **para los requisitos vinculados a riesgo alto o crítico, cálculos financieros, permisos y migraciones** — no para todo el sistema. Se deriva de identificadores en tests y commits siempre que sea posible, en lugar de mantenerse a mano.

## D.6 Datos y ambientes de prueba

**Datos ficticios** para desarrollo, pruebas unitarias, prototipos, demostraciones y casos funcionales. **Datos anonimizados o sintetizados** cuando se necesite realismo estadístico o estructural. **Datos productivos** solo bajo los seis controles de C.7.

Los proyectos mantienen seeds reproducibles cuando ayuden a desarrollo, demo, pruebas y onboarding.

**Ambientes.** Local o development, testing, staging, production. Pueden combinarse en perfil Ligero si el riesgo lo permite. Separan datos, secretos, endpoints, permisos y recursos. Staging se parece suficientemente a producción **en los aspectos que se validan**. Producción no se usa como ambiente de experimentación no autorizada. **No se utiliza la base productiva como ambiente de prueba.**

## D.7 Accesibilidad

**Estándar de referencia:** WCAG 2.2 nivel **AA** para producto de cara a usuarios externos o clientes; nivel **A** para herramientas internas. Excepciones registrables por criterio individual, con motivo y plazo.

## D.8 Automatización de pruebas

Candidatas: reglas deterministas, permisos, contratos, migraciones, cálculos, flujos críticos y smoke tests.

**No toda prueba debe automatizarse.** Se considera frecuencia, costo, estabilidad, criticidad y valor de detección.

Las pruebas automatizadas se ejecutan en puntos definidos: commit, pull request, merge, release candidate o despliegue. Un pipeline crítico fallido bloquea merge, release o producción según la regla definida. Las pruebas inestables se identifican, aíslan y corrigen; no se ignoran indefinidamente.

## D.9 Evidencia de pruebas

Indica versión probada, ambiente, fecha, responsable, alcance, casos, resultado, defectos y artefactos. Debe permitir que otra persona comprenda qué se probó, cómo, con qué datos y qué ocurrió.
---

# Anexo E — Operación, release y continuidad

## E.1 Observabilidad

Cada componente genera evidencia suficiente para responder: ¿está disponible?, ¿qué versión opera?, ¿qué errores produce?, ¿qué dependencia está fallando?, ¿qué organización fue afectada?, ¿qué contrato o evento intervino?, ¿se perdió o duplicó una operación?, ¿quién debe actuar?

**Señales**, según profundidad: logs estructurados, errores, métricas, health check, correlation ID, auditoría, alertas, estado de integraciones y dashboard operativo.

Los logs son estructurados cuando corresponde, útiles, filtrables y **no exponen secretos ni datos personales innecesarios**. Las métricas pueden medir disponibilidad, errores, latencia, volumen, colas, procesos, negocio y uso. Las trazas son relevantes en flujos distribuidos. El correlation ID se propaga entre componentes. Los health checks distinguen proceso vivo, capacidad de aceptar tráfico y dependencias críticas.

**Responsabilidad.** Cada módulo tiene responsable técnico, responsable funcional, canal de incidentes, procedimiento básico y criterio de escalamiento. **Un módulo sin responsable operativo no pasa a producción.**

## E.2 SLI, SLO y error budget

**SLI** es un indicador medido; **SLO** el objetivo esperado para un SLI; **SLA** un compromiso contractual externo, que no debe confundirse con el SLO interno.

Los proyectos Profundos y los servicios compartidos críticos definen SLI y SLO mínimos. El error budget permite evaluar cuánto incumplimiento se tolera antes de priorizar confiabilidad sobre nuevas funciones.

**No se inventan objetivos numéricos sin necesidad, datos, capacidad y costo.** MB-PDS define el marco; los valores se fijan por producto.

## E.3 Alertas

Una alerta debe conducir a una acción. Indica condición, severidad, contexto, responsable, canal, runbook y escalamiento.

Se revisan periódicamente las alertas ruidosas, duplicadas, no accionables o ignoradas. Las alertas críticas tienen responsable primario, respaldo y tiempo esperado de respuesta, coherente con la tabla de severidad de §12.7.

Categorías: disponibilidad, errores, seguridad, datos, backup, rendimiento, dependencia y negocio.

## E.4 Releases

Un release es un conjunto identificado de cambios destinado a un ambiente. Contiene versión, alcance, cambios, riesgos, migraciones, contratos, feature flags, pruebas, rollback, responsable y autorización.

Tipos: patch, minor, major, hotfix, pilot y emergency.

**Release candidate.** Inmutable o controlado. Los cambios posteriores generan nueva identificación o evidencia clara.

**Notas de versión.** Distinguen nuevas capacidades, cambios, correcciones, deprecaciones, migraciones y problemas conocidos.

**Go/no-go.** `GO` · `GO_WITH_CONDITIONS` · `NO_GO` · `ROLLBACK_PREPARED` · `DEFERRED`. **Lo emite siempre una persona con autoridad de release** (§9.5).

**Resultado de release.** `SUCCESS` · `SUCCESS_WITH_ISSUES` · `ROLLED_BACK` · `FAILED`.

**Costo.** G8 registra costo esperado en producción y umbral de alerta, obligatorio en perfil Profundo y en módulos destinados a múltiples clientes.

**Release incremental.** No es necesario esperar a completar el producto. Pueden liberarse módulos, funciones, cohortes, organizaciones o capacidades mediante feature flags y gates por alcance. Los releases incrementales no rompen consumidores, no dejan datos en estados imposibles ni exigen que todos los módulos cambien simultáneamente sin plan.

## E.5 Piloto

Un plan de piloto define alcance, participantes, empresas, duración, datos, funciones habilitadas, restricciones, responsable, soporte, métricas, riesgos, criterios de éxito, criterios de pausa y salida.

**Decisión de piloto.** `ADVANCE` · `EXTEND` · `REDUCE_SCOPE` · `REWORK` · `PAUSE` · `CLOSE`.

Criterios de aprobación de G7: valor o utilidad demostrados; operación viable; soporte suficiente; sin pérdida ni acceso cruzado; métricas mínimas alcanzadas; incidentes críticos resueltos; reconciliación correcta; usuarios preparados; riesgos residuales aceptados; recomendación explícita.

## E.6 Rollback, backups y continuidad

**Rollback** retorna a una versión o estado anterior. **Roll-forward** corrige avanzando con una nueva versión. La elección considera datos, contratos, tiempo, compatibilidad y riesgo.

El plan indica trigger, autoridad, pasos, datos, tiempo, verificación y comunicación.

**Ensayo de rollback.** Obligatorio al menos una vez antes del primer G8 en perfiles Estándar y Profundo, y se repite cuando cambie el procedimiento de despliegue o el esquema de datos. Es la misma exigencia que rige para backups: un mecanismo de recuperación que no se ha ejecutado no está demostrado.

**Backups.** Un backup solo existe operacionalmente si se genera, se conserva, se protege, se monitorea y **puede restaurarse**. Define qué se respalda, con qué frecuencia según RPO y criticidad, con qué cifrado, acceso, retención, separación y borrado. **No se asume que la existencia de un proveedor equivale a una estrategia completa de backup.** Los fallos de backup generan alerta.

**Restauración.** Se prueba con frecuencia proporcional. La evidencia registra backup utilizado, ambiente, tiempo, resultado, pérdidas, errores y responsable.

**RPO y RTO.** Obligatorios cuando la **criticidad operacional** sea Crítica o Esencial, **en cualquier perfil**. El disparador es la criticidad, no el perfil: un módulo Estándar puede ser operacionalmente crítico.

**Continuidad manual.** Cuando exista procedimiento manual de contingencia se documenta quién, cómo, límites, reconciliación y retorno al sistema. La continuidad considera proveedores, identidad, almacenamiento, red, pagos, correo y personal clave.

## E.7 Protección de producción

Según perfil: ramas protegidas, pull requests, revisiones, checks, permisos, MFA, aprobación de release, ventanas, backups y rollback.

**Los cambios directos en producción se prohíben por defecto.** Puede existir acceso de emergencia *break-glass* con autorización, trazabilidad, duración limitada y revisión posterior.

Las operaciones manuales se documentan, se minimizan y se registran. **No se modifican datos productivos manualmente** sin ticket, motivo, respaldo, consulta revisada y evidencia.

Los accesos productivos se limitan, se registran, se revisan y se revocan.

**Agentes en producción.** Solo ejecutan acciones A4 previamente aprobadas, registradas en el `AI_AUTONOMY_REGISTER` y observables.

## E.8 Feature flags

Permiten despliegue gradual, piloto, separación deploy/release y desactivación. Cada flag tiene propietario, propósito, alcance, valor por defecto, fecha de revisión y criterio de eliminación.

**Un flag no reemplaza autorización.** Los flags antiguos se eliminan. El sistema define su comportamiento si el servicio de flags no está disponible.

## E.9 Estrategias de despliegue

All-at-once, rolling, canary, blue-green, por tenant, por usuario, por porcentaje o shadow. La elección responde a riesgo, infraestructura, observabilidad, costo y capacidad de rollback.

**No se exige una estrategia compleja cuando un despliegue simple y reversible es suficiente.**

## E.10 Ambientes y versionado

Las aplicaciones independientes pueden tener repositorio propio o área delimitada, pipeline propio, versionado, ambientes, release, rollback y soporte.

**Despliegue coordinado.** Es una excepción. Cuando sea necesario se documenta motivo, orden, compatibilidad, rollback y ventana de cambio.

El hub conoce, cuando corresponda, versión activa, versiones compatibles, ambiente, fecha de release, estado, deprecaciones y responsable.

## E.11 Operación y soporte

Cada producto define quién monitorea, quién atiende, quién corrige, quién decide y quién comunica.

Niveles posibles: autoservicio, soporte funcional, soporte técnico, escalamiento y especialistas. Los horarios son coherentes con criticidad, usuarios, SLA y **capacidad real**: un compromiso que el equipo no pueda sostener se declara como riesgo, no como estándar.

Los tickets separan consulta, solicitud, defecto, incidente, acceso y mejora. Las soluciones repetidas se convierten en documentación, automatización o mejora de producto.

**Runbook.** Permite que una persona autorizada opere y recupere el sistema sin depender del creador. Plantilla P8. Se actualiza cuando cambien arquitectura, despliegue, accesos, alertas, dependencias o recuperación. Los procedimientos críticos se prueban.

---

# Anexo F — Dependencias y supply chain

## F.1 Inventario

El proyecto conoce sus librerías, servicios, imágenes, acciones de CI, proveedores, herramientas críticas, y **modelos de IA con sus versiones o identificadores y los prompts de sistema o skills asociados** (§9.6).

## F.2 Versionado

Se utilizan archivos lock, versiones controladas y actualización deliberada. Las dependencias transitivas forman parte del riesgo.

## F.3 Evaluación

Antes de adoptar una dependencia relevante se revisa mantenimiento, licencia, seguridad, portabilidad, comunidad, costo y reemplazabilidad.

**Proveedores SaaS.** Se evalúan disponibilidad, exportación, seguridad, privacidad, costos, límites, cambios de precio y estrategia de salida.

**Vendor lock-in.** No siempre es negativo. Debe ser una decisión consciente con beneficio, costo, riesgo y estrategia de salida.

## F.4 Vulnerabilidades

Se detectan, clasifican, priorizan y corrigen o aceptan con evidencia y responsable.

**Control en gate:** G6 verifica que las vulnerabilidades conocidas de severidad alta o crítica están corregidas o aceptadas con evidencia y responsable.

## F.5 Licencias

**Verificación obligatoria en cualquier perfil** para todo módulo clasificado como comercializable o distribuible a terceros. Es un elevador automático (§5.6).

**Control en gate:** G8 verifica inventario de dependencias actualizado y licencias compatibles con el modelo de distribución previsto.

La razón de la obligatoriedad transversal es que el riesgo de licencias es asimétrico: su remediación no es parchear sino reescribir, y la decisión de comercializar suele llegar después de construir.

## F.6 SBOM

Obligatorio **solo** para módulos distribuidos a terceros. Opcional en el resto.

## F.7 Actualizaciones

La política define frecuencia, responsables, pruebas, ventanas y prioridades. Las actualizaciones de seguridad críticas usan proceso acelerado. Las versiones mayores evalúan compatibilidad, migración, contratos y rollback.

Las dependencias sin mantenimiento generan riesgo, deuda, reemplazo o aislamiento.

---

# Anexo G — Adopción, adaptación y validación

## G.1 Principio de adopción

MB-PDS no se impone de una vez sobre todos los proyectos. Se adopta progresivamente, guiado por riesgo.

**No se detiene la operación para reorganizar toda la documentación histórica.**

## G.2 Etapas

**A — Preparación.** Completar v0.2; resolver decisiones; congelar plantillas piloto; definir repositorio oficial; fijar métricas y línea base.

**B — Piloto metodológico.** Ligero primero y en solitario; después Estándar; después Profundo.

**C — Ajuste.** Medir contra los umbrales preregistrados y corregir.

**D — Adopción controlada.** Los proyectos nuevos usan MB-PDS; los activos adoptan solo artefactos críticos; los legacy no se migran completamente sin valor; se capacita al equipo; se mantiene la guía simplificada alineada.

**E — Automatización.** Solo después de validación: generadores de plantillas, Project Index automático, gates asistidos, integración con repositorio, módulos de Digital Brains.

## G.3 Adaptación de proyectos en curso

Cada proyecto se clasifica como alineado, parcialmente alineado, legacy estable, legacy riesgoso o candidato a retiro.

**Umbral obligatorio único.** Para operar bajo MB-PDS, un proyecto en curso necesita **nueve artefactos** y ninguno más:

1. Project Index.
2. Estado y fase actual.
3. D8-lite.
4. Decisiones vigentes.
5. Riesgos.
6. Deuda.
7. Arquitectura actual.
8. Responsable.
9. Próxima acción.

**Todo lo demás es backlog priorizado de regularización, no precondición.** El orden de prioridad es: primero lo que controla riesgo activo; después lo que habilita continuidad; al final lo que documenta.

**No se aprueba retroactivamente un gate** cuyo objeto sea observar un período que ya transcurrió sin instrumentación. En su lugar se ejecuta el gate en la próxima ventana aplicable.

**Gap Assessment.** Documento breve por proyecto: perfil, fase actual estimada, artefactos existentes, artefactos faltantes, gates demostrados, gates sin evidencia, riesgos, deuda, prioridad de regularización y plan mínimo de adaptación.

## G.4 Categorías de adaptación

Los proyectos en curso se adaptan según su categoría, no según su nombre. Las tres categorías siguientes cubren los casos habituales; un proyecto puede pertenecer a más de una.

### Categoría 1 — Producto en operación sin documentación formal

Sistemas que funcionan, tienen usuarios y decisiones tomadas, pero cuya trazabilidad vive en la memoria de quienes los construyeron.

**Umbral obligatorio:** los nueve artefactos de G.3.

**Backlog priorizado por riesgo:** consolidar las decisiones vigentes; formalizar datos propietarios y fuente de verdad; crear la matriz de control de acceso; consolidar las pruebas de aislamiento; crear el registro de deuda; actualizar el runbook; documentar los contratos existentes.

**No se reconstruye retrospectivamente lo ya evidenciado.** Si el sistema pasó por un piloto real y existe evidencia de su resultado, no se rehace: se referencia. La primera revisión bajo formato G9 se ejecuta en la próxima ventana de revisión operativa, no hacia atrás.

### Categoría 2 — Sistema con datos sensibles o multiempresa

Plataformas financieras, con datos personales o regulados, o con aislamiento entre organizaciones. Son perfil Profundo por elevador automático.

**Umbral obligatorio:** los nueve artefactos de G.3.

**Backlog priorizado, en este orden:**

1. **Riesgo activo** — matriz de control de acceso; pruebas de tenancy y aislamiento; cifrado en reposo verificado; y, si el proyecto declara vía de segregación compensatoria, los controles automatizados de §8.4.1, que son precondición práctica de esa vía.
2. **Continuidad** — Project Index; D8-lite; RPO y RTO; plan de continuidad.
3. **Documentación** — separación de definición y arquitectura; modelo de dominio; modelo y diccionario de datos; threat model; manifests; catálogo de contratos; plan de calidad; trazabilidad acotada a riesgo alto, cálculos críticos, permisos y migraciones.

Estos sistemas pueden usar subfases dentro de F4 —por ejemplo núcleo y operación— sin alterar la secuencia central.

### Categoría 3 — Base metodológica o de conocimiento

Cuerpos de reglas, memoria o metodología que **son a la vez fuente conceptual de MB-PDS y proyecto sometido a MB-PDS**.

**Separación necesaria.** Debe distinguirse entre la arquitectura del propio cuerpo de conocimiento, las reglas globales de la agencia, MB-PDS, los loops de encuadre y los módulos específicos. Sin esa separación, cualquier cambio en uno se propaga a los demás sin control.

**Regla anticircularidad.** Se congela una versión nominal de la fuente conceptual como patrón para la validación de MB-PDS. **El aprendizaje del piloto no modifica esa versión congelada durante el propio piloto**; se acumula y se aplica en un lote posterior. De lo contrario, MB-PDS se valida contra un patrón que él mismo está moviendo.

**Prohibición.** Una base de conocimiento no absorbe los documentos de cada proyecto. Mantiene índices, memoria, reglas, decisiones y enlaces, sin convertirse en repositorio duplicado universal.

### Categoría 4 — Proyecto con cliente externo en curso

Además del umbral de G.3, requiere reconstruir lo mínimo del Anexo I: qué obligaciones contractuales afectan al desarrollo, cuál es el alcance contractual vigente, qué datos del cliente se tratan y bajo qué base, y qué se comprometió entregar. Sin esos cuatro elementos, G-ACC no puede cerrarse al final.

## G.5 Relación con la Guía Simple

La Guía Simple explica MB-PDS en lenguaje operativo, muestra acciones por rol, reduce complejidad visual y enlaza artefactos.

**No puede** crear fases paralelas, alterar gates, omitir decisiones críticas ni convertirse en fuente normativa superior.

**Precedencia durante el piloto.** Mientras no se ejecute la reconciliación línea por línea, **MB-PDS prevalece sobre la Guía Simple en caso de conflicto**, y los conflictos encontrados se registran. La reconciliación completa es requisito de v1.0.

## G.6 Riesgos de adopción conocidos

| Riesgo | Mitigación |
|---|---|
| Un proyecto declara vía compensatoria y los controles automatizados aún no existen | Construirlos es parte del camino crítico del proyecto, no mejora posterior (§8.4) |
| Volumen del normativo frente a la ventana de contexto de los agentes | División en tres partes por momento de uso; brief de una página, válido para personas y agentes |
| La Guía Simple se convierte en fuente real por ser más usable | Regla de precedencia explícita (G.5) y reconciliación antes de v1.0 |
| Percepción de burocracia a partir del primer caso Ligero | Pilotar Ligero primero, con la estructura de cuatro archivos |
| Cumplimiento aparente derivado de la obligatoriedad | Verificación por evidencia y no por existencia (§15.4); registro de fricción obligatorio (§15.8); registro del tiempo de verificación (§15.7) |
| Circularidad entre la fuente conceptual y MB-PDS | Versión congelada durante la validación (G.4, categoría 3) |
| Excepciones recurrentes convertidas en norma de facto | Autoridad de aprobación por severidad (§12.6) y conversión obligatoria en cambio de estándar |

---

# Anexo H — Especializaciones sectoriales

## H.1 Principio

Una especialización adapta MB-PDS a un dominio **sin crear una metodología paralela incompatible**.

Debe indicar dominio, fases ampliadas, gates adicionales, artefactos, roles, normas, métricas y excepciones.

**No puede** eliminar principios fundacionales, rebajar seguridad obligatoria, alterar silenciosamente la jerarquía documental, cambiar el significado de los gates ni declararse estándar general.

**Regla de dirección.** Una especialización puede **concretar** —elegir stack, nombrar herramientas, fijar umbrales numéricos— y puede ser **más estricta** que MB-PDS. No puede ser menos estricta. Cuando necesite serlo, es una excepción metodológica y se registra conforme a §12.6, con motivo, alcance y vigencia.

Que una especialización sea más estricta **no es una contradicción** y no activa §2.3. Un documento de rango superior que endurece un control de MB-PDS lo está aplicando, no infringiéndolo.

**Dónde vive una especialización.** En el repositorio o la carpeta del dominio que gobierna, no en el paquete de MB-PDS. Copiarla aquí crearía dos fuentes del mismo contenido normativo, que es el fallo del que provinieron doce de las contradicciones detectadas en v0.1. MB-PDS registra su existencia y su ubicación en H.6; no aloja su contenido.

**Cadencia.** Una especialización que vive junto al código cambia con el código, y MB-PDS cambia por Change Request. Son cadencias distintas y deben seguir siéndolo: obligarlas a coincidir congela la más rápida o desordena la más lenta. La tabla de precedencia de H.7 es lo que las mantiene compatibles sin acoplarlas.

## H.2 Ejemplo — Sistemas financieros

```text
F0 — Definición financiera-operacional
F1 — Arquitectura, datos, seguridad y modelo financiero
F2 — Flujos, estados, cálculos e invariantes
F3 — Foundation multiempresa y auditoría
F4A — Núcleo documental y financiero
F4B — Operación: cobros, pagos, conciliación y reportes
F5 — Validación, reconciliación y restauración
F6 — Piloto paralelo
F7 — Producción y cierre operacional
```

## H.3 Ejemplo — Sistemas de conocimiento y memoria

```text
F0 — Definición de capacidad cognitiva
F1 — Arquitectura de memoria, reglas, loops y módulos
F2 — Diseño de flujos cognitivos y control
F3 — Foundation de memoria, contexto y trazabilidad
F4 — Construcción de capacidades y módulos
F5 — Simulación, consistencia y verificación
F6 — Piloto manual supervisado
F7 — Operación, aprendizaje y futura automatización SIC
```

## H.4 Ejemplo — Herramienta interna simple

```text
F0–F2 combinadas · F3–F4 combinadas · F5 validación · F6 opcional · F7 publicación y cierre
```

## H.5 Plantilla de especialización

Toda especialización nueva declara: dominio y alcance; fases ampliadas o subdivididas; gates adicionales y su condición de activación; artefactos adicionales obligatorios; roles adicionales; normas externas aplicables; métricas propias; excepciones autorizadas con su vigencia; responsable de mantenimiento de la especialización; **mecanismo de cambio** —cómo se modifica, quién aprueba y dónde se registra—; y **tabla de precedencia por materia** frente a MB-PDS, conforme a H.7.

## H.6 Especializaciones registradas

Una especialización que no figure en esta tabla no es una especialización de MB-PDS: es un documento paralelo, y ante contradicción se trata conforme a §2.3. La inscripción es lo que convierte una relación de hecho en una relación gobernada.

| Alcance | Documento | Dónde vive | Rango §2.2 | Responsable | Estado |
|---|---|---|---|---|---|
| Toda la agencia | Estándar Técnico de Agencia — `tecnico/ESTANDAR.md` y `tecnico/DISENO.md` | Repositorio `standards`, junto a este documento | 4 — reglas globales | Propietario del estándar técnico | `ACTIVE` |
| Producto Main Brain | Especialización de producto — `especializaciones/main-brain.md` | Repositorio `standards` | 4 — hereda del estándar de agencia | Responsable técnico de Main Brain | `ACTIVE` |

**Dos niveles, no dos documentos rivales.** El estándar de agencia dice con qué se construye en cualquier proyecto; la especialización de producto dice lo que es cierto de un producto y solo de él. La regla de dirección de H.1 aplica en cascada: la especialización puede ser más estricta que el estándar de agencia, y el estándar de agencia más estricto que MB-PDS. Nunca al revés.

**Regla de promoción.** Si algo de una especialización empieza a ser cierto de un segundo proyecto, deja de pertenecer a esa especialización y sube al estándar de agencia. Es lo que hace que el estándar crezca con experiencia acumulada en lugar de con especulación, y lo que evita que dos proyectos resuelvan el mismo problema de dos formas distintas.

**Mecanismo de cambio.** Ambos documentos lo declaran, y es la condición de su inscripción. Un documento de rango superior sin forma declarada de modificarse queda intocable, y un documento intocable con un defecto dentro es peor que uno de rango inferior que sí puede corregirse. El control concreto: toda decisión registrada en ellos responde si contradice MB-PDS.

**Lo que la inscripción no hace.** No convierte al estándar técnico en parte de MB-PDS ni a MB-PDS en parte de él. No autoriza a ninguno a editar al otro. No transfiere ni duplica contenido entre ambos. Que vivan en el mismo repositorio es conveniencia de distribución, no fusión: cada uno tiene su carpeta, su registro de decisiones y su propietario.

## H.7 Precedencia por materia

Cuando una especialización y MB-PDS tratan la misma materia, esta tabla dice cuál se aplica. Sin ella los dos documentos divergen en silencio, y la ambigüedad entre dos reglas se resuelve siempre a favor de la más cómoda.

La tabla siguiente rige entre MB-PDS y el Estándar Técnico de Agencia, y por herencia entre MB-PDS y cualquier especialización de producto. Una especialización solo declara tabla propia si necesita apartarse de esta.

| Materia | Manda | Motivo |
|---|---|---|
| Stack, lenguajes, proveedores y herramientas | Especialización | MB-PDS es agnóstico por diseño (§1.4) |
| Seguridad aplicada — cabeceras, límite de tasa, escaneo, vida de tokens | Especialización | Concreta lo que el Anexo C exige como principio |
| Privacidad y cumplimiento legal aplicable | Especialización | Norma externa; entra por el rango 2 de §2.2 |
| Diseño: forma del sistema, tokens, movimiento, páginas de estado, móvil | Especialización | MB-PDS no lo trata |
| Marca: paleta, tipografía y logotipo concretos | Especialización de producto o cliente | No es de agencia: cada producto o cliente tiene la suya |
| Trabajo en equipo sobre el repositorio | Especialización | MB-PDS no lo trata |
| Estructura de módulos, esquemas y contratos concretos | Especialización | Dentro del marco de los anexos A y B |
| Perfiles, elevadores y proporcionalidad | MB-PDS | Es el mecanismo que la especialización no puede recrear sin duplicarlo |
| Gates, evidencia y verificación | MB-PDS | §15.2 y §15.4 |
| Riesgo, deuda, incidentes y postmortem | MB-PDS | La especialización no los trata |
| Gestión de alcance y solicitudes de cambio | MB-PDS | §12.3 y §12.4 |
| Continuidad de sesión, handoff y cierre | MB-PDS | §13 y §12.8 |
| Registro de decisiones | MB-PDS fija los campos mínimos | §12.5. La especialización usa su propio formato si los cubre |
| Autonomía de agentes | MB-PDS fija el techo, la especialización puede bajarlo | §9.1 |
| Supply chain y licencias | MB-PDS | La especialización cubre vulnerabilidades, no licencias |
| Calidad y pruebas | MB-PDS fija la proporcionalidad, la especialización la herramienta | Anexo D.4 |

**Materia no listada.** Prevalece MB-PDS si es de proceso y la especialización si es de implementación. Si no está claro cuál de las dos es, eso mismo es el hallazgo: se resuelve añadiendo la fila, no decidiendo caso a caso.

**Mantenimiento.** Toda decisión registrada en la especialización declara si contradice MB-PDS. Si lo hace, se resuelve antes de aprobarse: se ajusta la decisión, se registra la excepción (§12.6) o se actualiza esta tabla. Sin esa pregunta incorporada a la plantilla de decisiones de la especialización, la precedencia se degrada en unos meses y nadie lo nota hasta que dos equipos hacen lo contrario amparados en documentos distintos.
---

---

# Anexo I — Proyectos con cliente externo

Aplica a todo proyecto cuyo destinatario es una organización distinta de la agencia. **No modifica el núcleo**: el ciclo F0–F7, los perfiles, los diez gates y el modelo de evidencia son los mismos. Añade lo que el trabajo con cliente exige y que un producto propio no necesita.

## I.1 El contrato es fuente de autoridad de rango 2

La jerarquía documental de §2.2 sitúa las obligaciones contractuales por encima de MB-PDS. En un proyecto con cliente esto tiene consecuencias prácticas:

- Si el contrato exige un artefacto, un plazo, un control o un formato que MB-PDS no contempla, **el contrato prevalece** y el proyecto lo incorpora.
- Si el contrato exige **menos** de lo que MB-PDS exige, MB-PDS prevalece: el contrato fija un mínimo hacia el cliente, no un máximo hacia dentro.
- Si el contrato **contradice** un control de seguridad, datos o cumplimiento, la contradicción es material y se resuelve antes de F1, no durante la construcción.

Todo proyecto con cliente declara en F0 qué obligaciones contractuales afectan al desarrollo y dónde constan. No es necesario adjuntar el contrato: basta identificar sus cláusulas relevantes y quién las interpreta.

## I.2 Alcance contractual

Se añade a las baselines de alcance de §12.3 una más:

| Baseline | Qué delimita | Consecuencia de cambiarla |
|---|---|---|
| Alcance del producto | Qué hace la capacidad | Retrabajo |
| Alcance del MVP | Qué entra en la primera versión útil | Replanificación |
| Alcance del piloto | Qué se valida en uso real | Ajuste de validación |
| Alcance del release | Qué se libera | Ajuste de release |
| **Alcance contractual** | **Qué se comprometió por escrito** | **Consecuencia económica y legal** |

**Las dos primeras no se mueven juntas.** Un cambio puede alterar el producto sin alterar el contrato —una mejora interna, un refactor—, y puede alterar el contrato sin alterar el producto —un cambio de plazo, de formato de entrega o de responsabilidad de operación—. Todo Change Request en un proyecto con cliente evalúa **ambos** impactos por separado.

**Diferencias entre alcance contractual y alcance de producto.** Cuando el equipo detecta que lo comprometido no coincide con lo que resuelve el problema del cliente, eso es un hallazgo, no un detalle de ejecución. Se registra y se escala antes de construir: es la causa más común de conflicto al final de un proyecto.

## I.3 G-ACC — Gate de aceptación del cliente

Gate especializado **obligatorio** en todo proyecto con cliente externo (DEC-143). Es bloqueante.

**Cuándo.** Antes de G8 cuando hay despliegue. Antes del cierre del proyecto cuando no lo hay. Puede aplicarse por entregable, por hito o por proyecto completo, declarando el alcance.

**Qué verifica.**

- [ ] El alcance entregado corresponde al alcance contractual vigente
- [ ] El cliente recibió el entregable en el formato comprometido
- [ ] La aceptación consta **por escrito**, con fecha y persona identificada
- [ ] Las discrepancias abiertas están registradas, clasificadas y con plan acordado
- [ ] Lo no entregado está explícitamente declarado y aceptado como tal
- [ ] Los criterios de aceptación contractuales se verificaron uno a uno con evidencia
- [ ] Se identificó quién opera el entregable a partir de la aceptación
- [ ] Las obligaciones posteriores —garantía, soporte, formación— están declaradas

**Qué no es.** No es G5 ni G7. G5 verifica que la funcionalidad cumple los criterios técnicos; G7 verifica el comportamiento en uso real controlado; **G-ACC verifica que el cliente reconoce formalmente haber recibido lo comprometido.** Un proyecto puede pasar G5 y G6 impecablemente y fallar G-ACC porque lo construido no es lo pactado.

**Aceptación tácita.** Si el contrato prevé aceptación por silencio tras un plazo, se registra igual: fecha de entrega, plazo aplicable y fecha en que la aceptación se produjo. Un gate no puede cerrarse con "el cliente no dijo nada".

**Resultado.** Los valores de §7.2. `APPROVED_WITH_CONDITIONS` es frecuente y legítimo: se acepta con discrepancias menores registradas y plan de cierre.

## I.4 Datos del cliente

Los datos del cliente son de su propiedad, con independencia de dónde residan. El proyecto declara:

| Campo | Qué se declara |
|---|---|
| Propiedad | De quién son los datos |
| Base de tratamiento | Por qué la agencia puede tratarlos |
| Finalidad | Para qué, de forma acotada |
| Clasificación | Según §B.1, incluida la categoría de personales o regulados |
| Ubicación | Dónde residen y en qué ambientes existen copias |
| Acceso | Quién de la agencia accede y con qué nivel |
| **Uso por agentes de IA** | Si se envían a proveedores externos, bajo los seis controles de C.7 y **con autorización explícita del cliente** |
| Retención | Cuánto tiempo se conservan |
| **Devolución o eliminación** | Qué ocurre al cierre, en qué formato y con qué evidencia |

**La devolución o eliminación al cierre es requisito de cierre del proyecto**, no una cortesía posterior. El informe de cierre registra qué se devolvió, qué se eliminó y qué queda retenido por obligación legal, con evidencia.

**Datos productivos del cliente y agentes de IA.** El control de C.7 se aplica con una exigencia adicional: la autorización no la da el responsable de datos de la agencia, sino el cliente. Enviar datos de un tercero a un proveedor externo sin su consentimiento es una exposición contractual, no solo un riesgo de privacidad.

## I.5 Propiedad intelectual y entregables

Cada proyecto con cliente declara antes de construir:

- **Qué se entrega** — código, documentación, diseños, datos, credenciales, infraestructura.
- **En qué formato** — repositorio, paquete, acceso, documento.
- **Con qué licencia o cesión** — qué derechos adquiere el cliente.
- **Qué queda en la agencia** — componentes reutilizables, bibliotecas internas, conocimiento.
- **Qué componentes de terceros van incorporados** — con su licencia y su compatibilidad con la cesión pactada.

El último punto conecta con DEC-129 y es donde el riesgo es mayor: una dependencia con licencia incompatible descubierta después de entregar no se parchea, se reescribe. La verificación de licencias es obligatoria en cualquier perfil cuando hay entrega a un tercero.

## I.6 Traspaso, garantía y soporte

El cierre por defecto de MB-PDS asume que la operación queda en casa. Con cliente hay que declarar:

**Traspaso.** No está completo hasta que el receptor puede operar, diagnosticar, recuperar, desplegar o escalar, y acceder a la documentación. El `RUNBOOK.md` se entrega y se **revisa con el receptor**, no se envía.

**Garantía.** Período, alcance —qué está cubierto y qué no—, canal, tiempos de respuesta y qué constituye un defecto cubierto frente a una mejora. Sin esta distinción declarada, toda solicitud posterior se convierte en discusión.

**Soporte posterior.** Si existe, es un servicio con su propio alcance y no una prolongación indefinida del proyecto. Si no existe, se declara explícitamente en la aceptación.

**Credenciales y accesos.** Al cierre se transfieren o revocan, con evidencia. Un acceso de la agencia que sobrevive al proyecto sin acuerdo es un hallazgo de seguridad.

## I.7 Cambios con impacto económico

El Change Request de P7 incorpora dos campos adicionales en proyectos con cliente:

- **Impacto en alcance contractual** — sí o no, y cuál.
- **Aprobación del cliente** — requerida o no, y quién la otorgó.

Un cambio con impacto contractual **no se ejecuta** antes de la aprobación del cliente, con independencia de lo pequeño que parezca técnicamente. Es la aplicación directa del principio de aprobación por riesgo de §8.5: el tamaño del cambio no determina el nivel de aprobación.

## I.8 Roles adicionales

| Rol | Responsabilidad |
|---|---|
| **Sponsor del cliente** | Autoridad de decisión del lado del cliente. Quien acepta formalmente en G-ACC |
| **Interlocutor único** | Punto de contacto declarado en ambos sentidos. Su ausencia produce compromisos paralelos no registrados |
| **Responsable de contrato** | Interpreta el alcance contractual y evalúa el impacto de los cambios |

Estos roles pueden coincidir con otros o entre sí. Lo que no puede faltar es la designación explícita de quién acepta: sin ella, G-ACC no puede cerrarse.

## I.9 Diferencias de perfil en proyectos con cliente

Un proyecto con cliente externo **no es automáticamente Profundo**. La clasificación sigue las doce dimensiones de §5.2. Sin embargo, dos elevadores aplican con frecuencia y conviene verificarlos explícitamente:

- Compromisos externos relevantes → eleva a Profundo (§5.5).
- Entregable distribuible a un tercero → verificación de licencias obligatoria en cualquier perfil (§5.6).

---

# Anexo J — Equivalencias operativas para desarrollos sin componente de sistema

## J.1 Cuándo se usa

Cuando una iniciativa no incorpora sistema, datos ni automatización: un proceso operativo, un servicio estructurado, un entregable de consultoría, un cuerpo de contenido, un cambio organizativo.

Estas iniciativas **aplican el mismo ciclo F0–F7, los mismos perfiles y los mismos gates**. Lo único que cambia es la forma que toman los controles técnicos.

## J.2 Tabla de equivalencias

| Control técnico | Equivalencia operativa | Qué debe demostrar |
|---|---|---|
| Repositorio | Ubicación única y versionada de los entregables | Que existe una fuente de verdad y se sabe cuál es la versión vigente |
| Pipeline / CI | Procedimiento repetible de producción y revisión | Que el resultado no depende de quién lo haga |
| Ambientes | Separación entre borrador, revisión y publicado | Que nada llega al destinatario sin pasar revisión |
| Migración de datos | Conversión o traslado de registros existentes | Que nada se pierde y las diferencias se concilian |
| Backup | Respaldo de registros y del estado previo | Que se puede volver al estado anterior |
| Rollback | Plan de reversión del proceso | Que existe una forma acordada de deshacer, y quién la autoriza |
| Feature flag | Despliegue por cohorte, área o piloto parcial | Que la exposición es gradual y reversible |
| Health check | Indicador observable de que el proceso funciona | Que alguien se entera si deja de funcionar, sin preguntar |
| Observabilidad | Registro de ejecución, errores y excepciones | Que se puede reconstruir qué pasó |
| Runbook | Manual de operación | Que otra persona puede ejecutar el proceso |
| Pruebas unitarias | Verificación de reglas y cálculos por separado | Que las reglas producen el resultado esperado en casos conocidos |
| Pruebas de integración | Verificación de traspasos entre áreas o personas | Que el flujo no se rompe en las fronteras |
| Pruebas de permisos | Verificación de quién puede hacer qué | Que nadie ejecuta acciones fuera de su autoridad |
| RLS / tenancy | Segregación de información entre clientes o áreas | Que la información no cruza fronteras indebidas |
| Secretos | Credenciales, accesos y documentación restringida | Que están controlados, no compartidos informalmente |
| SLI / SLO | Indicadores de servicio del proceso | Que hay un objetivo declarado y se mide |
| Incidente | Fallo del proceso con impacto en personas o compromisos | Que hay severidad, respuesta y aprendizaje |

## J.3 Lo que no cambia

**Nada del núcleo.** Se mantienen sin adaptación: clasificación por perfil y dimensiones; criterios de entrada y salida de fase; gates bloqueantes G1, G6 y G8; el modelo de evidencia de §10, incluida la lista de lo que no es evidencia; propiedad de datos y su clasificación; segregación y lista irreducible; registro de decisiones, riesgos y deuda; y continuidad mediante Project Index y D8-lite.

## J.4 Marcado explícito

Un proyecto que aplica este anexo lo declara en su clasificación:

```markdown
- Tipo de desarrollo: sin componente de sistema
- Anexo aplicable: J — equivalencias operativas
- Controles sustituidos y su equivalencia: (listar)
```

Sin esa declaración, un revisor no puede distinguir un control sustituido de un control omitido, y G1 no debería aprobarse.

## J.5 Advertencia

Este anexo permite aplicar el estándar a trabajo no técnico. **No lo convierte en una metodología de gestión general.** Si al aplicarlo la mayoría de las equivalencias resultan artificiales, la conclusión correcta no es forzarlas: es registrar la fricción en §15.8 y proponer un perfil propio para esa clase de trabajo, que se evaluará con la evidencia acumulada.

# PARTE III — PLANTILLAS Y CHECKLISTS

Una plantilla es una ayuda, no una obligación de completar secciones sin valor. Cuando una sección deba considerarse y descartarse explícitamente se usa `NOT_APPLICABLE — motivo`. Una casilla vacía no equivale a no aplicable.

El índice de plantillas vigentes se mantiene en `00_GOVERNANCE/TEMPLATE_REGISTRY.md` con Template ID, artefacto, versión, perfil, fase, estado y ubicación. Una plantilla no cambia silenciosamente el significado de un artefacto: los cambios estructurales se versionan, explican impacto y evalúan migración.

---

## P1 — GATE_RECORD.md

**Plantilla canónica única de registro de gate.** Ninguna otra sección define otra.

```markdown
# Gate Record

## Identificación
- Gate ID:
- Gate: (G0 · G1 · G2 · G3.a/b/c · G4 · G5 · G6 · G7 · G8 · G9 · especializado)
- Proyecto:
- Fase:
- Alcance revisado: (slice · módulo · integración · release · producto)
- Perfil:
- Fecha:
- Reviewer:

## Criterios evaluados
| Criterio | Resultado | Evidencia |

## Artefactos y versiones

## Evidencia

## Riesgos y bloqueantes

## Condiciones
| ID | Condición | Severidad | Responsable | Fecha o evento de cierre | Control compensatorio | Gate de verificación |

## Excepciones aplicadas
| Regla afectada | Motivo | Aprobador | Vigencia |

## Resultado
- NOT_REVIEWED · IN_REVIEW · APPROVED · APPROVED_WITH_CONDITIONS
- REWORK_REQUIRED · EXPERIMENT_REQUIRED · PAUSED · REJECTED
- BUSINESS_DECISION_REQUIRED · SPECIALIST_REVIEW_REQUIRED · REOPENED

- Especialidad requerida, si aplica: (seguridad · legal · privacidad · financiera · accesibilidad)

## Aprobadores
| Nombre | Rol | Fecha |

## Próxima acción exacta

## Reapertura
- Condición que la dispararía:
```

En proyectos Ligeros puede integrarse en `DECISIONS.md`.

---

## P2 — MODULE_MANIFEST

### P2-lite — Módulos internos

Ocho campos. Suficiente para un módulo interno de una plataforma mayor.

```markdown
# Module Manifest (lite)

- module_id:
- Tipo primario:
- Propietario técnico y funcional:
- Datos propios:
- Interfaces expuestas:
- Dependencias permitidas y prohibidas:
- Nivel de dependencia del hub: H0 / H1 / H2 / H3
- Responsable operativo:
```

**Cuándo se exige manifest.** Cuando el componente posee datos propios, expone una interfaz consumida por otro módulo, o tiene responsable operativo distinto. Si no cumple ninguna, no requiere manifest.

### P2-full — Aplicaciones independientes, servicios compartidos y módulos interoperables

```markdown
---
module_id:            name:                version:
status:               component_type:      owner:
technical_owner:      functional_owner:    environment:
repository:           documentation:       last_updated:
---

# Module Manifest

## 1. Propósito
## 2. Problema que resuelve
## 3. Responsabilidad de dominio
## 4. Fuera de alcance

## 5. Clasificación
- Tipo primario / secundario:
- Perfil MB-PDS:
- Nivel de dependencia del hub: H0 / H1 / H2 / H3
- Modelo actual: integrado / independiente / compartido
- Modelo futuro previsto:

## 6. Usuarios y consumidores
## 7. Capacidades ofrecidas
## 8. Capacidades requeridas

## 9. Datos propietarios
| Entidad | Fuente de verdad | Sensibilidad | Cifrado en reposo | Retención | Tenant |

## 10. Datos consumidos
| Dato | Propietario | Contrato | Frecuencia | Tolerancia a desactualización |

## 11. Interfaces públicas
### APIs · Eventos emitidos · Eventos consumidos · Webhooks · Importaciones y exportaciones · Deep links

## 12. Dependencias
### Permitidas · Prohibidas · Críticas · Degradables

## 13. Identidad y permisos
- Autenticación · Scopes · Roles · Reglas de tenancy · Credenciales de servicio

## 14. Integración con Main Brain Hub
- Registro · Navegación · Habilitación · Contexto recibido · Estado reportado · Health check

## 15. Contratos y versiones
| Contrato | Versión | Compatibilidad | Consumidores | Deprecación |

## 16. Estrategia de fallos
- Timeouts · Reintentos · Idempotencia · Fallback · Reconciliación · Comportamiento sin hub

## 17. Seguridad
- Clasificación de datos · Cifrado en tránsito y en reposo · Amenazas relevantes · Controles · Auditoría · Secretos

## 18. Observabilidad
- Logs · Métricas · Alertas · Trazas · Dashboard

## 19. Despliegue
- Ambientes · Pipeline · Migraciones · Rollback y su último ensayo · Feature flags

## 20. Continuidad
- Backup · RPO · RTO · Última prueba de restauración · Responsable

## 21. Costo operativo
- Modelo de costo · Sensibilidad al crecimiento · Umbral de alerta

## 22. Pruebas obligatorias
- Unitarias · Integración · Contratos · Seguridad · Tenancy · E2E · Recuperación

## 23. Autonomía de agentes concedida
- Niveles vigentes por ambiente · grant_id · expiración

## 24. Riesgos conocidos
## 25. Decisiones relacionadas
## 26. Deuda técnica
## 27. Estado de aprobación
- Draft · Review Candidate · Approved · Pilot · Production · Deprecated · Retired
```

**Actualización.** El manifest se actualiza cuando cambie responsabilidad, propietario, contrato, dependencia, dato, versión mayor, modelo de despliegue, integración con el hub, autonomía concedida o estado operacional. **No se regenera destruyendo decisiones o versiones anteriores** (§9.7).

---

## P3 — PROJECT_INDEX.md

```markdown
---
project_id:        name:              version:
status:            profile:           owner:
product_owner:     technical_owner:   operational_owner:
current_phase:     current_gate:      last_updated:
source_of_truth:
---

# Project Index

## 1. Definición vigente
- Project Seed: (archivo · versión · estado · fecha de aprobación)
- Product Definition:
- Alcance aprobado:
- No objetivos:
- Criterio de detención:

## 2. Arquitectura vigente
- Architecture · Module Manifests · Data Model · Security Review · Contracts

## 3. Plan y ejecución
- Backlog · Release actual · Próxima vertical slice · Bloqueantes

## 4. Decisiones
- Decision Register · ADR · Decisiones abiertas

## 5. Riesgos, deuda e incidentes
- Risk Register · Debt Register · Incident Register
- Última revisión (cadencia §12.5):

## 6. Agentes
- AI Autonomy Register · Autonomías vigentes y su expiración

## 7. Operación
- Runbook · Release Plan · Pilot Plan · Monitoring · Support

## 8. Estado actual
- Fase · Gate · Condiciones pendientes con su fecha de cierre
- Próxima acción exacta:

## 9. Continuidad
- D8-lite · Último handoff
```

Cada referencia indica **archivo, versión, estado y fecha de aprobación**.

---

## P4 — D8_LITE.md

```markdown
# D8-lite

## Proyecto activo
- Nombre · ID · Perfil · Estado · Fase · Gate

## Última decisión vigente
- ID · Resumen · Fecha

## Estado real
- Completado · En curso · Bloqueado

## Principal pendiente

## Riesgo o condición activa

## Autonomía vigente del agente que retoma
- Nivel · grant_id · expiración · qué NO puede hacer

## Próxima acción exacta
> Debe ser ejecutable. Incorrecto: "Continuar con el proyecto."
> Correcto: "Abrir ARCHITECTURE_v0.3, resolver ADR-2026-0007 y actualizar el modelo de tenancy antes de reabrir G2."

## Archivos que deben leerse
1. 2. 3.

## Archivos que deben actualizarse

## Qué debe guardarse o copiarse

## Responsable de retomar

## Fecha de actualización
```

---

## P5 — DEC (Decision Record)

```markdown
# Decision Record

- ID · Título · Fecha · Estado · Decision Owner
- Proyecto · Fase · Gate
- Relacionadas · Sustituye / sustituida por

## Contexto
## Problema de decisión
## Opciones consideradas
## Evaluación
## Decisión
## Motivo
## Consecuencias positivas
## Consecuencias negativas
## Riesgos y riesgo residual con su propietario
## Condiciones de cierre
## Evidencia
## Revisión futura
```

## P6 — ADR (Architecture Decision Record)

```markdown
# Architecture Decision Record

- ID · Título · Fecha · Estado
- Arquitecto responsable · Aprobador · Proyecto · Módulos afectados

## Contexto técnico
## Fuerzas y restricciones
## Alternativas, incluida "mantener integrado" cuando se proponga separación física
## Decisión
## Contratos y datos afectados
## Seguridad
## Costo operativo y sensibilidad al crecimiento
## Operación y continuidad
## Consecuencias
## Riesgos
## Plan de implementación
## Plan de reversión
## Evidencia
## Revisión futura
## Sustituye / sustituida por
```

---

## P7 — Registros de riesgo, deuda y cambio

### Risk Item

```markdown
- ID · Categoría · Descripción · Causa · Evento · Consecuencia
- Probabilidad · Impacto · Exposición · Reversibilidad
- Responsable · Estado

## Prevención · Mitigación · Contingencia · Trigger
## Evidencia
## Riesgo residual y su aprobador
```

### Debt Item

```markdown
- ID · Tipo · Proyecto · Módulo · Fecha · Origen · Severidad · Estado · Responsable

## Descripción · Consecuencia · Riesgo de no resolver
## Motivo de aceptación
## Plan de resolución · Costo estimado · Fecha o trigger
## Gate afectado · Evidencia de cierre
```

### Change Request

```markdown
# Change Request

- ID · Proyecto · Fecha · Solicitante · Estado

## Cambio propuesto · Motivo · Problema u oportunidad

## Elementos afectados
- Alcance · Fase · Gate · Arquitectura · Datos · Seguridad
- Contratos · Costos · Calendario · Operación

## Clasificación
- Correctivo · Adaptativo · Evolutivo · Regulatorio · Seguridad · Arquitectónico · Comercial · Urgente

## ¿Es material? (§3.1) — indicar cuál de las tres condiciones cumple
## Riesgo · Reversibilidad · Alternativas · Recomendación

## Decisión
- Aprobado · Aprobado con condiciones · Experimento · Diferido · Rechazado

## Fase de retorno (§6.3) · Responsable · Próxima acción exacta
```

---

## P8 — RUNBOOK.md

```markdown
# Runbook

## Identificación
- Producto · Módulo · Ambiente · Responsable

## Arquitectura resumida
## Accesos y roles
## Verificación de salud
## Despliegue
## Rollback — pasos y fecha del último ensayo
## Backups
## Restauración — fecha de la última prueba
## Alertas y su escalamiento
## Incidentes frecuentes
## Dependencias
## Procedimientos manuales
## Escalamiento por severidad (§12.7)
## Contactos
## Límites y acciones prohibidas
## Acciones permitidas a agentes y su nivel
## Última prueba
```

En proyectos Estándar simples es admisible una versión breve que cubra salud, despliegue, rollback, restauración, alertas y contactos.

---

## P9 — TEST_REPORT.md

```markdown
# Test Report

## Identificación
- Versión probada · Ambiente · Fecha · Responsable · Alcance

## Resumen

## Casos ejecutados
| Test ID | Requisito | Resultado | Evidencia | Defecto |

## Pruebas no ejecutadas y motivo
## Defectos abiertos
## Seguridad y vulnerabilidades
## Datos, migración y reconciliación
## Rendimiento
## Restauración y rollback — con fecha de ensayo
## Riesgos residuales

## Recomendación
- PASS · PASS_WITH_KNOWN_ISSUES · FAIL · BLOCKED

## Aprobaciones
```

## P10 — RELEASE_RECORD.md

```markdown
# Release Record

## Identificación
- Release ID · Producto · Versión · Ambiente · Fecha · Release Owner

## Alcance liberado · Cambios
## Contratos y migraciones
## Pruebas · Riesgos y problemas conocidos
## Backup · Rollback o roll-forward · Feature flags
## Licencias verificadas · Inventario de dependencias
## Costo esperado y umbral de alerta
## Monitoreo inicial · Incidentes · Verificación post-deploy

## Resultado
- SUCCESS · SUCCESS_WITH_ISSUES · ROLLED_BACK · FAILED

## Decisión G8
- GO · GO_WITH_CONDITIONS · NO_GO · ROLLBACK_PREPARED · DEFERRED
- Emitida por (persona con autoridad de release):

## Próxima revisión G9
```

---

## P11 — AI_AUTONOMY_REGISTER.md

Artefacto nuevo en v0.2. Obligatorio al conceder autonomía A2 o superior, y siempre en perfil Profundo.

```markdown
# AI Autonomy Register

| grant_id | Agente | Modelo y versión | Proyecto | Ambiente | Nivel | Estado | Concedida | Expira |
|---|---|---|---|---|---|---|---|---|

---

## Detalle por concesión

### grant_id:
- Agente:
- Modelo y versión o identificador de configuración:
- Prompt de sistema o skill asociado y su versión:
- Proyecto · Ambiente · Nivel: A0 / A1 / A2 / A3 / A4

**Acciones permitidas**

**Acciones explícitamente prohibidas**

**Controles automáticos exigidos** (§8.4.1)
| Control | Qué bloquea | Evidencia que produce |

**Aprobador humano**
- Nombre y rol: (A2: responsable técnico · A3 y A4: Decision Owner)
- Fecha de concesión:
- Fecha o evento de expiración:

**Evidencia de revisión**

**Estado**
- ACTIVE · EXPIRED · REVOKED · SUPERSEDED
```

**Reglas.** La autonomía no se hereda entre proyectos, ambientes ni materias. Toda concesión A3 o A4 expira por fecha, fin de proyecto o cambio de ambiente, lo que ocurra primero. La renovación es explícita.

---

## P12 — Checklists de gate

Los ítems no aplicables se marcan `NOT_APPLICABLE — motivo`.

### G3.a — Datos y Seguridad, diseño (F1)

```markdown
## Identidad y acceso
- [ ] Actores identificados, incluidos agentes y servicios
- [ ] Autenticación definida · [ ] MFA evaluada
- [ ] Roles y permisos documentados · [ ] Mínimo privilegio aplicado
- [ ] Cuentas compartidas eliminadas o exceptuadas
- [ ] Sesiones y revocación definidas

## Tenancy
- [ ] Organización y empresa definidas
- [ ] Acceso cruzado evaluado
- [ ] RLS o control equivalente definido
- [ ] Servicios aplican contexto · [ ] Exports respetan tenant

## Datos
- [ ] Propietario definido · [ ] Fuente de verdad definida
- [ ] Sensibilidad clasificada
- [ ] Cifrado en reposo definido para datos sensibles, financieros, personales o regulados, o justificada su ausencia
- [ ] Retención definida · [ ] Integridad protegida
- [ ] Eliminación o anonimización evaluada
- [ ] Uso de datos productivos por agentes de IA evaluado, minimizado y aprobado

## Seguridad
- [ ] Threat model proporcional, con método y criterio de suficiencia (C.8)
- [ ] Secretos protegidos · [ ] Entradas validadas
- [ ] Auditoría definida, con campos de agente cuando aplique (§9.4)
- [ ] Dependencias revisadas · [ ] Riesgos residuales con propietario
```

### G3.b — Datos y Seguridad, controles implementados (F3)

```markdown
- [ ] Identidad y tenancy base operativos
- [ ] RLS o control equivalente implementado
- [ ] Gestión de secretos operativa
- [ ] Auditoría inicial emitiendo eventos
- [ ] Cifrado en reposo aplicado donde se definió
- [ ] Aislamiento probado con al menos un caso permitido y uno denegado
```

### G3.c — Datos y Seguridad, cierre (F5)

```markdown
- [ ] Pruebas de acceso permitido y denegado, con evidencia
- [ ] Pruebas multiempresa: organización distinta, empresa distinta, rol suspendido, servicio autorizado, administrador
- [ ] Revisión independiente o control equivalente (§8.4.1) ejecutado
- [ ] Riesgos residuales aceptados con propietario
- [ ] Sin excepción pendiente cuando existan datos personales, financieros, regulados o multiempresa
```

### G4 — Foundation

```markdown
- [ ] Repositorio y estructura vigentes
- [ ] Ambientes definidos y separados
- [ ] Configuración separada · [ ] Secretos gestionados
- [ ] Pipeline o proceso reproducible
- [ ] Migraciones versionadas
- [ ] Logs y errores · [ ] Health checks
- [ ] Identidad y tenancy base · [ ] Auditoría inicial
- [ ] Dependencias versionadas · [ ] Pruebas base
- [ ] Rollback inicial definido
- [ ] README y runbook técnico
- [ ] Walking skeleton funciona de extremo a extremo
- [ ] Ninguna regla de dominio implementada en foundation
- [ ] No existe foundation sobredimensionada sin justificación
```

### G6 — Validación

```markdown
## Funcional
- [ ] Criterios de aceptación cumplidos · [ ] Flujos críticos probados
- [ ] Errores y bordes probados · [ ] Defectos críticos cerrados

## Integración
- [ ] APIs y eventos probados · [ ] Contratos compatibles
- [ ] Idempotencia probada · [ ] Dependencias fallidas evaluadas

## Datos
- [ ] Integridad probada · [ ] Migración ensayada
- [ ] Reconciliación completada · [ ] Acceso cruzado denegado

## Seguridad y supply chain
- [ ] Permisos probados · [ ] Secretos revisados
- [ ] Threat model actualizado · [ ] Hallazgos tratados
- [ ] Vulnerabilidades de severidad alta o crítica corregidas o aceptadas con evidencia y responsable

## Recuperación
- [ ] Backup disponible · [ ] Restauración probada proporcionalmente
- [ ] Rollback o roll-forward ensayado, con fecha

## Operación
- [ ] Logs y alertas · [ ] Runbook · [ ] Soporte · [ ] Responsables
- [ ] Riesgos residuales aprobados
```

### G8 — Producción

```markdown
- [ ] Release candidate identificado · [ ] Alcance congelado
- [ ] G6 aprobado · [ ] G7 aprobado o excepción conforme a F5
- [ ] G3.c cerrado, sin excepción si hay datos sensibles o multiempresa
- [ ] Versión y changelog · [ ] Migración · [ ] Backup
- [ ] Rollback o roll-forward, con ensayo registrado
- [ ] Feature flags con propietario y fecha de eliminación
- [ ] Monitoreo · [ ] Alertas · [ ] Runbook · [ ] Soporte
- [ ] Comunicación · [ ] Capacitación · [ ] Accesos productivos
- [ ] Inventario de dependencias actualizado
- [ ] Licencias verificadas y compatibles con el modelo de distribución previsto
- [ ] Costo esperado en producción y umbral de alerta definidos
- [ ] Autonomías A3/A4 vigentes revisadas, con expiración definida
- [ ] Responsables y escalamiento · [ ] Riesgos residuales
- [ ] Decisión GO/NO-GO emitida por persona con autoridad de release
- [ ] Próxima acción exacta
```

### G9 — Operación inicial

```markdown
- [ ] Estabilidad observada · [ ] Incidentes clasificados
- [ ] SEV-1 y SEV-2 cerrados o controlados
- [ ] Métricas iniciales · [ ] Uso y adopción · [ ] Rendimiento · [ ] Errores
- [ ] Costos revisados contra el umbral definido en G8
- [ ] Soporte operativo funcionando · [ ] Backups funcionando
- [ ] Alertas accionables, revisadas por ruido
- [ ] Deuda priorizada · [ ] Feedback
- [ ] Ownership transferido · [ ] D8-lite actualizado
- [ ] Aprendizajes enviados a Digital Brains
- [ ] Decisión de paso a operación estable
```

### Release Ligero

```markdown
- [ ] Alcance · [ ] Criterios · [ ] Prueba normal · [ ] Error relevante
- [ ] Backup o copia cuando aplica · [ ] Reversión
- [ ] Responsable · [ ] Publicación · [ ] Verificación · [ ] Cierre
```

---

## P13 — Incident Postmortem

```markdown
# Incident Postmortem

- Incident ID · Severidad · Fecha · Duración · Servicios afectados · Responsable

## Resumen · Impacto
## Línea de tiempo
> Incluye acciones ejecutadas por agentes, con agent_id, modelo, nivel de autonomía y grant_id (§9.4)

## Detección · Respuesta
## Causa inmediata · Causa raíz · Factores contribuyentes
## Qué funcionó · Qué falló
## Acciones correctivas · Acciones preventivas
## Decisiones o gates reabiertos
## Excepciones abiertas durante el incidente y su cierre
## Aprendizajes para Digital Brains
## Responsables y fechas
```

---

## P14 — Project Closure Report

```markdown
# Project Closure Report

- Proyecto · Fecha · Tipo de cierre · Decision Owner · Estado final

## Objetivo original · Resultado alcanzado
## Alcance entregado · Alcance no entregado
## Métricas · Gates cerrados
## Riesgos residuales · Deuda transferida
## Incidentes y aprendizajes
## Activos y documentación · Propietario operativo
## Costos y resultados · Backlog futuro · Decisiones pendientes
## Autonomías de agentes revocadas
## Retorno a Digital Brains
## Aprobación de cierre
```

**Tipos de cierre.** Exitoso, parcial, por transferencia a operación, por cancelación, por reemplazo, por fusión o por inviabilidad. Un cierre parcial delimita qué se cierra, qué continúa y bajo qué proyecto, módulo o release.

---

## P15 — MB-PDS Agent Brief

Una página. Es lo que un agente debe tener presente antes de proponer cualquier acción, cuando no puede cargar el núcleo completo.

```markdown
# MB-PDS — Brief de agente

## Antes de proponer una acción, verifica
1. ¿En qué fase está el proyecto y qué gate está abierto? → PROJECT_INDEX
2. ¿Qué perfil tiene? Ligero / Estándar / Profundo → determina qué es exigible
3. ¿Qué autonomía tengo concedida en ESTE proyecto y ESTE ambiente? → AI_AUTONOMY_REGISTER
4. ¿Existe una decisión aprobada que cubra esto? → DECISION_REGISTER
5. ¿El cambio es material? (§3.1) → si lo es, requiere Change Request

## Nunca, en ningún nivel de autonomía
- Emitir el GO/NO-GO de producción
- Aprobar mi propio cambio crítico
- Regenerar un artefacto APPROVED o ACTIVE sin generar un DRAFT
- Ejecutar migración destructiva, cambio de RLS o tenancy en producción,
  o rotación de secretos de producción sin segunda firma humana
- Enviar datos productivos a un proveedor externo sin los seis controles
- Resolver una contradicción material en silencio
- Asumir que la autonomía de otro proyecto o de otra sesión sigue vigente

## Al terminar cualquier bloque de trabajo
- Actualizar D8-lite con la próxima acción **exacta**
- Registrar decisiones nuevas, riesgos y deuda introducida
- Declarar qué es hecho, qué es propuesta y qué es supuesto

## Lo que no cuenta como evidencia
"funciona", "se ve bien", "no apareció error", "probé una vez",
"la lógica parece correcta", "dos modelos coincidieron"

## Ante duda sobre autoridad
Preguntar. Recibir contexto no concede autoridad.
```

---

---

## P16 — Acta de aceptación del cliente (G-ACC)

```markdown
# Acta de Aceptación

## Identificación
- Proyecto · Cliente · Contrato o referencia
- Entregable o hito aceptado
- Alcance: entregable / hito / proyecto completo
- Fecha de entrega · Fecha de aceptación
- Versión entregada

## Alcance contractual verificado
| Compromiso contractual | Entregado | Evidencia | Observación |

## Criterios de aceptación
| Criterio | Resultado | Evidencia |

## No entregado y aceptado como tal
| Elemento | Motivo | ¿Acordado por escrito? |

## Discrepancias abiertas
| ID | Descripción | Severidad | Plan acordado | Fecha de cierre |

## Entregables transferidos
| Entregable | Formato | Licencia o cesión | Fecha |

## Componentes de terceros incorporados
| Componente | Licencia | Compatible con la cesión pactada |

## Datos del cliente
- Devueltos: · Eliminados: · Retenidos por obligación legal:
- Evidencia:

## Accesos y credenciales
- Transferidos: · Revocados: · Vigentes y su motivo:

## Obligaciones posteriores
- Garantía: período, alcance, canal, tiempos
- Soporte: existe / no existe, y su alcance
- Formación pendiente:

## Operación a partir de esta fecha
- Responsable operativo:

## Aceptación
- Por el cliente: nombre, cargo, fecha
- Por la agencia: nombre, cargo, fecha
- Modalidad: expresa / tácita por vencimiento de plazo (indicar plazo y fecha)

## Resultado G-ACC
- APPROVED · APPROVED_WITH_CONDITIONS · REWORK_REQUIRED · REJECTED

## Próxima acción exacta
```

---

## P17 — Registro de fricción metodológica

Obligatorio en todo proyecto (§15.8). Se entrega al cierre y alimenta el backlog de la siguiente versión de MB-PDS.

```markdown
# Fricción metodológica

- Proyecto · Perfil · Responsable · Período

| Fecha | Qué produjo fricción | Sección de MB-PDS | Coste aproximado | Qué se habría preferido |
|---|---|---|---|---|

## Verificación de gates
| Gate | Revisor | Tiempo de verificación | ¿El checklist fue suficiente? |

## Controles que no aportaron valor en este proyecto

## Controles que faltaron

## Ítems donde dos revisores discreparían
> Si crees que otra persona habría verificado esto de otra forma, anótalo:
> es el indicador de que el criterio no es objetivo.

## Valoración global
- ¿El perfil asignado fue el correcto?
- ¿El overhead fue proporcional al riesgo controlado?
- Si tuvieras que eliminar una sola cosa de MB-PDS, ¿cuál?
```

> Un registro vacío al cierre de un proyecto no significa que la metodología fuera perfecta.
> Significa que no se usó, o que nadie se sintió autorizado a decirlo. En ambos casos
> es un hallazgo que debe escalarse.

# Cierre del documento

Esta versión queda en estado documental `REVIEW_CANDIDATE`. Alcanzará el hito de versión `VALIDATED DRAFT` al completarse el piloto Ligero (§14.7).

**Antes de declarar esta versión obligatoria:**

1. Que al menos dos personas de equipos distintos lean la Parte I y registren dónde estorba (§16.4).
2. Designar propietario metodológico y mantenedor documental (§14.1).

**Antes de iniciar el piloto Ligero:**

3. Declarar la línea base y el umbral de las cinco métricas (§14.6).
4. Designar evaluador de un equipo distinto al que ejecuta el piloto (§14.6).
5. Congelar la versión nominal de la fuente conceptual usada como patrón (Anexo G.4).

**No autoriza por sí solo** la adopción normativa ni la automatización estructural de MB-PDS.

**Trazabilidad de esta versión.** Las 156 decisiones constan en `metodologia/DECISIONES.md`. Las solicitudes de cambio, el benchmark que las originó y la revisión crítica del candidato original están en `proceso/`. Las versiones anteriores no se conservan como archivos: el historial lo lleva git.
