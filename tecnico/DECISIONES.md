---
document_id: EST-TEC-DECISIONES
title: Decisiones del Estándar Técnico de Agencia
version: 1.0
status: ACTIVE
last_updated: 2026-08-04
language: es-CL
---

# Decisiones del Estándar Técnico de Agencia

Una nota por decisión que altera un control del estándar. Sirve para que dentro de seis meses nadie tenga que preguntar por qué algo es así, y para que los agentes de IA también lo sepan.

## Formato

Cada decisión responde cinco cosas:

1. **Qué se decidió**
2. **Cuándo**
3. **Por qué** — el problema que resolvía
4. **Qué se descartó** y por qué
5. **¿Contradice MB-PDS?**
   - [ ] No — es materia de este documento según el Anexo H.7 de MB-PDS, o no la toca
   - [ ] Sí, y es **más estricta** que MB-PDS → válido, no requiere nada más
   - [ ] Sí, y es **menos estricta** → requiere excepción registrada antes de aprobarse
   - [ ] No está claro qué documento manda → se resuelve añadiendo la fila a H.7, no caso a caso

La quinta pregunta es obligatoria y es el único control contra la deriva silenciosa entre este estándar y MB-PDS.

---

## Decisiones

### EST-001 — El estándar técnico es de agencia, no de un producto

**Qué se decidió.** El reglamento técnico —stack, contrato de enchufe, datos, seguridad, privacidad, pruebas, observabilidad, despliegue y sistema de diseño— es común a todo desarrollo de la agencia y vive en el repositorio `standards`. Lo exclusivo de cada producto queda en su especialización.

**Cuándo.** 2026-08-04.

**Por qué.** El objetivo declarado es que todo desarrollo comparta kit tecnológico, protocolos, conectividad y seguridad. Ese reglamento ya estaba escrito, pero dentro de un producto concreto, lo que impedía que otro proyecto lo heredara sin copiarlo.

**Qué se descartó.** Fusionar el estándar técnico con MB-PDS en un solo documento: seguridad, datos y despliegue quedan tratados en ambos y divergirían, que es el fallo del que provinieron doce de las contradicciones detectadas en la revisión de MB-PDS v0.1. También se descartó dejar el estándar dentro del repositorio del producto: invierte la jerarquía y obliga a copiarlo para reutilizarlo.

**¿Contradice MB-PDS?** No. Es la figura de especialización sectorial que el Anexo H de MB-PDS ya prevé, inscrita en H.6.

---

### EST-002 — La marca no vive en el sistema de diseño

**Qué se decidió.** El sistema de diseño de agencia define la **forma** —qué debe existir como token, escalas, movimiento, páginas de estado, auditoría móvil, accesibilidad—. Los **valores** de marca —paleta, tipografía, logotipo— pertenecen a cada producto o cliente y viven en su especialización.

**Cuándo.** 2026-08-04.

**Por qué.** El sistema de diseño de origen mezclaba ambas cosas. Mientras el único destinatario fuera un producto propio eso no molestaba; en cuanto la agencia construye para un cliente con su propia identidad, un sistema de diseño con la paleta incrustada no se puede reutilizar. Separarlos hace que llegue un cliente nuevo, se cambie un archivo, y todo lo demás siga aplicando.

**Qué se descartó.** Mantener un sistema de diseño único con la identidad de un producto: obligaría a cada proyecto de cliente a partir de cero, que es exactamente lo que este estándar existe para evitar.

**¿Contradice MB-PDS?** No. MB-PDS no trata diseño; esta es materia propia del estándar técnico según H.7.

---

### EST-003 — Se opera en A1 salvo autorización explícita

**Qué se decidió.** La regla de comunicación con el equipo —una cosa a la vez, con aprobación— fija el techo de autonomía de agentes de IA en **A1** para todo trabajo de la agencia. Subir de ahí requiere autorización explícita y registrada para un proyecto y un ambiente concretos.

**Cuándo.** 2026-08-04.

**Por qué.** Buena parte del equipo no son desarrolladores profesionales. Un agente que ejecuta sin explicar produce trabajo que nadie puede revisar, y la revisión es lo único que evita que un error se descubra en producción.

**Qué se descartó.** Adoptar los niveles A2 y A3 de MB-PDS tal como están escritos. No porque estén mal —son razonables para un equipo técnico— sino porque este equipo no es ese.

**¿Contradice MB-PDS?** **No.** Bajar el techo de autonomía no constituye contradicción ni requiere excepción registrada: MB-PDS §9.1 define A0–A4 como un techo que cualquier regla de rango superior puede bajar, y DEC-155 lo dice de forma expresa. Ver §0b de `ESTANDAR.md`.

---

## Reglas de este registro

- Una decisión sustituida no se elimina. Cambia a `SUPERSEDED` y enlaza la que la reemplaza.
- Una decisión refinada no cambia de estado. Se anota cuál la refina.
- Ningún cambio a `tecnico/ESTANDAR.md` ni a `tecnico/DISENO.md` se aplica sin su decisión aquí.
- Una decisión sin la quinta pregunta respondida está incompleta y no se aprueba.
