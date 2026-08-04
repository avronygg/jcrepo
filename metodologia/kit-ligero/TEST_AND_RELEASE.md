---
title: Pruebas, evidencia y release
project_code:
version:
estado:
responsable:
---

# Pruebas, evidencia y release

> Cubre G6 y G8 en perfil Ligero, con checklist breve en lugar de informe formal.
> La regla mínima no negociable: toda capacidad tiene criterio de aceptación,
> caso normal, caso de error relevante y evidencia de resultado.

---

## 1. Plan de pruebas

| # | Qué se prueba | Tipo | Resultado esperado |
|---|---|---|---|
| T-01 | | caso normal | |
| T-02 | | error relevante | |
| T-03 | | permisos | |
| T-04 | | borde o dato vacío | |

**Tipos aplicables en Ligero.** Aceptación siempre. Exploratoria siempre, con alcance breve. Unitarias si hay lógica de cálculo, validación o estado. Integración si toca otro componente. Permisos si hay más de un rol. Migración si hay migración, en cualquier perfil.

**Fuera de prueba, y por qué.**

-

---

## 2. Evidencia

> Evidencia válida en Ligero: checklist, captura, prueba manual, demo, log, aceptación de usuario.
> Debe identificar versión, responsable, resultado y fecha.
>
> **No es evidencia:** "funciona", "se ve bien", "no apareció error", "probé una vez",
> "la lógica parece correcta", "dos modelos coincidieron".

| Test | Versión | Ambiente | Fecha | Resultado | Evidencia | Defecto |
|---|---|---|---|---|---|---|
| T-01 | | | | | | |

**Resultados:** `PASS` · `PASS_WITH_KNOWN_ISSUES` · `FAIL` · `BLOCKED` · `NOT_RUN` · `NOT_APPLICABLE`

**Defectos abiertos aceptados.**

| Defecto | Severidad | Riesgo aceptado | Responsable | Plan |
|---|---|---|---|---|
| | | | | |

---

## 3. Checklist G6 — Validación

- [ ] Criterios de aceptación cumplidos
- [ ] Caso normal probado con evidencia
- [ ] Error relevante probado con evidencia
- [ ] Permisos verificados, o `NOT_APPLICABLE — motivo`
- [ ] Defectos críticos cerrados
- [ ] Defectos aceptados registrados con responsable
- [ ] Reversión posible y verificada

**Resultado G6:** ____________ **Fecha:** __________

---

## 4. Release

| Campo | Valor |
|---|---|
| Versión | |
| Alcance liberado | |
| Ambiente | |
| Fecha | |
| Responsable de release | |

**Cambios.**

-

**Problemas conocidos.**

-

---

## 5. Reversión

> Un mecanismo de recuperación que no se ha ejecutado no está demostrado.
> En Ligero basta con verificar que la reversión es posible; no se exige ensayo formal.

| Campo | Valor |
|---|---|
| Cómo se revierte | |
| Quién puede revertir | |
| Tiempo estimado | |
| ¿Hay backup o copia previa? | |
| ¿Se verificó que la reversión funciona? | |

---

## 6. Checklist G8 — Publicación

> Solo si el proyecto se despliega.

- [ ] Alcance congelado
- [ ] G6 aprobado
- [ ] Versión identificada
- [ ] Backup o copia previa cuando aplica
- [ ] Reversión verificada
- [ ] Responsable operativo asignado
- [ ] Riesgos residuales aceptados
- [ ] **GO/NO-GO emitido por una persona** — ningún agente puede emitirlo

**Decisión:** `GO` · `GO_WITH_CONDITIONS` · `NO_GO` · `ROLLBACK_PREPARED` · `DEFERRED`
**Emitida por:** __________ **Fecha:** __________

---

## 7. Verificación posterior

| Qué se verificó | Resultado | Fecha |
|---|---|---|
| El sistema responde | | |
| La capacidad nueva funciona en real | | |
| No se rompió nada existente | | |

**Resultado del release:** `SUCCESS` · `SUCCESS_WITH_ISSUES` · `ROLLED_BACK` · `FAILED`

---

## 8. Checklist G9 — Operación inicial

> Solo si queda en operación con usuarios. Se ejecuta tras un período breve de uso real.

- [ ] Sin incidentes críticos abiertos
- [ ] La capacidad se está usando
- [ ] Responsable operativo confirmado
- [ ] Deuda registrada y priorizada
- [ ] D8-lite actualizado
- [ ] Aprendizajes anotados para Digital Brains

**Resultado G9:** ____________ **Fecha:** __________
