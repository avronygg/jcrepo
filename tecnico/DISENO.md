---
document_id: EST-DIS
title: Sistema de diseño — estándar de agencia
version: 1.0
status: ACTIVE
rango: 4 — reglas globales, por encima de MB-PDS
owner: Juan Carlos Carrasco Silva
origen: docs/01-estandar/DESIGN.md del proyecto Main Brain, generalizado
last_updated: 2026-08-04
language: es-CL
---

# Sistema de diseño — estándar de agencia

**Qué es y qué no es.** Este documento define **cómo se construye** una interfaz en la agencia: qué debe existir como token, qué escalas se usan, cómo se comporta el movimiento, qué pantallas son obligatorias y qué se verifica antes de dar algo por terminado.

**No define la marca.** La paleta concreta, la tipografía y el logotipo pertenecen a cada producto o cliente, y viven en su archivo de marca —`especializaciones/<producto>.md` o el equivalente del proyecto—. Una agencia que construye para terceros no puede tener una identidad visual única; lo que sí puede, y esto lo exige, es **una sola forma de construir cualquier identidad**.

La distinción importa en la práctica: cuando llega un cliente con su propia marca, se cambia el archivo de marca y todo lo demás de este documento sigue aplicando sin tocar una línea.

---

## 0. Cómo se usa

Jerarquía de lectura, siempre en este orden:

```
standards/tecnico/DISENO.md   ← este archivo. La forma. Manda siempre.
<marca del proyecto>.md       ← los valores: paleta, tipografía, logotipo.
design/<módulo>.md            ← opcional. Solo desviaciones justificadas.
```

Un archivo de desviaciones **solo** documenta lo que se aparta; nunca repite el sistema completo. Y una desviación necesita razón funcional: si la razón es estética, no es una desviación, es una inconsistencia.

**Ningún módulo genera su propio sistema de diseño.** Los tokens del proyecto son los únicos válidos.

### Cómo llegan los tokens al código

Los valores **no se escriben a mano en cada módulo**. Se declaran una sola vez como variables CSS en una hoja compartida y los módulos la importan.

- En el código nunca aparece un valor literal de color, radio, sombra ni espaciado: siempre la variable.
- Si hace falta un valor que no existe como token, no se inventa: se agrega primero al sistema y luego se usa.
- Cambiar un token cambia todos los módulos a la vez. Esa es la razón de ser del sistema.

**Regla práctica de revisión de código:** si aparece un `#`, un `rgb(` o un número suelto de píxeles en una propiedad de color, radio, sombra o espacio, está mal.

---

## 1. Qué debe existir como token

Todo proyecto declara, como mínimo, estas familias. Los **valores** son del proyecto; los **nombres** y su significado son de la agencia, para que quien entra a un proyecto nuevo ya sepa qué buscar.

### Marca

| Token | Uso |
|---|---|
| `--brand` | Acción principal, enlaces, estado activo |
| `--brand-hover` | Estado hover y activo del anterior |
| `--brand-subtle` | Fondos de selección, chips activos, fila resaltada |
| `--brand-ring` | Anillo de foco de teclado |

### Neutros

`--bg` · `--surface` · `--surface-sunken` · `--surface-hover` · `--surface-active` · `--border` · `--border-strong` · `--text` · `--text-secondary` · `--text-tertiary` · `--text-disabled`

### Semánticos

| Token | Significado |
|---|---|
| `--positive` | Sube, éxito, activo, disponible |
| `--negative` | Baja, error, caído, cancelado |
| `--warning` | Atención, por vencer, pendiente |
| `--info` | Informativo, neutro |

Cada semántico lleva dos variantes obligatorias:

- **`-subtle`** — el mismo color al 12 % de alfa, para fondos de badges, filas y avisos.
- **`-text`** — versión oscurecida manteniendo matiz y croma, **para cuando el color sea texto o ícono sobre fondo claro**. El valor base se calibra para superficies y bordes, no para texto: el ámbar en particular no alcanza contraste suficiente usado directamente como texto. Omitir esta variante es el error de accesibilidad más frecuente en sistemas de este tipo.

### Series de gráficos

Cinco tokens `--chart-1` a `--chart-5`, derivados del matiz de marca. **Los gráficos no inventan colores.**

Cuando una serie representa una categoría con significado propio —ganadora frente a perdedora— se usan los semánticos. Nunca se mezclan ambas lógicas en un mismo gráfico.

### Modo oscuro

Obligatorio, y de primera clase, no como añadido. Toda la familia de neutros y de marca tiene su valor en oscuro. Los semánticos suben su luminosidad y sus variantes `-text` desaparecen: en oscuro el color base ya contrasta.

---

## 2. Reglas de color

**La Regla del Color Escaso.** El color de marca ocupa como máximo el 10 % de cualquier pantalla. Su rareza es lo que lo hace leerse como decisivo. Si una pantalla parece pedir más color, la respuesta es jerarquía —tamaño y peso—, no otro tono.

**La Regla del Significado Reservado.** Los semánticos están reservados para comunicar significado. Nunca como decoración ni como color de sección. Si el marco ya gastó el verde en un ícono decorativo, el verde de "esto subió" deja de significar algo.

**La Regla del Nunca Puro.** No se usa negro puro ni blanco puro. Todos los neutros llevan una pizca de temperatura; es la diferencia entre una interfaz cuidada y una plantilla.

**La Regla de Un Solo Acento.** No existe color secundario de marca. Si hace falta un segundo punto de énfasis, se resuelve con escala o peso, jamás con otro matiz.

**La Regla del Gradiente Único.** Si el proyecto usa gradiente, existe **uno solo** y no sale de la familia de marca. Un degradado que cruza a morado o azul es el sello más reconocible del producto genérico. Va en títulos principales, logotipo y numeración destacada — nunca en botones, tarjetas, bordes, íconos ni texto de cuerpo.

---

## 3. Tipografía

**Una sola familia** para títulos, cuerpo e interfaz, más una monoespaciada para números, códigos y metadatos. Una familia única mantiene la coherencia y deja que la jerarquía la construyan el tamaño y el peso.

Roles obligatorios, con sus valores declarados en el proyecto: `display` · `title` · `heading` · `body` · `body-strong` · `input` · `caption` · `label` · `metric` · `mono`.

**El rol `input` mide siempre 16 px**, aunque el cuerpo mida menos. Es requisito técnico, no estético: por debajo de 16 px los navegadores móviles hacen zoom automático al enfocar un campo y descuadran la pantalla. Aplica a todo campo de texto, área de texto y selector.

### Reglas

**La Regla de los Números Tabulares.** Todo número que se compare en columna o cambie en vivo usa `font-variant-numeric: tabular-nums`. Sin esto las cifras se desplazan al actualizarse y las columnas se ven torcidas.

**La Regla de los 70 Caracteres.** El texto corrido se limita a 65–75 caracteres de ancho.

**La Regla del Título Fluido.** Solo los títulos usan `clamp()`. El cuerpo usa valores fijos; los tamaños fluidos en el cuerpo descontrolan el largo de línea.

**La Regla del Texto que Crece.** Ningún diseño asume el largo de un texto. Botones y etiquetas se prueban con la versión más larga posible —traducciones, nombres de clientes, títulos— y con una palabra única muy larga. Si el layout se rompe, el layout está mal, no el texto.

---

## 4. Espaciado y layout

Escala base de 4 px: **4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96**. No se introducen valores fuera de la escala.

- Interior de tarjeta: 16–24 px; tarjetas grandes, 32 px.
- Separación entre grupos: 24–32 px. Entre secciones: 48–64 px.
- Densidad de listas y tablas: 12 px verticales en modo cómodo, 8 px en compacto.
- Ancho máximo de contenido: 1280 px.
- Rejillas fluidas antes que columnas por punto de quiebre.

### Puntos de quiebre

`sm` 480 px · `md` 768 px · `lg` 1024 px · `xl` 1280 px · `2xl` 1536 px

Se diseña **de menor a mayor**: la hoja base es la de teléfono y los puntos de quiebre solo agregan. Nunca al revés.

**Anchos de verificación obligatoria: 375 · 768 · 1024 · 1440 px.** El de 375 px no es negociable.

### Márgenes de página

Teléfono 16 px · Tableta 24 px · Escritorio 32 px. El contenido nunca toca el borde de la pantalla.

**La Regla del Aire Generoso.** Ante la duda, más espacio. La sensación de producto cuidado viene del espacio en blanco mucho más que de cualquier efecto.

---

## 5. Radios y materiales

Seis radios: `--r-sm` para chips y controles pequeños, `--r-md` para botones e inputs, `--r-lg` para tarjetas y paneles, `--r-xl` para modales, `--r-2xl` para contenedores grandes, `--r-full` para avatares y píldoras.

### Vidrio

El vidrio es el material de las capas que **flotan**, no un estilo de fondo. Tres tokens: fondo, borde y desenfoque.

Se aplica en: barra superior, menú lateral, modales y hojas, menús desplegables, avisos flotantes y barra de comandos.

No se aplica en: tarjetas de contenido, tablas, formularios, gráficos ni ninguna superficie con texto denso. Ahí va superficie sólida.

**La Regla del Vidrio Flotante.** Si un elemento vive dentro del flujo de la página, es sólido. Sin excepciones.

**La Regla del Respaldo Obligatorio.** Todo vidrio lleva su alternativa: si el navegador no soporta el desenfoque, o el usuario pidió reducir transparencias, la superficie pasa a sólida con opacidad alta. La legibilidad nunca depende de un efecto.

**La Regla del Contraste Primero.** Si el texto sobre vidrio no alcanza 4.5:1 contra el peor fondo posible que pueda pasar por detrás, se sube la opacidad hasta alcanzarlo. El efecto cede ante la lectura, siempre.

---

## 6. Elevación y apilamiento

Las superficies son planas en reposo. La profundidad responde al **estado**, no a la estructura. Cuatro sombras: `--shadow-sm` reposo, `--shadow-md` hover, `--shadow-lg` popovers, `--shadow-xl` modales.

**La Regla del Alfa Bajo.** Ninguna sombra supera 0.15 de alfa. Por encima se vuelven duras y delatan que el diseño no fue pensado.

**La Regla de la Sombra Neutra.** Las sombras nunca se tiñen con el color de marca.

### Orden de apilamiento

Escala fija, sin números improvisados: `--z-base` 0 · `--z-sticky` 100 · `--z-nav` 200 · `--z-dropdown` 300 · `--z-overlay` 400 · `--z-modal` 500 · `--z-toast` 600 · `--z-tooltip` 700.

**La Regla del Toast Siempre Visible.** Los avisos flotantes van por encima de los modales: si una acción dentro de un modal falla, el usuario tiene que enterarse.

---

## 7. Movimiento y estados de carga

Nada aparece, desaparece ni cambia de golpe. **El movimiento es lo que separa una página web de una aplicación.**

Tres duraciones: **120 ms** para color, opacidad, hover y foco; **220 ms** para transformaciones y menús; **320 ms** para modales y transiciones entre secciones. Curva única para todo el proyecto.

### Qué se anima siempre

Entrada y salida de capas flotantes · cambios de estado de cualquier control · aparición de contenido nuevo · expansión y colapso · cambio entre secciones · reordenamiento —los elementos se desplazan, nunca saltan— · actualización de cifras en vivo, sin parpadeo.

### Estados de carga

**Se usan esqueletos, no indicadores giratorios.** El esqueleto reproduce la forma real del contenido que va a llegar: mismos bloques, mismas alturas, mismas proporciones. Así la página no salta cuando el contenido aparece.

- Barrido continuo de 1.5 s de izquierda a derecha. Nunca parpadeo de opacidad.
- Aparece solo si la espera supera los 200 ms. Por debajo, mostrar y quitar un esqueleto produce un destello molesto.
- Al llegar el contenido, el esqueleto se desvanece y el contenido entra con opacidad y 4 px de desplazamiento, en 220 ms.
- Las listas entran escalonadas, 30 ms entre elementos, hasta un máximo de diez. Más allá, entran juntos.

### Transiciones entre secciones

El marco de la aplicación permanece fijo y solo cambia el área de contenido. **Nunca se muestra una pantalla en blanco entre dos secciones.**

Las acciones que modifican datos responden de inmediato en la interfaz y se confirman después contra el servidor. Si falla, se revierte con animación y un aviso que explica qué pasó.

### Reglas

**La Regla del Sin Rebote.** No se usa easing con rebote ni elástico. Los objetos reales desaceleran, no rebotan.

**La Regla de Transform y Opacity.** Solo se animan `transform` y `opacity`. Nunca `width`, `height`, `padding` ni `margin`. Cualquier excepción se documenta en el archivo del proyecto, con su motivo, su alcance y su **vigencia**. Una excepción sin condición de término es una regla nueva escrita en el lugar equivocado (§12.6 de MB-PDS).

**La Regla del Espacio Reservado.** El contenido que va a llegar tiene su espacio reservado desde el principio. Ningún elemento empuja a otro al cargarse.

**La Regla del Movimiento Reducido.** La preferencia de movimiento reducido desactiva toda animación no esencial y deja los esqueletos estáticos. La funcionalidad nunca depende de una animación.

---

## 8. Iconografía

Una sola familia de íconos de trazo, grosor uniforme de 1.5–2 px, tamaños de 16, 20 y 24 px.

Los íconos acompañan al texto; no lo reemplazan salvo en acciones universalmente reconocidas, y en esos casos llevan etiqueta accesible. **Nunca se usan emojis como íconos.**

---

## 9. Componentes base

Existen en todo proyecto y se comportan igual en todos. Lo que cambia entre proyectos son sus valores, no su definición.

**Botones** primario, secundario y terciario, con altura de 40 px —44 px en móvil— y anillo de foco visible.

**Campo de texto** con estado de error que muestra mensaje debajo, **nunca solo color**.

**Tarjeta** con borde de pelo y sombra de reposo. Nunca una tarjeta dentro de otra.

**Tabla** con encabezado fijo al desplazar, números alineados a la derecha y tabulares, y hover de fila.

**Badge de estado** con fondo semántico sutil y texto del semántico. **Siempre acompañado de texto, nunca solo un punto de color.**

**Aviso** con fondo semántico sutil e ícono. Sin franjas de color en el borde.

**Modal y hoja** en vidrio, con fondo de página atenuado.

**Confirmación de acción destructiva.** Nunca un diálogo genérico de "¿estás seguro?". El modal nombra exactamente qué se elimina y qué consecuencia tiene, el botón de confirmar dice la acción concreta y usa el color negativo, y el de cancelar queda a la izquierda como opción segura. **Si la acción es reversible, se prefiere ejecutarla de inmediato y ofrecer deshacer**, en lugar de interrumpir con un modal.

**Aviso flotante.** Máximo tres apilados. Cuatro segundos para confirmaciones y **permanente hasta que el usuario lo cierre en caso de error**. Toda acción destructiva ofrece deshacer dentro del aviso.

**Tooltip** solo para aclarar, nunca para contener información necesaria. **No existe en táctil:** lo que se explique ahí debe estar disponible de otra forma.

**Estado deshabilitado.** Un control deshabilitado **siempre explica por qué lo está**, con texto de apoyo cercano.

**Estado vacío.** Ícono o ilustración, título, una línea de explicación y una sola acción primaria.

---

## 10. Navegación

Es lo que más se repite entre módulos y lo que más rápido delata si el producto es uno solo.

**Marco estable.** Al cambiar de sección, la navegación no se recarga ni parpadea. Solo cambia el contenido.

**Destino visible.** El usuario siempre sabe dónde está y cómo volver. Ninguna pantalla es un callejón sin salida.

**Búsqueda y comandos.** Todo módulo incluye una barra de comandos accesible con teclado, que permite buscar y ejecutar acciones sin ratón.

**Jerarquía.** Con más de dos niveles de profundidad se muestra una ruta de navegación. El título de la pantalla siempre visible: nunca se depende solo del menú para saber dónde se está.

---

## 11. Páginas de estado

Se diseñan y se construyen **al inicio del proyecto**, no cuando aparece el primer problema. **Un módulo no se considera listo sin ellas.**

Obligatorias: **404** no encontrado · **403** sin permiso · **500** error inesperado · **sin conexión** · **sesión expirada**, que invita a volver a entrar sin perder el contexto de a dónde iba · **mantenimiento** con estimación de regreso.

Todas comparten composición: ilustración de marca, título, una o dos líneas de explicación, una acción primaria y una secundaria. Centradas, ancho máximo 480 px. **Nunca se muestra la pantalla de error cruda del framework** ni un mensaje técnico sin traducir.

**La Regla del Camino de Vuelta.** Toda página de estado ofrece al menos una salida concreta.

**La Regla del Fallo Contenido.** Si una sección falla, el resto sigue funcionando. El error se muestra dentro del área afectada, con opción de reintentar, en lugar de tumbar la pantalla completa.

**La Regla del Lenguaje Humano.** El mensaje explica qué pasó en palabras normales. Los códigos técnicos van discretos al pie, para soporte.

---

## 12. Móvil

**Esta es la sección más exigente del documento.**

### Principio

**El móvil no es una versión reducida del escritorio: es un diseño propio.** No se resuelve ocultando columnas ni encogiendo elementos. Cada pantalla se piensa para el pulgar, para una sola mano y para una pantalla estrecha.

Ninguna función se considera terminada sin su versión móvil diseñada con la misma atención que la de escritorio.

### Comportamiento

- **Navegación inferior** de 3 a 5 destinos, dentro del alcance del pulgar. El menú lateral de escritorio no se traslada al teléfono.
- **Hojas en lugar de modales**, con arrastre para cerrar e indicador de agarre visible.
- **Gestos** —deslizar para volver, tirar para actualizar, deslizar filas— **siempre con alternativa visible con botón**.
- **Zona del pulgar.** Las acciones primarias en el tercio inferior; las destructivas, lejos de ahí.
- **Nada depende del hover.**

### Requisitos técnicos

- **Áreas seguras** respetadas con `env(safe-area-inset-*)`.
- **Teclado virtual:** el campo enfocado permanece visible y los botones de acción no quedan tapados.
- **16 px mínimo en campos de texto**, para evitar el zoom automático.
- **Sin desplazamiento horizontal. Nunca.** Si algo no cabe, se reorganiza; no se desborda.
- **Áreas táctiles de 44 × 44 px como mínimo**, con 8 px de separación entre objetivos contiguos.
- Primer contenido visible por debajo de 2.5 s en red móvil, sin desplazamientos inesperados al cargar.

### Adaptación de patrones

| Escritorio | Móvil |
|---|---|
| Tabla de datos | Tarjetas apiladas con los campos clave; el detalle en hoja |
| Menú lateral | Barra de navegación inferior |
| Modal centrado | Hoja que sube desde abajo |
| Barra de herramientas superior | Barra de acciones fija al pie o botón flotante |
| Panel lateral de propiedades | Hoja desplegable por secciones |
| Filtros en barra lateral | Hoja de filtros con resumen y acción de limpiar |
| Gráfico ancho con muchas series | Menos series, desplazamiento dentro del gráfico, leyenda arriba |
| Formulario de varias columnas | Una sola columna, guardado fijo al pie |
| Conversación con lista lateral | Dos pantallas con navegación entre ellas |

### Auditoría móvil obligatoria

Cada módulo, cada sección y cada función pasa por esta revisión **antes** de darse por terminada. No es opcional ni se posterga.

- [ ] Probado en pantalla de 375 px, en vertical y en horizontal
- [ ] Sin desplazamiento horizontal en ninguna pantalla
- [ ] Todos los objetivos táctiles miden al menos 44 × 44 px y están separados
- [ ] Las acciones principales quedan al alcance del pulgar
- [ ] Áreas seguras respetadas: nada tapado por la muesca ni la barra del sistema
- [ ] El teclado virtual no tapa el campo activo ni el botón de guardar
- [ ] Ninguna función depende solo de hover o de un gesto sin alternativa visible
- [ ] Las tablas se convirtieron en tarjetas u otra forma legible, no en tabla comprimida
- [ ] Los modales se comportan como hojas, con cierre por arrastre
- [ ] Textos y nombres largos no rompen el layout
- [ ] Los estados de vacío, carga y error se ven correctos en pantalla estrecha
- [ ] Las páginas de estado se ven correctas en móvil
- [ ] Contraste y foco verificados también en móvil
- [ ] Las animaciones se mantienen fluidas en un dispositivo de gama media

**La Regla del Pulgar.** Si una acción frecuente no se alcanza con el pulgar de una mano, está mal ubicada.

**La Regla del Diseño Propio.** Si una pantalla móvil se resolvió solo apilando lo del escritorio, no está diseñada. Se rediseña.

**La Regla de la Paridad Funcional.** Todo lo que se puede hacer en escritorio se puede hacer en móvil. Puede cambiar la forma, nunca la capacidad.

---

## 13. Accesibilidad

El objetivo de referencia es **WCAG 2.2 nivel AA** (DEC-135 de MB-PDS). En concreto y como mínimo:

- Contraste de 4.5:1 en texto normal y 3:1 en texto grande y elementos de interfaz.
- Foco de teclado siempre visible, en todo control interactivo.
- Toda la funcionalidad accesible por teclado.
- El color nunca es el único portador de información: siempre acompañado de texto, forma o ícono. Esto vale también para los gráficos — **toda serie se distingue además del color**, por forma de punto, patrón de línea o etiqueta directa.
- Etiquetas accesibles en todo control que no lleve texto visible.
- Respeto de la preferencia de movimiento reducido.

---

## 14. Extensiones por tipo de módulo

No todos los módulos necesitan lo mismo. Estas extensiones se construyen **sobre** la base anterior y no la modifican.

**Paneles de métricas y gráficos.** Máximo cinco series por gráfico, usando los tokens de gráfico en orden. Los semánticos solo cuando signifiquen subida o bajada. La métrica se compone de etiqueta arriba, valor y variación abajo con su color semántico — **no se usa el patrón de número gigante con degradado**. Cuando no hay datos se dice con palabras, no con un gráfico vacío. El rango de fechas y los filtros viven siempre en el mismo lugar.

Cuando un proyecto necesite un bloque que no esté cubierto aquí —conversaciones, calendario, editor— se define en su archivo de proyecto y, si se repite en un segundo proyecto, se promueve a este documento. Dos proyectos resolviendo el mismo patrón de forma distinta es la señal de que faltaba una regla.

---

## 15. Voz de la interfaz

Los textos son parte del diseño y también se unifican.

- Directos y en segunda persona. "Crear campaña", no "Creación de campañas".
- Sin lenguaje técnico interno ni códigos de error crudos.
- Los errores explican qué pasó **y qué hacer a continuación**.
- Los botones nombran la acción concreta: "Guardar cambios", no "Aceptar".
- Los estados vacíos explican qué es esto y ofrecen el primer paso.
- Sin signos de exclamación en mensajes de sistema.

---

## 16. Sí y no

**Sí.** Fondo con temperatura en lugar de blanco puro · semánticos reservados para significado · cifras tabulares en números comparables · vidrio solo en capas flotantes y siempre con respaldo sólido · superficies planas en reposo · una sola familia de íconos de trazo · cursor de puntero en todo lo clickeable · foco visible por teclado · estados de vacío, carga y error diseñados desde el inicio.

**No.** Fuentes del sistema por defecto · degradados fuera de la familia de marca ni texto relleno con degradado · franjas de color en el borde de tarjetas y avisos · tarjetas anidadas · rejillas de tarjetas idénticas repetidas indefinidamente · encabezados con métrica gigante y acento en degradado · rebote o elástico en animaciones · animar propiedades de layout · vidrio bajo tablas, formularios o gráficos · sombras teñidas ni resplandores de color · estados comunicados solo con color · un segundo color de marca · tokens fuera de las escalas · emojis como íconos · indicadores giratorios centrados · pantallas en blanco entre secciones · contenido que aparece de golpe o empuja a lo que ya estaba · pantallas de error crudas del framework · desplazamiento horizontal en móvil · funciones que solo se alcanzan en escritorio · tablas de escritorio comprimidas para caber en el teléfono.

---

## 17. Verificación antes de entregar

Toda pantalla, antes de darse por terminada:

- [ ] Todo color, tamaño, radio y espacio proviene de tokens
- [ ] Sin emojis como íconos; una sola familia
- [ ] Cursor de puntero en todos los elementos clickeables
- [ ] Transiciones de hover entre 120 y 220 ms
- [ ] Contraste verificado en modo claro y oscuro
- [ ] Foco de teclado visible en todos los controles
- [ ] Área táctil de al menos 44 × 44 px
- [ ] Movimiento reducido y transparencia reducida respetados
- [ ] Verificado en 375, 768, 1024 y 1440 px
- [ ] Números comparables con cifras tabulares
- [ ] Estados de vacío, carga y error diseñados
- [ ] Los estados de carga usan esqueletos con la forma del contenido real
- [ ] Ningún cambio de estado ocurre de golpe
- [ ] Al cambiar de sección no aparece una pantalla en blanco
- [ ] Las páginas de estado existen y siguen el sistema
- [ ] Textos y nombres largos no rompen el layout
- [ ] Sin tarjetas anidadas ni franjas de color laterales
- [ ] **Auditoría móvil de §12 completada y aprobada**
- [ ] El detector de anti-patrones no reporta hallazgos nuevos

---

## 18. Verificación automática

El cumplimiento se verifica junto al lint y las pruebas, en el mismo paso de CI. Un detector que corre solo vale más que una revisión visual que depende de que alguien se acuerde.

Lo que MB-PDS exige además —la evidencia del gate correspondiente, no la casilla— está en su §15.4. **Marcar la auditoría móvil sin haberla ejecutado es exactamente el cumplimiento aparente contra el que existe ese control.**
