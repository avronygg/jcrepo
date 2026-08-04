---
document_id: MB-PDS-PILOT-LIGERO-RUNBOOK
title: Cómo ejecutar el piloto Ligero de MB-PDS
version: 1.0
status: ACTIVE
owner: Juan Carlos Carrasco Silva — propietario metodológico
mbpds_version: 0.4
date: 2026-08-04
---

# Cómo ejecutar el piloto Ligero

Una página de instrucciones y cuatro archivos —cinco si hay cliente externo. Si necesitas más que esto para empezar, el perfil Ligero está mal diseñado y el piloto ya te dio su primer resultado.

---

## Qué estás probando

**No estás probando el proyecto. Estás probando MB-PDS.**

El proyecto es el instrumento. Lo que se valida es si la metodología ayuda o estorba en el caso más frecuente y menos crítico, que es donde más se va a usar y donde el exceso de proceso hace más daño a la adopción.

Por eso el criterio de éxito del piloto **no** es que el proyecto salga bien. Un proyecto que sale bien con un overhead del 40% es un fracaso metodológico.

---

## Qué proyecto elegir

Uno real, acotado y reversible, que ibas a hacer de todas formas.

**Sirve:** una mejora pequeña sobre algo existente; una automatización no crítica; una herramienta interna simple; una exportación o reporte; un ajuste de interfaz; una integración de bajo riesgo.

**No sirve:** nada que toque pagos, datos personales o financieros, permisos multiempresa, secretos, migraciones destructivas u obligaciones legales. Todo eso sale de Ligero por elevador automático, y el kit te lo va a decir en la primera casilla.

**Tampoco sirve** un proyecto inventado para el piloto. Si no lo ibas a hacer, el overhead que midas no es real: nadie escatima esfuerzo en un ejercicio.

**Duración razonable:** entre unos días y dos o tres semanas. Más corto no genera suficientes puntos de medición; más largo retrasa la calibración de los otros dos perfiles.

---

## Antes de empezar — tres cosas, una sola vez

1. **Congela la hoja de métricas.** `MB-PDS_Pilot_Metrics_Baseline_v1.0.md`, con línea base y umbrales. Después de la fecha de congelamiento, cambiar un umbral requiere Change Request. Si no tienes línea base para alguna métrica, declara una estimación documentada con su método — pero declárala **antes**.
2. **Designa evaluador.** Una persona de un equipo distinto al que ejecuta el piloto. Con umbrales preregistrados su papel es verificar la medición, no interpretarla, así que el listón es bajo.
3. **Congela la versión de la fuente conceptual** que sirve de patrón. Durante el piloto, lo que aprendas no la modifica: se acumula y se aplica después. Si no, MB-PDS se valida contra un blanco que él mismo está moviendo.

---

## Los cuatro archivos

Copia la carpeta del kit a donde viva el proyecto. Nada más.

| Archivo | Para qué | Cuándo se toca |
|---|---|---|
| `PROJECT.md` | Definición, diseño, alcance, estado, gates y medición | Al empezar, y cada vez que cambie el estado |
| `DECISIONS.md` | Decisiones, riesgos y deuda | Solo cuando haya algo **material** |
| `TEST_AND_RELEASE.md` | Pruebas, evidencia, release y reversión | En F5 y antes de publicar |
| `D8_LITE.md` | Reanudación | Al terminar cada sesión de trabajo |
| `ADDENDUM_CLIENTE.md` | Contrato, alcance contractual, datos, entregables, G-ACC y traspaso | **Solo si hay cliente externo.** Al empezar y antes de entregar |

---

## El recorrido

### Día 1 — Encuadre y definición

Abre `PROJECT.md`. Completa §1 clasificación, §2 definición y §3 alcance.

Marca las diez casillas de elevadores automáticos. **Si marcas una sola, detente:** el proyecto no es Ligero y este kit no aplica. Eso también es un resultado del piloto y conviene anotarlo.

Escribe el criterio de detención. Una línea.

Cierra **G1** en la tabla de §7. Es **bloqueante**: no se construye sin él. Lo verifica alguien que no vaya a implementar, y anota cuántos minutos le tomó.

> Tiempo objetivo: menos de una hora. Si te toma más, anótalo en §9 fricción.

### Día 1 o 2 — Diseño y preparación

Completa §4 diseño funcional y §5 unidades de trabajo. Cada unidad necesita criterio de aceptación antes de marcarse Ready.

Cierra el **Checkpoint Ready**.

> Aquí es donde se juega el valor de la metodología: si al llegar a construcción tienes que inventar una regla que no está escrita, el checkpoint falló y hay que anotarlo.

### Construcción

Trabaja normal. Marca `Done` en §5 cuando la unidad cumpla su Definition of Done.

Toca `DECISIONS.md` **solo** si aparece algo material. Si al final del proyecto esa tabla está vacía, revisa si de verdad no hubo decisiones o si se tomaron sin registrar.

Actualiza `D8_LITE.md` al terminar cada sesión. Es lo que M2 mide.

Cierra **G5** cuando el alcance esté construido.

### Validación

Abre `TEST_AND_RELEASE.md`. Plan de pruebas, ejecución, evidencia.

Cierra **G6** con el checklist breve. Es **bloqueante**. Se verifica evidencia, no casillas: un checklist completo sin evidencia enlazada no pasa.

### Publicación, si aplica

Checklist **G8**, **bloqueante**. El GO lo emite una persona con autoridad de release, nunca un agente. Verificación posterior.

**Si hay cliente externo:** antes de G8 va **G-ACC**, también bloqueante. Ver `ADDENDUM_CLIENTE.md`.

### Operación inicial, si queda en uso

Tras unos días de uso real, checklist **G9**. Cierra en §10 de `PROJECT.md`.

---

## Cómo medir sin que duela

La instrumentación está dentro de los archivos de trabajo a propósito. Si medir requiriera una herramienta aparte, no se haría, y la validación fracasaría por logística en lugar de por método.

**M4, overhead — la más importante.** Al cerrar cada bloque de trabajo, dos números en la tabla de §8. Solo cuenta el tiempo que no existiría sin MB-PDS: rellenar estos archivos, preparar gates, actualizar registros. **No cuenta** diseñar, decidir el alcance ni escribir tests — eso es trabajo del proyecto que la metodología ordena, no trabajo que añade.

> Hay algo reflexivo aquí que conviene ver: el tiempo que dedicas a rellenar el kit **es** el numerador de M4. El kit se está midiendo a sí mismo.

**M1, cambios de alcance.** Una fila cada vez que cambie el alcance después de G1. Marca si es material según §3.1.

**M2, reanudación.** Cada vez que retomes tras un corte de un día o más: hora de inicio, hora de la primera acción que modifica algo, y si el D8-lite bastó.

**M3 y M5.** Probablemente `NOT_APPLICABLE` en un Ligero. Declararlo es un resultado válido; forzarlas produce ruido.

**§9 fricción — lo más valioso.** Cada vez que MB-PDS te haga perder tiempo, te obligue a algo que no aporta, o resulte ambiguo. Los números dicen si funcionó; esta tabla dice qué arreglar. Es artefacto obligatorio en todo proyecto, no solo en el piloto.

**Tiempo de verificación de gates.** El revisor anota cuántos minutos tardó en cada gate bloqueante. Es la señal que detecta si un gate cuesta más de lo que protege.

---

## Al cerrar

1. Completa §10 de `PROJECT.md`.
2. Suma M4 y calcula el porcentaje.
3. Clasifica cada hipótesis **contra su umbral preregistrado**: `SOPORTADA` · `PARCIALMENTE SOPORTADA` · `NO SOPORTADA` · `EVIDENCIA INSUFICIENTE`.
4. Pasa la tabla de fricción al backlog de la siguiente versión.
5. Entrega al evaluador designado.

`EVIDENCIA INSUFICIENTE` es un resultado frecuente y legítimo en un primer piloto. No lo fuerces a `PARCIALMENTE SOPORTADA` para que parezca concluyente.

---

## Cuándo detener el piloto antes de tiempo

Detener es un resultado, no un fracaso. Hazlo si:

- El overhead supera claramente el umbral en la primera semana. Ya sabes lo que necesitabas saber: el perfil Ligero está sobredimensionado. Corrige y vuelve a empezar.
- El proyecto resulta no ser Ligero. Anota por qué la clasificación inicial falló: es un hallazgo sobre §5, que es el mecanismo más delicado de la metodología.
- El proyecto se cancela por razones propias. Los datos parciales de M4 siguen sirviendo.

---

## Qué NO hacer

- No completes secciones que no aplican para que el documento se vea completo. Usa `NOT_APPLICABLE — motivo`.
- No inventes decisiones para llenar `DECISIONS.md`.
- No pospongas la medición al final: M4 y M2 no se reconstruyen de memoria.
- No arregles MB-PDS mientras lo usas. Anota la fricción y sigue. Cambiar la metodología durante su propia validación invalida el resultado.
- No conviertas esto en un proyecto. Es un instrumento para medir otra cosa.
