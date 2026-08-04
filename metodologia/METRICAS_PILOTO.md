---
document_id: MB-PDS-PILOT-METRICS-BASELINE
title: MB-PDS — Métricas del piloto y línea base
version: 1.0
status: DRAFT
owner: JC / Main Brain
decision_basis: MBPDS-DEC-131, MBPDS-DEC-132
date: 2026-08-04
---

# MB-PDS — Métricas del piloto y línea base

## Por qué este documento existe antes del piloto

DEC-132 establece que la evaluación se basa en **métricas preregistradas con línea base y umbral declarados antes de iniciar**. Una línea base retrospectiva no es línea base: si el umbral se fija después de ver el resultado, la validación es un juicio, no una prueba.

Este documento debe quedar **completado y congelado antes de que comience el piloto Ligero**. Después de esa fecha, cambiar un umbral requiere Change Request.

---

## Las cinco métricas

Una por hipótesis. Cinco, no veinte: una métrica que nadie instrumenta no mide nada, y v0.1 proponía unas veinte sin instrumento.

---

### M1 — Cambios de alcance aprobados después de G1

**Hipótesis:** H1 — Los proyectos encuadrados con MB-PDS tendrán menos cambios materiales tardíos.

**Qué se cuenta.** Número de Change Requests **aprobados** que modifican el alcance, después de la aprobación de G1 y antes del cierre del proyecto. Se cuentan solo los materiales según §3.1; los cambios menores trazados en issue o PR no entran.

**Instrumento.** `CHANGE_REGISTER.md` del proyecto piloto. Conteo directo.

**Línea base.** Número equivalente en el proyecto comparable más reciente sin MB-PDS. Si no existe registro, se declara una estimación documentada **antes** de iniciar, con su método.

| | Valor |
|---|---|
| Proyecto de referencia | _____________ |
| Línea base | _____ cambios de alcance tras la definición inicial |
| Método si es estimación | _____________ |

**Umbral de éxito.** H1 se considera *soportada* si el piloto registra **menos cambios de alcance aprobados que la línea base**, con alcance comparable. Se considera *no soportada* si registra igual o más.

**Trampa a evitar.** Menos cambios registrados no es lo mismo que menos cambios ocurridos. Si el piloto detecta cambios que se ejecutaron sin Change Request, la métrica se invalida y H1 queda como *evidencia insuficiente*.

---

### M2 — Tiempo hasta la primera acción productiva tras un handoff

**Hipótesis:** H2 — Los handoffs requerirán menos reconstrucción de contexto.

**Qué se mide.** Minutos de reloj entre el inicio de una sesión que retoma trabajo previo y el momento en que se ejecuta la primera acción que modifica un artefacto o el sistema. Se excluye el tiempo de lectura que produce una corrección: si al leer se detecta un error, eso cuenta como acción productiva.

**Instrumento.** Registro manual del reloj al inicio y al primer commit, edición o decisión registrada. Se anota en el `HANDOFF_RECORD`.

**Muestra mínima.** Cinco handoffs. Menos de cinco no permite distinguir señal de varianza.

| | Valor |
|---|---|
| Línea base, mediana | _____ minutos |
| Muestra de la línea base | _____ handoffs |

**Umbral de éxito.** H2 *soportada* si la mediana del piloto es **igual o menor** a la línea base con al menos cinco handoffs. *No soportada* si es mayor.

**Nota.** Es la métrica que más directamente evalúa si D8-lite y Project Index funcionan. Si el tiempo aumenta, el problema suele ser que el D8-lite se escribió sin próxima acción exacta.

---

### M3 — Hallazgos de seguridad o datos detectados antes de G6 frente a después

**Hipótesis:** H3 — Los riesgos críticos se detectarán antes de producción.

**Qué se cuenta.** Hallazgos de seguridad, permisos, tenancy o integridad de datos, clasificados por el momento de detección: en G3.a, G3.b, G4, G5 (antes de G6) frente a en G6, G7, G8 o en producción.

**Instrumento.** Gate Records y `RISK_REGISTER`. Cada hallazgo se etiqueta con el gate en que se detectó.

**Métrica derivada.** Proporción `detectados antes de G6 / total detectados`.

| | Valor |
|---|---|
| Línea base, proporción | _____ % |
| Origen de la línea base | _____________ |

**Umbral de éxito.** H3 *soportada* si la proporción es **igual o superior a la línea base** y **ningún hallazgo crítico** aparece por primera vez en producción. Un solo hallazgo crítico en producción hace que H3 sea *no soportada*, con independencia de la proporción.

**Aplicabilidad.** En el piloto Ligero esta métrica puede tener denominador cero. Si es así, se declara `NOT_APPLICABLE` y H3 se evalúa recién en el piloto Estándar. No se fuerza.

---

### M4 — Overhead metodológico como fracción del total

**Hipótesis:** H4 — Los artefactos proporcionales no aumentarán innecesariamente el tiempo total.

**Qué se mide.** Horas dedicadas a trabajo estrictamente metodológico —redactar artefactos MB-PDS, preparar y ejecutar gates, actualizar registros— dividido por las horas totales del proyecto.

**Qué NO cuenta como overhead.** Diseñar la arquitectura, escribir tests, decidir el alcance. Eso es trabajo del proyecto que MB-PDS ordena, no trabajo que MB-PDS añade. Solo cuenta el tiempo que no existiría sin la metodología.

**Instrumento.** Registro simple de horas con dos categorías. No requiere herramienta: una tabla al cierre de cada bloque de trabajo.

| | Valor |
|---|---|
| Referencia indicativa §5.10, Ligero | Horas, no días |
| Umbral acordado para el piloto Ligero | **10 % del total** — congelado el 2026-08-04. Modificarlo requiere Change Request con motivo registrado |

**Umbral de éxito.** H4 *soportada* si el overhead observado es **igual o menor** al umbral acordado. Si lo supera, H4 es *no soportada* y se abre una observación metodológica: es señal de sobrearquitectura, no de indisciplina del equipo.

**Es la métrica más importante del piloto Ligero.** Es la que decide si el perfil está bien calibrado antes de comprometer Estándar y Profundo.

---

### M5 — Contratos rotos y accesos directos a datos ajenos

**Hipótesis:** H5 — La arquitectura modular facilitará integración y evolución.

**Qué se cuenta.** Número de incidencias detectadas de: contrato incumplido entre productor y consumidor; acceso directo a datos privados de otro módulo; dependencia circular no declarada; despliegue coordinado no previsto.

**Instrumento.** Pruebas de contrato, revisión de código, `INTEGRATION_MAP` y Gate Records.

| | Valor |
|---|---|
| Línea base | _____ incidencias en el proyecto de referencia |

**Umbral de éxito.** H5 *soportada* si el piloto registra **menos incidencias que la línea base** en un alcance de integración comparable.

**Aplicabilidad.** Si el piloto Ligero no integra con ningún otro componente, se declara `NOT_APPLICABLE` y H5 se evalúa en el piloto Estándar.

---

## Métricas descartadas y por qué

Se registra para que no vuelvan a proponerse.

| Métrica propuesta en v0.1 | Motivo del descarte |
|---|---|
| Decisiones sin registrar | Lógicamente no contable: si se registrara, estaría registrada. Sustituida por "decisiones identificadas en retrospectiva sin DEC o ADR previo", que sí es contable y forma parte de M1 como control de validez |
| Tiempo perdido por contexto | Sin instrumento posible. M2 mide el mismo fenómeno de forma observable |
| Claridad del equipo / utilidad percibida / fricción | Sin varianza en un equipo de una persona. Se recogen como observación cualitativa, no como métrica |
| Tiempo desde intención a Project Seed | Depende de LIP-001, no de MB-PDS. Confunde la atribución |
| Documentos desactualizados | Depende de cuándo se mire. Se cubre indirectamente en la revisión de cadencia §12.5 |

---

## Evaluador

DEC-132 exige que la evaluación **no la realice únicamente quien redactó la metodología**.

| | Valor |
|---|---|
| Evaluador designado | _____________ |
| Modalidad | Persona ajena a la redacción · Modelo con brief no confirmatorio · Ambos |
| Fecha de designación | _____________ |

Si se opta por un modelo, el brief debe ser explícitamente no confirmatorio: instrucción de no validar automáticamente, separar hechos de supuestos, y registrar divergencias. El brief de la revisión externa de v0.1 sirve como referencia de forma.

Con umbrales preregistrados el rol del evaluador es verificar la medición, no interpretarla. Eso reduce, aunque no elimina, la dependencia de encontrar un tercero.

---

## Registro de congelamiento

Este documento se congela antes de iniciar el piloto. A partir de esa fecha, modificar una línea base o un umbral requiere Change Request con motivo registrado.

| | Valor |
|---|---|
| Fecha de congelamiento | _____________ |
| Proyecto piloto Ligero | _____________ |
| Fecha de inicio del piloto | _____________ |
| Aprobado por | JC / Main Brain |

---

## Clasificación final

Al cierre del piloto, cada hipótesis se clasifica **contra su umbral preregistrado**, no contra la impresión general:

`SOPORTADA` · `PARCIALMENTE SOPORTADA` · `NO SOPORTADA` · `EVIDENCIA INSUFICIENTE`

`EVIDENCIA INSUFICIENTE` es un resultado legítimo y frecuente en un primer piloto. No debe forzarse a `PARCIALMENTE SOPORTADA` para que el piloto parezca concluyente: MB-PDS declara explícitamente que un análisis debe terminar con decisión, pendiente, responsable y siguiente acción — y "no lo sabemos todavía, se mide en el siguiente piloto" es una de esas salidas válidas.
