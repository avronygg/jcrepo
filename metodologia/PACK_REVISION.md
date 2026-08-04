---
document_id: MB-PDS-PACK-REVISION-EQUIPOS
title: MB-PDS — Pack de revisión para equipos, antes de declararla obligatoria
version: 1.0
status: ACTIVE
destinatario: Dos personas de equipos distintos
tiempo_estimado: Una tarde
date: 2026-08-04
---

# Revisión de MB-PDS antes de declararla obligatoria

## Para qué te pedimos esto

MB-PDS va a ser la base obligatoria para empezar cualquier desarrollo de la agencia. La escribió muy poca gente. Tú vas a tener que usarla.

Una metodología obligatoria redactada sin quienes deben aplicarla tiende a cumplirse **de forma y no de fondo**: se rellenan los documentos para pasar el control y el riesgo sigue sin controlarse. Desde dentro eso no se ve, porque los documentos quedan impecables.

**Tu trabajo no es aprobar el contenido ni votar.** Es detectar lo que desde dentro no se ve: dónde esto te haría perder tiempo sin ganar nada, dónde no se entiende, y dónde pide algo que en la práctica no vas a poder hacer.

**Decir "esto sobra" es el resultado más valioso que puedes entregar.** Nadie va a defender el texto.

---

## Qué leer

Solo esto:

**`MB-PDS_Proposed_v0.4.md`, Parte I, secciones 1 a 17.** Unas 25 páginas. Para de leer al llegar a "PARTE II — ANEXOS NORMATIVOS".

Si trabajas con clientes externos, añade el **Anexo I**. Son cuatro páginas más y es la parte con menos rodaje.

No leas las plantillas ni el resto de anexos. Si te hacen falta, ese ya es un hallazgo.

---

## Las seis preguntas

Responde con ejemplos concretos de proyectos que hayas hecho, no en abstracto. Un "creo que sobra" sin caso detrás es difícil de accionar; un "en el proyecto X esto me habría costado dos días y no habría evitado nada" se acciona solo.

### 1. Perfiles — §5

Piensa en los últimos tres proyectos en los que trabajaste. Clasifícalos con las doce dimensiones y las reglas de §5.5.

- ¿El perfil que sale es el que habrías elegido tú?
- ¿Alguno queda Profundo cuando en la práctica fue perfectamente manejable como algo más liviano, o al revés?
- ¿Alguna de las doce dimensiones te resultó imposible de evaluar sin información que no tenías al empezar?

### 2. Los tres gates bloqueantes — §15.2

G1 antes de construir, G6 antes de liberar, G8 antes de producción.

- ¿Alguno de esos tres te habría detenido en un proyecto real donde detenerse habría sido un error?
- ¿Falta alguno? ¿Sobra alguno?
- Mira el checklist de G6 y G8 en la Parte III. ¿Podrías completarlos con la evidencia que **normalmente** generas, o exigen producir cosas solo para el checklist?

### 3. Lo que costaría de más — §11.4 y §5.10

Mira la matriz de artefactos por perfil.

- Para un proyecto Estándar típico tuyo, ¿cuánto tiempo extra estimas que costaría todo esto? Un número aproximado sirve.
- ¿Qué tres artefactos de esa matriz eliminarías primero?
- El documento estima el overhead de un Estándar en "días distribuidos a lo largo del proyecto". ¿Te parece realista, optimista o absurdo?

### 4. Lo que no se entiende

- ¿Qué párrafo tuviste que leer dos veces?
- ¿Qué término se usa sin explicar?
- ¿En qué punto pensaste "esto depende de a quién le preguntes"? Eso último es lo más importante: significa que dos revisores llegarían a resultados distintos, y entonces el criterio no sirve como control.

### 5. Lo que no vas a poder hacer

Sé literal, no diplomático.

- ¿Qué te pide esto que en tu día a día real no vas a hacer? ¿Por tiempo, por herramienta, por permisos, por cómo trabaja el cliente?
- ¿Qué harías en su lugar?

### 6. Lo que falta

- ¿Qué problema real que te ha pasado no está cubierto?
- Si trabajas con clientes: leído el Anexo I, ¿qué situación conocida tuya se quedaría fuera?

---

## Cómo entregarlo

Una tabla. Nada más.

| # | Sección | Qué pasa | Ejemplo real | Qué propondrías |
|---|---|---|---|---|

Si prefieres escribirlo en prosa o grabarte hablando, también sirve. Lo que importa es el contenido, no el formato — y pedirte un formato rígido para reportar fricción sería empezar mal.

**Al final, tres preguntas de cierre:**

1. Si tuvieras que eliminar **una sola cosa** de MB-PDS, ¿cuál?
2. Si tuvieras que quedarte con **una sola**, ¿cuál?
3. ¿Empezarías tu próximo proyecto con esto, si nadie te obligara?

La tercera es la que más dice. Una metodología que solo se usa porque es obligatoria ya falló.

---

## Qué pasa después

Tu fricción entra directamente en el registro de §15.8 y alimenta el backlog de la siguiente versión. No se descarta nada por venir de fuera del grupo que la redactó — al contrario, es la razón de pedírtelo.

Si lo que reportas es material, la metodología no se declara obligatoria hasta corregirlo.

---

## Lo que no te estamos pidiendo

- No revises la Parte II ni las plantillas salvo el Anexo I si aplica.
- No corrijas redacción ni erratas.
- No propongas una metodología alternativa.
- No seas amable con el texto.
