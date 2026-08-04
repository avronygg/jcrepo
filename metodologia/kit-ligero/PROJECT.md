---
title:
project_code:
fecha_inicio:
estado: ACTIVE
responsable:
perfil: LIGERO
mbpds_version: 0.5
cliente_externo: no
---

# [Nombre del proyecto]

> **Cómo usar este archivo.** Es el único documento de definición, diseño y estado del proyecto.
> Reemplaza a Project Seed ampliado, Product Definition, Functional Design y Project Index.
> Las líneas que empiezan con `>` son guía: bórralas al completar.
> Si una sección no aplica, escribe `NOT_APPLICABLE — motivo`. No la dejes vacía.

---

## 1. Clasificación MB-PDS

| Campo | Valor |
|---|---|
| Perfil propuesto | LIGERO |
| Perfil aprobado | |
| Dimensiones dominantes | |
| Autonomía de agentes concedida | A0 / A1 · A2 requiere autorización explícita y registrada (§0b del estándar técnico) · ambiente: |
| Controles especializados | |
| Motivo de la clasificación | |
| Fecha / Responsable | |

**Verificación de elevadores automáticos.** El perfil Ligero no es válido si alguna casilla se marca. Marcar aunque sea una obliga a subir a Estándar.

- [ ] Producción con datos reales sensibles
- [ ] Permisos multiempresa
- [ ] Pagos
- [ ] Secretos
- [ ] Migraciones destructivas
- [ ] Acceso administrativo
- [ ] Obligaciones legales
- [ ] Publicaciones reputacionales relevantes
- [ ] Acciones irreversibles
- [ ] Autonomía de agentes A3 o superior en cualquier ambiente

> Si marcaste alguna, detente aquí. Este kit no sirve: el proyecto es Estándar y necesita la estructura completa.

---

## 2. Definición

> Cubre el gate G1, que en perfil Ligero va integrado en este documento.

**Problema.**

**Quién lo experimenta.**

**Qué resultado necesita.**

**Evidencia de que vale la pena resolverlo.**

**Cómo sabremos si funcionó.**

---

## 3. Alcance

**Dentro.**

-

**Fuera — no objetivos.**

| Capacidad excluida | Motivo | Condición de reconsideración |
|---|---|---|
| | | |

**Criterio de detención.**

> Una línea: bajo qué condición este proyecto no continúa. Definirlo ahora cuesta un minuto;
> definirlo después se hace siempre contra la inversión ya realizada.

---

## 4. Diseño funcional

> Cubre F2. Suficiente para que nadie tenga que inventar reglas durante la implementación.

**Flujo principal.**

1.

**Excepciones y errores relevantes.**

**Estados y transiciones**, si aplica.

**Permisos: quién puede hacer qué.**

**Datos que toca.**

| Dato | Propietario | Sensibilidad | ¿Sale del sistema? |
|---|---|---|---|
| | | | |

---

## 5. Unidades de trabajo

> Cada fila debe cumplir la Definition of Ready antes de pasar a construcción:
> propósito, actor, alcance, criterios de aceptación, dependencias, datos, permisos,
> estados, errores, diseño suficiente, pruebas previstas, y ninguna decisión bloqueante abierta.

| # | Unidad | Criterio de aceptación | Ready | Done |
|---|---|---|:---:|:---:|
| 1 | | | ☐ | ☐ |
| 2 | | | ☐ | ☐ |

**Definition of Done, para este proyecto.** Una unidad está terminada cuando cumple su criterio de aceptación, tiene al menos una prueba de caso normal y una de error relevante, respeta los permisos de §4, maneja errores, está documentada en lo mínimo necesario y no deja defectos críticos conocidos.

---

## 6. Estado actual

> Esta sección sustituye al Project Index. Manténla al día: es lo primero que se lee al retomar.

| Campo | Valor |
|---|---|
| Fase | |
| Gate abierto | |
| Bloqueantes | |
| **Próxima acción exacta** | |

> La próxima acción debe ser ejecutable. "Continuar con el proyecto" no lo es.
> "Abrir el módulo de exportación, implementar el filtro por fecha y agregar el test de rango vacío" sí.

---

## 7. Registro de gates

> En perfil Ligero los gates se resuelven con checklist breve, no con Gate Record formal.
> Registra fecha, resultado y próxima acción. Nada más.

| Gate | Alcance | Fecha | Revisor | Min. verif. | Resultado | Próxima acción |
|---|---|---|---|---:|---|---|
| **G1 Definición — BLOQUEANTE** | proyecto | | | | | |
| Checkpoint Ready | | | | | | |
| G2 Arquitectura | | | | | | |
| G3.a Datos y seguridad — diseño | | | | | | |
| G3.c Datos y seguridad — evidencia | | | | | | |
| G4 Foundation | | | | | | |
| G5 Funcional | | | | | | |
| **G6 Validación — BLOQUEANTE** | | | | | | |
| G-ACC Aceptación cliente | | | | | | |
| **G8 Producción — BLOQUEANTE** | | | | | | |
| G9 Operación inicial | | | | | | |

> **Revisor de Gate:** cualquier persona con perfil adecuado que **no haya participado en la implementación**.
> **Min. verif.:** cuántos minutos tardó en verificar. Si verificar cuesta más que construir, el problema es el gate.
> **G-ACC** solo si hay cliente externo. Es bloqueante y va antes de G8.
> Un gate bloqueante no se aprueba porque el documento exista, sino porque la **evidencia** existe.

Resultados posibles: **los de §7.2 de MB-PDS**, que es su fuente canónica única. No se repiten aquí para que no diverjan.

> G2, G3.a, G3.c y G4 son condicionales en Ligero: obligatorios si hay integración, datos propios, permisos, secretos, repositorio o despliegue propio. Marca «no aplica — motivo» si no es el caso; no borres la fila. Fuente canónica: §7.7.
> G8 y G9 solo si el proyecto se despliega y queda en operación con usuarios.

---

## 8. Medición del piloto metodológico

> Esto no es parte del proyecto: es la instrumentación de MB-PDS.
> Está aquí para que medir cueste segundos y no se abandone a la semana.

### M4 — Overhead metodológico

Anota al cierre de cada bloque de trabajo. **Solo cuenta el tiempo que no existiría sin MB-PDS**: rellenar estos archivos, preparar y ejecutar gates, actualizar registros. No cuenta diseñar, decidir el alcance ni escribir tests: eso es trabajo del proyecto.

| Fecha | Horas del proyecto | Horas de metodología | Qué se hizo en las de metodología |
|---|---:|---:|---|
| | | | |

**Total al cierre:** ____ h proyecto · ____ h metodología · **overhead = ____ %**

### M1 — Cambios de alcance después de G1

| Fecha | Qué cambió | ¿Material? (§3.1) | Aprobado |
|---|---|---|---|
| | | | |

**Total de cambios materiales aprobados tras G1:** ____

### M2 — Reanudación tras interrupción

Anota cada vez que retomes el proyecto después de un corte de un día o más.

| Fecha | Hora de inicio | Hora de la primera acción productiva | Minutos | ¿Bastó el D8-lite? |
|---|---|---|---:|---|
| | | | | |

**Mediana al cierre:** ____ minutos

### M3 y M5

| Métrica | Valor | Nota |
|---|---|---|
| M3 — Hallazgos de seguridad o datos antes de G6 / total | / | `NOT_APPLICABLE` si el proyecto no toca datos ni permisos |
| M5 — Contratos rotos o accesos a datos ajenos | | `NOT_APPLICABLE` si no integra con nada |

> Declarar `NOT_APPLICABLE` es un resultado legítimo. Forzar una métrica que no aplica
> produce ruido y hace que la validación parezca más concluyente de lo que es.

---

## 9. Fricción metodológica

> **Artefacto obligatorio en todo proyecto** (§15.8), no solo durante el piloto.
> Anota cada vez que MB-PDS te haga perder tiempo, te obligue a algo que no aporta,
> o resulte ambiguo. Va directo al backlog de la siguiente versión.

| Fecha | Qué produjo fricción | Sección | Coste aprox. | Qué habría preferido |
|---|---|---|---|---|
| | | | | |

**Ítems donde otro revisor habría decidido distinto**

> Si crees que otra persona habría verificado algo de otra forma, anótalo:
> es el indicador de que el criterio no es objetivo y hay que corregirlo.

| Gate | Ítem | Por qué es ambiguo |
|---|---|---|
| | | |

**Cierre**

- ¿El perfil asignado fue el correcto?
- ¿El overhead fue proporcional al riesgo controlado?
- Si tuvieras que eliminar una sola cosa de MB-PDS, ¿cuál?

> Un registro de fricción vacío al cierre no significa que la metodología fuera perfecta.
> Significa que no se usó, o que nadie se sintió autorizado a decirlo.

---

## 10. Cierre

| Campo | Valor |
|---|---|
| Fecha de cierre | |
| Resultado | |
| Alcance entregado | |
| Alcance no entregado | |
| Deuda transferida | |
| Riesgos residuales | |
| Responsable operativo | |
| Aprendizajes para Digital Brains | |
