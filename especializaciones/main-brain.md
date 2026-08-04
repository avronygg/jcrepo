---
document_id: ESP-MAIN-BRAIN
title: Main Brain — especialización de producto
version: 1.0
status: ACTIVE
rango: 4 — hereda del Estándar Técnico de Agencia
especializacion_de: tecnico/ESTANDAR.md
repositorio: github.com/mainbrain-cl/main-brain
last_updated: 2026-08-04
language: es-CL
---

# Main Brain — especialización de producto

**Qué es.** Lo que es cierto de Main Brain y **solo** de Main Brain. Todo lo demás —stack, contrato de enchufe, datos, seguridad, privacidad, pruebas, despliegue, sistema de diseño— está en `tecnico/ESTANDAR.md` y `tecnico/DISENO.md`, y aplica aquí sin repetirse.

**Regla de dirección.** Esta especialización puede concretar y puede ser más estricta que el estándar de agencia. No puede ser menos estricta: si necesita serlo, se registra como excepción con motivo, alcance y vigencia.

**Si algo de este archivo empieza a ser cierto de un segundo proyecto, deja de pertenecer aquí** y sube al estándar de agencia. Ese es el mecanismo por el que el estándar crece con la experiencia en lugar de con la especulación.

---

## 1. Qué es Main Brain

Plataforma de marketing modular. Un hub central donde se enchufan herramientas independientes; cada cliente arma su propia plataforma activando las que necesita.

**Dominio:** `mainbrain.cl` · **Repositorio:** `github.com/mainbrain-cl/main-brain`

---

## 2. Direcciones y entornos

| Dirección | Qué es |
|---|---|
| `mainbrain.cl` | Sitio público: qué es la plataforma, catálogo y precios |
| `app.mainbrain.cl` | El hub. Donde entran clientes y administradores |
| `<herramienta>.mainbrain.cl` | Cada herramienta, en su propio subdominio |

**Por qué subdominios y no dominios separados.** Bajo un mismo dominio padre la sesión viaja sola entre el hub y las herramientas. En dominios distintos habría que reconstruir el ingreso único a mano.

**El cliente no lleva subdominio propio.** Se identifica por su sesión y un selector de espacio. La resolución del cliente vive en **un solo punto del código**, de modo que el día que se quiera pasar a subdominio por cliente se cambia ahí y en ningún otro lado.

---

## 3. El hub central

El hub es lo que distingue a Main Brain de un conjunto de herramientas sueltas:

- **Emite el identificador de cliente.** Ninguna herramienta lo inventa.
- **Guarda los precios en su base, no en el código.** Un cambio de precio no es un despliegue.
- **Aprovisiona por evento.** Al activar una herramienta, el hub emite un evento y la herramienta se configura sola.
- **Concentra la suspensión por impago** y el archivo de la información del cliente, según §5 del estándar de agencia.

---

## 4. Forma del repositorio

**Monorepo con despliegues independientes por aplicación**, conforme a la decisión 004.

```
docs/          documentación y reglas del producto
packages/      código compartido: tokens, componentes, auth, eventos
apps/          el hub y cada herramienta, con su propio despliegue
standards/     ← submódulo de git: el estándar de agencia
.claude/       comandos guiados del equipo
```

**Rutas de importación.** El `CLAUDE.md` raíz importa el estándar de agencia desde el submódulo:

```
@standards/tecnico/ESTANDAR.md
@standards/tecnico/DISENO.md
@standards/especializaciones/main-brain.md
```

> **Corrección pendiente.** Antes de esta especialización, el estándar se importaba desde tres rutas distintas en el mismo documento —`@../../docs/01-estandar/`, `@standards/` y `@docs/01-estandar/`— y `CLAUDE.base.md` estaba escrito para un mundo de un repositorio por módulo con `standards` como submódulo, mientras la decisión 004 y la estructura real son un monorepo. Es el hallazgo B-C04 del benchmark. **Este archivo fija la ruta única y correcta.** El procedimiento para aplicarla está en `especializaciones/main-brain-migracion.md`; hasta ejecutarlo, el hallazgo sigue abierto.

---

## 5. Marca

Los valores que el sistema de diseño de agencia declara como propios del proyecto.

### Color de marca

| Token | Valor |
|---|---|
| `--brand` | `oklch(58% 0.19 350)` |
| `--brand-hover` | `oklch(51% 0.19 350)` |
| `--brand-subtle` | `oklch(58% 0.19 350 / 0.12)` |
| `--brand-ring` | `oklch(58% 0.19 350 / 0.32)` |

Neutros con temperatura sobre matiz 350; en modo oscuro la base pasa a matiz 265. Los semánticos usan verde 155, rojo 25, ámbar 75 e info 230, con sus variantes `-subtle` al 12 % y `-text` a 48 % de luminosidad. Las series de gráfico derivan del matiz 350.

**Norte creativo: precisión con calidez.** Es una plataforma de trabajo diario donde el usuario mira información durante horas. La interfaz desaparece detrás del contenido. Se rechaza de forma explícita el aspecto de producto genérico —fondos oscuros con degradados morados y brillos de neón— y los paneles de plantilla con número gigante y acento en degradado.

### Gradiente

Uno solo, dentro de la familia del rosa:

```css
--grad: linear-gradient(105deg,
  oklch(64% 0.19 10) 0%,
  oklch(58% 0.21 348) 48%,
  oklch(56% 0.19 320) 100%);
```

### Tipografía

**Geist Sans** para todo y **Geist Mono** para números, códigos y metadatos. No se usan Inter, Arial ni las fuentes del sistema.

Interlineado de cuerpo **1.55** en toda la plataforma. Es la decisión que sostiene la sensación de calma.

### Logotipo

Logotipo completo —cerebro más palabra— por defecto; isotipo solo en espacios reducidos. **Nunca por debajo de 20 px de alto** en el completo: la palabra deja de leerse.

- **Aire alrededor.** Margen libre equivalente a la altura del cerebro por cada lado.
- **Proporción intacta.** 3.38:1 el completo, 1.12:1 el isotipo. Nunca se estira, comprime, rota ni inclina.
- **Fondo claro.** La palabra es oscura. Sobre fondos oscuros se usa solo el isotipo mientras no exista versión clara.
- **No recolorear.** El cerebro conserva su rosa original. No se tiñe con los tokens ni recibe el gradiente: es un activo fijo, no un elemento del sistema.
- **Sustituto textual** "Main Brain" en toda aparición.

### Excepción documentada a la regla de animación

La barra superior que se contrae en píldora al desplazar necesita animar ancho, alto y radio, contra la Regla de Transform y Opacity del estándar de agencia. No hay forma de lograr esa transformación solo con desplazamientos sin deformar el contenido. **Es un único elemento, controlado y aislado; no sienta precedente para ningún otro.**

**Vigencia:** hasta que el navegador permita la transformación solo con `transform`, o hasta que se rediseñe la barra. Se revisa al cerrar cada release mayor. Registrada como decisión 013.

---

## 6. Decisiones del producto

| # | Decisión | ¿Contradice el estándar de agencia? |
|---|---|---|
| 001 | Módulos independientes y enchufables, no un producto único | No — lo confirma |
| 002 | Autenticación centralizada y autorización distribuida | No — lo confirma |
| 003 | Multi-cliente con `tenant_id` y RLS en la base | No — lo confirma |
| 004 | Monorepo único con despliegues independientes por aplicación | No — es una de las dos formas válidas de §2b |
| 005 | Stack: React con Next.js, Supabase, Vercel | No — lo confirma |
| 006 | El identificador de cliente lo emite el hub | No — específica del producto |
| 007 | Aprovisionamiento por evento al activar una herramienta | No — específica del producto |
| 008 | Los precios viven en la base del hub, no en el código | No — específica del producto |
| 009 | Subdominio por herramienta; el cliente se identifica por sesión | No — específica del producto |
| 010 | Dos proyectos de base de datos: producción y pruebas | No — lo confirma |
| 011 | Impago: se desactiva, se archiva, nunca se borra | No — lo confirma |
| 012 | Identidad visual rosa, con un solo gradiente de marca | No — son los valores que §5 declara propios del proyecto |
| 013 | Excepción a la Regla de Transform y Opacity para la barra que se contrae en píldora | **Sí, y es menos estricta** — excepción registrada con motivo, alcance y vigencia en §5 |

**Ninguna de las doce contradice el estándar de agencia**, lo que era esperable: el estándar se derivó de ellas. La verificación importa para las siguientes.

### Formato y mecanismo de cambio

Cada decisión es un archivo `NNN-titulo-corto.md` en `docs/04-decisiones/`, y responde cinco cosas:

1. **Qué se decidió**
2. **Cuándo**
3. **Por qué** — el problema que resolvía
4. **Qué se descartó** y por qué
5. **¿Contradice MB-PDS o el estándar de agencia?**
   - [ ] No — es materia de este documento según la tabla de precedencia, o no la toca
   - [ ] Sí, y es **más estricta** → válido, no requiere nada más
   - [ ] Sí, y es **menos estricta** → requiere excepción registrada antes de aprobarse
   - [ ] No está claro qué documento manda → se resuelve añadiendo la fila a la tabla de precedencia, no caso a caso

La quinta pregunta cuesta quince segundos y es el único control contra la deriva silenciosa entre los tres documentos. Sin ella, en unos meses divergen y nadie lo nota hasta que dos equipos hacen lo contrario amparados en documentos distintos.

**Ningún cambio a esta especialización se aplica sin su decisión asociada.** Aprobación del responsable técnico de Main Brain.

---

## 7. Comandos guiados

Viven en `.claude/` del repositorio de Main Brain:

- `/nueva-herramienta` — crea una herramienta con todo el estándar heredado
- `/historias` — genera las historias de usuario desde el plan aprobado
- `/auditar` — revisa una pantalla contra el sistema de diseño, incluida la auditoría móvil

Si estos comandos resultan útiles en un segundo proyecto, se promueven al repositorio `standards` y dejan de ser específicos de Main Brain.
