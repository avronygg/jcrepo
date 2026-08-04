# Molde de historias de usuario

> **Qué es.** El formato estándar para convertir el plan de un módulo en historias de usuario priorizadas. Se usa igual en todos los proyectos, para que el backlog tenga siempre la misma forma.
>
> **Cuándo se usa.** Después de que el `CLAUDE.md` del módulo esté completo y validado contra el estándar. Las historias se generan a partir de ese plan ya cerrado.
>
> **Regla de aprobación, no negociable.** El agente redacta las historias y propone una prioridad, pero **nada se desarrolla sin aprobación explícita**. El desarrollo avanza **una historia a la vez**, y cada una empieza solo cuando se aprueba.

---

## Flujo completo

**Preparación**

1. Importar el estándar desde el submódulo y copiar el molde de módulo como `CLAUDE.md` del módulo.
2. Pasar el plan del módulo.
3. Completar el `CLAUDE.md` con ese plan. El agente lo cruza contra el estándar, pregunta lo que falte o lo que choque, y deja la ficha definida por completo.
4. **Validar la ficha contra el estándar**: no debe contradecir el aislamiento entre módulos, la protección de datos ni el resto. Si algo choca, se resuelve aquí, antes de seguir.

**Historias**

5. Crear las historias a partir del plan ya cerrado, con una propuesta de prioridad.
6. Revisar: el responsable las ajusta y confirma.
7. Aprobar: quedan listas y ordenadas.

**Desarrollo**

8. Desarrollar por prioridad, una historia a la vez, solo tras aprobación.

---

## Qué contiene cada historia

1. **ID** — identificador corto y único, para poder referenciarla.
2. **Título** — una línea que la resume.
3. **Rol** — quién la necesita.
4. **Objetivo** — qué quiere hacer.
5. **Beneficio** — para qué lo quiere. Justifica que la historia exista.
6. **Criterios de aceptación** — condiciones concretas y verificables, en formato dado / cuando / entonces.
7. **Prioridad** — núcleo, usable o extra.
8. **Dependencias** — si necesita otro módulo, cuál es **y qué pasa si ese módulo no está**.
9. **Datos personales involucrados** — si toca datos de personas y si requiere consentimiento.
10. **Notas y supuestos** — lo pendiente de confirmar.

---

## Niveles de prioridad

- **Núcleo** — la función central sin la cual el módulo no tiene sentido.
- **Usable** — lo que lo hace funcional de verdad para el día a día.
- **Extra** — suma valor pero no es esencial.

Las historias con dependencias de otros módulos se marcan aparte, siempre con su plan B.

---

## Plantilla copiable

```
#### HU-00 · [Título]
- Rol: Como [rol]
- Objetivo: quiero [acción]
- Beneficio: para [resultado]
- Criterios de aceptación:
  - Dado [contexto], cuando [acción], entonces [resultado esperado].
  - Dado [contexto], cuando [acción], entonces [resultado esperado].
- Prioridad: [núcleo | usable | extra]
- Dependencias: [ninguna | módulo X] — Si no está: [qué hace el módulo en ese caso]
- Datos personales: [ninguno | cuáles] — Consentimiento: [no aplica | requerido]
- Notas y supuestos: [pendientes por confirmar]
```

---

## Correspondencia con MB-PDS

Una historia de este molde equivale a la **unidad de trabajo** de MB-PDS. Los campos de criterios de aceptación y de dependencias con degradación cubren buena parte de su Definition of Ready.

Lo que este molde **no** cubre y MB-PDS sí exige: el corte vertical —una historia debe atravesar todas las capas y dejar algo demostrable, no ser una capa completa sin uso—, y la Definition of Done, que incluye pruebas, evidencia y documentación actualizada. Ver §6 y §10 de MB-PDS.
