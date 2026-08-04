---
document_id: EST-TEC
title: Estándar Técnico de Agencia
version: 1.0
status: ACTIVE
rango: 4 — reglas globales, por encima de MB-PDS (§2.2 de MB-PDS)
especializacion_de: MB-PDS
owner: Juan Carlos Carrasco Silva
origen: docs/01-estandar/CLAUDE.base.md del proyecto Main Brain, generalizado
last_updated: 2026-08-04
language: es-CL
---

# Estándar Técnico de Agencia

**Qué es.** El reglamento técnico común a todo desarrollo de la agencia: con qué se construye, cómo se conectan las piezas entre sí, cómo se protegen los datos y cómo se despliega. Es la contraparte de MB-PDS, que dice cómo se decide y se aprueba. Los dos aplican a la vez.

**Cómo se usa.** Este archivo **no se copia dentro de cada proyecto.** Vive en el repositorio `standards`, que cada proyecto incluye como submódulo de git en `./standards/`. Cada proyecto lo importa desde su propio `CLAUDE.md`:

```
@standards/tecnico/ESTANDAR.md
@standards/tecnico/DISENO.md
```

Claude Code carga los archivos importados junto con el `CLAUDE.md` del proyecto, así que funcionan como uno solo — pero el estándar existe una sola vez. Si cambia una regla aquí, cambia para todos los proyectos al actualizar el submódulo. Sin duplicación y sin desincronización.

**Relación con MB-PDS.** Este documento manda en stack, conectividad, seguridad aplicada, privacidad, diseño y trabajo sobre el repositorio. MB-PDS manda en perfiles, gates, evidencia, riesgo, deuda, alcance, continuidad y cierre. La tabla completa está en el Anexo H.7 de MB-PDS. Este estándar puede ser **más estricto** que MB-PDS; nunca menos.

**Mecanismo de cambio.** Se modifica mediante decisión registrada en `tecnico/DECISIONES.md`, aprobada por el propietario del estándar, con solicitud de cambio previa cuando altera un control. Ningún cambio se aplica sin su decisión asociada. Toda decisión declara si contradice MB-PDS.

---

## 0. Principios no negociables

1. **Cada módulo es autónomo.** Funciona solo, se despliega solo, tiene su propio almacenamiento. No depende de que otro módulo esté encendido.
2. **Los módulos solo se hablan por contrato.** Ningún módulo lee ni escribe el almacenamiento de otro. La comunicación es siempre por API o por eventos.
3. **Mismo enchufe para todos.** Todo módulo expone la misma cara hacia afuera (§1). Es lo que permite conectarlo a un coordinador central más adelante, exista o no hoy.
4. **Tecnología aburrida antes que tecnología ingeniosa.** Preferimos lo estable y consistente entre proyectos antes que la novedad. Un stack común es lo que hace que alguien pueda entrar a un proyecto que no conoce.
5. **Lo que no está estandarizado, se estandariza aquí antes de construirlo.** Si aparece una decisión nueva, primero se agrega a este documento.

---

## 0b. Cómo se trabaja con el equipo — regla de comunicación

> Buena parte del equipo **no son desarrolladores profesionales**, y este estándar está escrito contando con eso. Esta regla aplica en todo proyecto y **está por encima de cualquier prisa por avanzar**.

- **Preguntar antes de hacer.** Ante algo técnico o una decisión no trivial, preguntar primero. Nunca asumir lo que el equipo quiere.
- **Explicar antes de ejecutar.** Decir en lenguaje claro y simple qué se va a hacer y por qué, antes de hacerlo.
- **No dar nada por sabido.** Nada de "como ya saben". Si algo requiere un concepto técnico, se explica en simple.
- **Avisar lo que se podría pasar por alto.** Señalar de forma proactiva los detalles, riesgos y decisiones fáciles de olvidar.
- **Una cosa a la vez, con aprobación.** Avanzar paso a paso y confirmar antes de seguir. Nada se ejecuta sin el visto bueno del equipo.
- **Mostrar las opciones.** Si hay varias formas de hacer algo, explicarlas con sus ventajas e inconvenientes en lenguaje simple, y dejar que el equipo elija.
- **Preferir lo simple y explicado** antes que lo elegante pero opaco.

Si la IA avanza sin explicar o da algo por sentado, se la frena y se le pide volver a esta regla.

**Efecto sobre la autonomía de agentes.** MB-PDS §9.1 define los niveles A0–A4 como un techo, no como una concesión. Esta regla fija un techo más bajo para todo trabajo de la agencia: **se opera en A1** —preparar, redactar, proponer, con revisión antes de incorporar— salvo autorización explícita y registrada en contrario para un proyecto y un ambiente concretos. No es una excepción a MB-PDS; es el techo funcionando.

---

## 0c. Trabajo en equipo sobre el repositorio

Varias personas trabajan en paralelo sobre el mismo repositorio. Estas reglas son lo que evita que se pisen.

### Zonas del repositorio

| Zona | Quién la toca | Regla |
|---|---|---|
| La carpeta de tu módulo | Su responsable | Libre. No hace falta avisar |
| La carpeta de otro módulo | Su responsable | **No se toca sin avisar** a quien la lleva |
| Código compartido entre módulos | Cualquiera | **Se avisa antes.** Un cambio aquí llega a todos |
| El estándar y el diseño | Cualquiera | **Se avisa antes.** Afecta a todo el equipo |
| Registro de decisiones | Cualquiera | Se agrega; no se reescribe lo ya decidido |

### Reglas de convivencia

1. **Una rama por trabajo.** Nunca se trabaja directo sobre la rama principal.
2. **Traer lo último antes de empezar.** Primera acción del día, siempre.
3. **Decir en qué módulo se trabaja.** Al iniciar la sesión, de forma explícita. La IA no lo adivina.
4. **No editar la carpeta de otro sin avisar.** Es norma de convivencia, no restricción técnica, y evita casi todos los problemas.
5. **Avisar antes de cambiar lo compartido** — estándar, diseño o código común.
6. **Subir seguido y en partes chicas.** Un cambio grande acumulado durante días es mucho más difícil de integrar que cinco pequeños.
7. **Si hay un choque, no improvisar.** Pedir que se explique qué versión se conserva y por qué, y confirmar antes de resolver.

### Instrucciones para agentes de IA

- Si no está claro en qué módulo se trabaja, **preguntarlo antes de editar nada**.
- Antes de modificar un archivo fuera de ese módulo, **preguntar**.
- **Nunca** modificar el código de otro módulo sin confirmación explícita.
- Al tocar código compartido o el estándar, advertir primero que el cambio afecta a todo el equipo y esperar aprobación.
- Al terminar un trabajo, recordar que conviene subirlo antes de empezar otro.

---

## 1. El contrato de enchufe

Aunque no exista todavía un coordinador central, **todo módulo expone esto desde el día uno.** Es lo que permite que dos cosas construidas por separado puedan conectarse sin rediseñarse.

### 1.1 Endpoints estándar obligatorios

- `GET /health` → si el módulo está vivo: estado, versión, tiempo en marcha.
- `GET /meta` → descripción del módulo: nombre, versión, qué expone, qué eventos emite, qué permisos requiere.
- `GET /api/v1/...` → toda la API real, **siempre versionada**. Nunca rutas sin versión.

### 1.2 Autenticación estándar

- Todo módulo acepta un **token JWT** emitido por una autoridad de identidad. El emisor estándar es **Supabase Auth**.
- El token lo puede emitir el Supabase del propio módulo o uno centralizado; la forma de **validarlo** es idéntica, de modo que el cambio es transparente y solo mueve `AUTH_ISSUER`.

### 1.3 Configuración estándar

- Todo se configura por **variables de entorno**. Nunca valores escritos en el código.
- Variables mínimas comunes: `MODULE_NAME`, `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_KEY`, `AUTH_ISSUER`, `LOG_LEVEL`.

### 1.4 Despliegue estándar

- Cada módulo se despliega como su **propio proyecto en Vercel**, con su propia URL.
- El enchufe concreto de un módulo es: su URL + los endpoints estándar + sus variables de entorno. Otro módulo se conecta apuntando una variable a esa URL.
- Variables de entorno cargadas en Vercel, separadas por entorno: producción, vista previa y desarrollo. Nunca en el repositorio.

### 1.5 Eventos estándar

- Cuando ocurre algo relevante —una venta creada, una cita agendada, una solicitud del titular de datos— el módulo emite un **evento** con formato común.
- Hoy puede quedar en el log; mañana lo escucha un coordinador. **El formato se define igual desde ahora**, porque cambiarlo después obliga a tocar todos los módulos a la vez.

---

## 2. Stack tecnológico

> Es el estándar para todos los proyectos. Se cambia solo aquí, con decisión registrada, y todo lo demás se adapta.

| Capa | Estándar | Por qué |
|---|---|---|
| **Lenguaje** | TypeScript, front y back | Un solo lenguaje en todo el stack; los contratos entre módulos se comparten como tipos |
| **Frontend** | React con **Next.js** | Sirve para sitios con SEO, comercio electrónico y paneles con el mismo estándar |
| **Backend** | **Next.js** — route handlers y server actions | Full-stack en un mismo proyecto; no hace falta un framework de backend aparte |
| **Base de datos** | **Supabase** (PostgreSQL) | Postgres por debajo, más autenticación, RLS y APIs listas. Un esquema por módulo |
| **Autenticación** | **Supabase Auth**, emite JWT | Es el emisor del pase: hoy por módulo, mañana centralizado, sin reescribir |
| **Multi-cliente** | **RLS** — seguridad a nivel de fila | El filtro por cliente lo impone la base misma, no solo el código |
| **Acceso a datos** | Cliente de Supabase o SQL, con migraciones | Migraciones versionadas y reproducibles |
| **Contratos** | OpenAPI más tipos TypeScript compartidos | La forma de cada API queda documentada y tipada |
| **Pruebas** | Vitest o Jest, más Playwright para extremo a extremo | Unitarias e integración rápidas, más flujos completos de usuario |
| **Carga y estrés** | k6 | Scripts versionados junto al código |
| **Observabilidad** | Logs estructurados con pino, más OpenTelemetry y Sentry | Mismo formato en todos, para que se lean igual |
| **Repositorio** | **GitHub** | Ver §2b sobre la forma del repositorio |
| **Despliegue** | **Vercel**, un proyecto por módulo | Cada módulo se despliega solo, con su propia URL y variables |
| **CI/CD** | GitHub Actions para verificación, Vercel para build y despliegue | Vercel despliega al hacer push; las pruebas corren en Actions |
| **Estándar compartido** | Repositorio `standards` como **submódulo de git** | Este documento vive una sola vez y cada proyecto lo importa |

**Salirse del stack requiere decisión registrada.** No está prohibido —hay problemas que este stack no resuelve— pero sí está prohibido hacerlo en silencio. La decisión declara qué se usa, por qué el estándar no servía, y quién mantiene esa pieza.

---

## 2b. Forma del repositorio

Dos formas válidas, y la elección se registra como decisión del proyecto:

**Monorepo con despliegues independientes.** Un repositorio con `apps/` y `packages/`, donde cada aplicación se configura en Vercel como proyecto aparte indicando su carpeta raíz. Es la forma por defecto: menos ceremonia, un solo lugar donde buscar, y la independencia de despliegue se conserva igual.

**Un repositorio por módulo.** Cuando un módulo tiene ciclo comercial propio, se entrega a un tercero, o su equipo es distinto y permanente. Requiere los dos criterios de extracción y la evidencia que exige el Anexo A.4 de MB-PDS.

**En ambos casos el submódulo `standards` es obligatorio**, y las rutas de importación son las de este documento. Un proyecto que copie el estándar en lugar de importarlo queda fuera del estándar por definición: en cuanto el original cambie, la copia miente.

---

## 2c. Entornos

**Dos proyectos de base de datos: producción y pruebas.** En Vercel, las variables de producción apuntan al primero, y las de vista previa y desarrollo al segundo. Las migraciones se prueban siempre en el de pruebas antes de tocar producción.

**Los datos de prueba se generan ficticios.** Los seis controles del Anexo C.7 de MB-PDS rigen cualquier excepción; **en esta agencia no se autoriza ninguna**, lo que es más estricto que MB-PDS y por tanto válido. Copiar datos reales al entorno de pruebas es una de las infracciones más comunes de la Ley 21.719 y de las más fáciles de cometer sin darse cuenta.

---

## 3. Datos

- **Un esquema de Postgres por módulo.** Es la pared lógica que permite, más adelante, exportar ese esquema y mudarlo a su propia base sin reescribir nada.
- **Prohibidas las claves foráneas entre módulos.** Si un módulo necesita un dato de otro, lo pide por API.
- **Multi-cliente con RLS:** toda tabla lleva `tenant_id` y una política que filtra por cliente en la base misma. El aislamiento no depende solo del código de la aplicación.
- **Migraciones versionadas y reproducibles.** Nada de cambios manuales en producción.
- **Toda tabla lleva** `id`, `tenant_id`, `created_at`, `updated_at`. Borrado lógico con `deleted_at` por defecto.

---

## 4. Seguridad

- **Autenticación centralizada, autorización distribuida.** La identidad la emite Supabase Auth —un solo ingreso—; qué puede hacer cada quien lo decide cada módulo con sus propios roles.
- **Token liviano.** El pase lleva identidad y a lo sumo roles gruesos. El permiso fino lo resuelve el módulo, no el token.
- **Pases de vida corta y revocables**, que se renuevan solos, para que un pase robado no dé acceso indefinido.
- **Validación de entrada.** Todo dato externo se valida en el borde con esquemas. Nunca confiar en el cliente.
- **OWASP Top 10.** Como mínimo: inyección, XSS, CSRF y control de acceso roto.
- **Aislamiento entre clientes.** RLS activo en toda tabla con datos de clientes. Es la primera línea de defensa.
- **Cabeceras de seguridad.** HTTPS siempre, más HSTS, CSP, `X-Content-Type-Options` y equivalentes.
- **Secretos nunca en el código ni en el repositorio.** Variables de entorno o gestor de secretos, con rotación periódica.
- **Límite de tasa** en endpoints públicos y en el ingreso, contra fuerza bruta.
- **Registro de auditoría** de acciones sensibles, **con los campos que exige el Anexo C.9 de MB-PDS** — actor y su tipo, recurso, cliente, origen, resultado e identificador de correlación. Es también requisito legal (§5).
- **Escaneo de dependencias en CI.** No se integra con vulnerabilidades de severidad **alta o crítica** abiertas, conforme al control de G6 del Anexo F.4 de MB-PDS.
- **Respaldos automáticos** con prueba de restauración, **con la frecuencia proporcional que fija el Anexo E.6 de MB-PDS** según la criticidad, y los RPO y RTO que ese anexo exige. Un respaldo que nunca se restauró no es un respaldo, es una suposición.

---

## 5. Protección de datos personales — Ley 21.719

> Marco legal chileno, plena vigencia el **1 de diciembre de 2026**, alineado con el GDPR. Aplica a todo proyecto que trate datos personales. **Esto no es asesoría legal:** es el estándar técnico mínimo, y el detalle se valida con un especialista. Las multas son altas, de modo que el cumplimiento es parte del diseño y no un añadido posterior.

- **Privacidad desde el diseño.** Antes de escribir código, por cada dato personal: ¿lo necesito?, ¿para qué?, ¿cuánto tiempo lo guardo?, ¿quién accede? Si no es necesario, no se guarda.
- **Qué es dato personal.** Cualquier cosa que identifique a una persona: nombre, RUT, correo, teléfono, dirección, IP, ubicación. Los **datos sensibles** —salud, biometría y equivalentes— exigen protección reforzada.
- **Cifrado en reposo** de las columnas con datos personales, y con mayor razón de los sensibles o financieros.
- **Derechos del titular.** Todo módulo debe poder, para una persona: dar **acceso**, **rectificar**, **suprimir**, **portar** en formato estándar y registrar **oposición**.
- **Solicitudes que cruzan módulos, por evento.** Una solicitud del titular se emite como **evento estándar**; cada módulo lo escucha y purga o exporta lo suyo. La arquitectura de eventos de §1.5 es lo que hace viable el cumplimiento en un sistema de varios módulos — sin ella, cada solicitud es un trabajo manual módulo por módulo.
- **Consentimiento.** Se registra cuándo y para qué se obtuvo, con qué versión de la política, y se permite revocarlo.
- **Registro de actividades de tratamiento.** Cada módulo documenta qué datos personales trata, con qué finalidad y por cuánto tiempo.
- **Retención y borrado automático.** Cada dato tiene plazo de conservación; al expirar se borra o se anonimiza.
- **Suspensión por impago.** La herramienta se desactiva y la información del cliente se respalda y archiva; no se elimina. El cliente la recupera al ponerse al día. El archivo tiene plazo máximo definido: los datos personales no se conservan indefinidamente. La configuración y el trabajo realizado son de la agencia; **los datos personales de terceros conservan sus derechos de acceso y supresión aunque exista una deuda.**
- **Notificación de brechas.** Registro y alertas que permitan detectar un incidente y notificarlo a la autoridad y a los afectados dentro del plazo legal.
- **Encargados de tratamiento.** Los proveedores que procesan datos por nosotros quedan declarados como encargados y cubiertos por su acuerdo de tratamiento.
- **Transferencia internacional.** Si un proveedor aloja datos fuera de Chile, se verifica que ofrezca nivel de protección adecuado.
- **Decisiones automatizadas e IA.** Si un módulo usa perfilado o IA que afecte a personas, debe haber explicación y opción de revisión humana.
- **Delegado de protección de datos y evaluación de impacto.** Según volumen y tipo de datos, cada proyecto define en su plan si los requiere.

---

## 6. Pruebas funcionales

- **Unitarias:** lógica de negocio aislada.
- **Integración:** módulo contra una base de datos de prueba real.
- **Extremo a extremo:** flujos completos de usuario con Playwright.

**Ningún merge a la rama principal con las pruebas en rojo.**

La profundidad exigible por perfil la fija MB-PDS en su Anexo D.4. Este documento fija la herramienta; MB-PDS fija cuánto.

---

## 7. Carga y estrés

- Scripts de **k6** versionados dentro del módulo.
- Para cada módulo se define: usuarios concurrentes objetivo, tiempo de respuesta aceptable en p95, y punto de quiebre esperado.
- Se ejecutan antes de cada release importante, no solo cuando hay problemas.

---

## 8. Rendimiento y escalabilidad

- Caché donde se justifique, no por defecto.
- Índices pensados desde el diseño, no después.
- Paginación obligatoria en cualquier listado.
- El módulo escala en horizontal sin guardar estado en memoria.

---

## 9. Observabilidad

- **Logs estructurados en JSON**, mismo formato en todos los módulos.
- **Métricas** expuestas en formato estándar.
- **Captura de errores** centralizable.
- Cada log y cada evento lleva un `request_id` que permite rastrear de punta a punta.

---

## 10. Integración y despliegue continuos

- **GitHub Actions** corre la verificación en cada push: lint, tipos y pruebas. Nada se integra en rojo.
- **Vercel** hace build y despliegue automáticos. Cada rama genera su propia **vista previa**, y la rama principal genera el candidato de producción. **La promoción a producción es manual**, después del GO/NO-GO de G8 emitido por una persona con autoridad de release (§15.2 y Anexo E.4 de MB-PDS). Un push que publica solo porque llegó a la rama principal salta el único gate bloqueante que protege producción.
- Variables de entorno en Vercel, separadas por entorno.
- **Despliegues reversibles:** se puede volver a un despliegue anterior de inmediato.

---

## 11. Documentación del módulo

Todo módulo incluye un `README.md` que responde, como mínimo:

- ¿Qué hace este módulo?
- ¿Cómo se levanta solo, en local?
- ¿Qué expone — resumen de su API y sus eventos?
- ¿Qué variables de entorno necesita?
- ¿Cómo se conectaría a un coordinador central?

Los artefactos que además exige MB-PDS según el perfil del proyecto están en su §11.4. Este README es el mínimo técnico y no los sustituye.

---

## 12. Diseño

El sistema de diseño vive en `tecnico/DISENO.md`, en este mismo repositorio. Define lo que es igual en todo proyecto: que los valores viven como tokens y nunca literales, la escala de espaciado, las reglas de movimiento, las páginas de estado obligatorias y la auditoría móvil.

**Los valores concretos de marca —paleta, tipografía, logotipo— no viven ahí.** Pertenecen a cada producto o cliente y se declaran en su especialización. Una agencia que construye para terceros no puede tener una sola identidad visual; lo que sí puede tener, y este estándar exige, es una sola forma de construirla.

---

## 13. Convenciones de código

- Linter y formateador automáticos, iguales en todos los módulos.
- Tipado estricto activado.
- Nombres en inglés en el código; comentarios y documentación pueden ir en español.
- Manejo de errores explícito: nada de errores silenciados.
- Commits con formato convencional.

---

## 14. Qué hacer cuando este estándar y el proyecto no coinciden

No se resuelve en silencio. Las tres salidas válidas, en orden de preferencia:

1. **El proyecto se ajusta al estándar.** Por defecto.
2. **El estándar se cambia**, si el proyecto reveló que la regla estaba mal. Decisión registrada en `tecnico/DECISIONES.md`, y cambia para todos.
3. **Se registra una excepción** con motivo, alcance y vigencia, conforme a §12.6 de MB-PDS. Una excepción sin fecha de término es una regla nueva escrita en el lugar equivocado.

Lo que no es válido es que el proyecto se desvíe y nadie lo escriba. Eso no produce una excepción: produce un estándar que dice una cosa y un código que hace otra, y a partir de ahí ninguno de los dos es confiable.
