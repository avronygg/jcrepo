---
title: Addendum — proyecto con cliente externo
project_code:
cliente:
contrato_referencia:
responsable:
mbpds_version: 0.4
---

# Addendum de cliente externo

> Se usa **junto con** `PROJECT.md`, no en su lugar. Cubre lo mínimo del Anexo I de MB-PDS
> para un proyecto de perfil Ligero con cliente.
> Si el proyecto es Estándar o Profundo, usa el Anexo I completo en vez de este resumen.

---

## 1. Obligaciones contractuales que afectan al desarrollo

> El contrato es fuente de autoridad **por encima** de MB-PDS. Si exige algo que la
> metodología no contempla, se incorpora. Si exige menos, prevalece MB-PDS.

| Obligación | Dónde consta | Quién la interpreta |
|---|---|---|
| | | |

**Contradicciones detectadas entre el contrato y algún control de MB-PDS:**

> Si hay alguna, se resuelve antes de construir. No durante.

---

## 2. Alcance contractual

> Es una baseline distinta del alcance de producto. Un cambio puede tocar una y no la otra.

**Qué se comprometió por escrito.**

-

**Formato y fecha de entrega comprometidos.**

**Criterios de aceptación contractuales.**

| # | Criterio | Cómo se verificará |
|---|---|---|
| | | |

**Diferencias detectadas entre lo comprometido y lo que resuelve el problema del cliente.**

> Esto es un hallazgo, no un detalle de ejecución. Se escala antes de construir:
> es la causa más común de conflicto al final de un proyecto.

---

## 3. Datos del cliente

| Campo | Valor |
|---|---|
| Qué datos se tratan | |
| De quién son | |
| Base y finalidad del tratamiento | |
| Clasificación | pública / interna / confidencial / personal / regulada |
| Dónde residen y qué copias existen | |
| Quién de la agencia accede | |
| ¿Se envían a proveedores de IA? | Si sí, requiere **autorización explícita del cliente**, no solo interna |
| Retención | |
| **Devolución o eliminación al cierre** | |

> La devolución o eliminación es **requisito de cierre del proyecto**, no una cortesía posterior.

---

## 4. Entregables y propiedad intelectual

| Entregable | Formato | Licencia o cesión | ¿Queda copia en la agencia? |
|---|---|---|---|
| | | | |

**Componentes de terceros incorporados.**

| Componente | Licencia | ¿Compatible con la cesión pactada? |
|---|---|---|
| | | |

> Este es el punto de mayor riesgo. Una dependencia con licencia incompatible descubierta
> después de entregar no se parchea: se reescribe. La verificación es obligatoria en
> cualquier perfil cuando hay entrega a un tercero.

---

## 5. G-ACC — Aceptación del cliente

> **Gate bloqueante.** Va antes de G8 cuando hay despliegue, y antes del cierre cuando no lo hay.
> No es G5 ni G6: verifica que el cliente reconoce formalmente haber recibido lo comprometido.

- [ ] El alcance entregado corresponde al alcance contractual vigente
- [ ] El cliente recibió el entregable en el formato comprometido
- [ ] La aceptación consta **por escrito**, con fecha y persona identificada
- [ ] Los criterios de aceptación contractuales se verificaron uno a uno con evidencia
- [ ] Las discrepancias abiertas están registradas con plan acordado
- [ ] Lo no entregado está declarado y aceptado como tal
- [ ] Se identificó quién opera el entregable a partir de la aceptación
- [ ] Obligaciones posteriores declaradas: garantía, soporte, formación

**Aceptación**

| Campo | Valor |
|---|---|
| Por el cliente — nombre, cargo, fecha | |
| Por la agencia — nombre, cargo, fecha | |
| Modalidad | expresa / tácita por vencimiento de plazo |
| Si es tácita: plazo aplicable y fecha en que se produjo | |

> Un gate no se cierra con "el cliente no dijo nada". Si el contrato prevé aceptación
> por silencio, se registra igual la fecha de entrega, el plazo y la fecha efectiva.

**Discrepancias abiertas**

| ID | Descripción | Severidad | Plan acordado | Fecha de cierre |
|---|---|---|---|---|
| | | | | |

**Resultado G-ACC:** `APPROVED` · `APPROVED_WITH_CONDITIONS` · `REWORK_REQUIRED` · `REJECTED`
**Revisor:** __________ **Fecha:** __________

---

## 6. Traspaso, garantía y soporte

| Campo | Valor |
|---|---|
| Quién opera el entregable a partir de la aceptación | |
| ¿Se revisó el manual de operación **con** el receptor? | No basta con enviarlo |
| Garantía: período, alcance, canal, tiempos | |
| Qué cuenta como defecto cubierto y qué como mejora | Sin esta distinción, toda solicitud posterior es discusión |
| Soporte posterior: existe / no existe, y su alcance | |
| Formación entregada | |

**Credenciales y accesos al cierre**

| Acceso | Transferido | Revocado | Vigente y por qué |
|---|---|---|---|
| | | | |

> Un acceso de la agencia que sobrevive al proyecto sin acuerdo es un hallazgo de seguridad.

---

## 7. Cambios con impacto económico

| Fecha | Cambio | ¿Impacta el alcance contractual? | ¿Aprobado por el cliente? | Quién |
|---|---|---|---|---|
| | | | | |

> Un cambio con impacto contractual **no se ejecuta** antes de la aprobación del cliente,
> por pequeño que parezca técnicamente.

---

## 8. Roles del lado del cliente

| Rol | Nombre | Para qué |
|---|---|---|
| Sponsor del cliente | | Autoridad de decisión. Quien acepta en G-ACC |
| Interlocutor único | | Punto de contacto declarado en ambos sentidos |
| Responsable de contrato | | Interpreta el alcance contractual |

> Sin sponsor designado, G-ACC no puede cerrarse. Sin interlocutor único aparecen
> compromisos paralelos que nadie registró.
