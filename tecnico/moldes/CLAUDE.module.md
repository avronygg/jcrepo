@standards/tecnico/ESTANDAR.md
@standards/tecnico/DISENO.md

# CLAUDE.md — Módulo: [NOMBRE]

> **Cómo se usa.** Este archivo es el `CLAUDE.md` de un módulo y vive en su carpeta. Se completa con el plan de ese módulo.
>
> Las dos primeras líneas importan el estándar técnico y el sistema de diseño desde el submódulo `standards`. **Nada de eso se repite aquí.** Si el proyecto tiene especialización propia, se añade su línea de importación.
>
> **Qué es este archivo.** La lista de temas que siempre hay que contemplar antes de construir. Es una checklist, no el plan.

---

## Lo que ya viene resuelto — heredado, no se reinventa

Importado desde el estándar. No hace falta redefinirlo aquí:

- **Stack** — lenguaje, framework, base de datos, autenticación.
- **Contrato de enchufe** — endpoints estándar, API versionada, eventos, configuración por variables de entorno.
- **Identidad** — emisión y validación del pase. Autorización distribuida por módulo.
- **Datos** — esquema propio aislado, `tenant_id` en toda tabla, RLS, campos base y borrado lógico.
- **Seguridad** — OWASP, validación de entrada, secretos, cabeceras, auditoría, límite de tasa, escaneo de dependencias, respaldos.
- **Protección de datos personales** — privacidad desde el diseño, cifrado en reposo, derechos del titular, borrado por evento, registro de tratamiento, retención, brechas, encargados.
- **Calidad y operación** — pruebas unitarias, de integración y extremo a extremo, carga, observabilidad, integración y despliegue continuos.
- **Diseño** — el sistema compartido. El módulo lo consume; no inventa un look propio.

---

## Lo que se define en el plan de este módulo

> Este archivo **no desarrolla** estos temas: los deja anotados. Cada uno se completa cuando llega el plan.

- **Propósito y alcance** — qué hace y, sobre todo, **qué no hace**.
- **Dominio y entidades** — el modelo propio.
- **Casos de uso y flujos principales** — los recorridos clave del usuario.
- **Esquema de datos concreto** — las tablas del dominio, sobre la estructura estándar.
- **Capacidades que ofrece** — su API y los eventos que emite, sobre el contrato de enchufe.
- **Qué necesita de afuera** — qué consume de otros módulos y cómo degrada si no está.
- **Roles y permisos propios** — quién puede hacer qué dentro del módulo.
- **Multi-cliente** — qué entidades son por cliente y si alguna es global.
- **Integraciones externas** — pagos, mensajería, calendario, y qué pasa si el proveedor falla.
- **Declaración de protección de datos** — qué datos personales trata y con qué finalidad, si hay sensibles, plazo de retención, y si requiere delegado o evaluación de impacto.
- **Umbrales propios de calidad** — concurrencia objetivo, tiempo de respuesta en p95, punto de quiebre.
- **Específico del tipo de módulo** — SEO y accesibilidad en web, pagos en comercio, zonas horarias en agenda, segmentación en CRM, y lo legal particular del dominio validado con un especialista.
- **Componentes de interfaz propios** — las pantallas específicas, construidas sobre el sistema de diseño sin alterar la identidad.

---

## Recordatorio

- Todo el estándar se **hereda**; no se reescribe aquí.
- Los temas de la lista anterior se definen en el plan, no en este archivo.
- El conector es **genérico e idéntico** en todos los módulos. Lo único que cambia es qué ofrece y qué necesita cada uno a través de él.

---

## Correspondencia con MB-PDS

Este archivo cubre la definición técnica del módulo. **No sustituye** los artefactos que MB-PDS exige según el perfil del proyecto: la clasificación, el registro de decisiones, los gates y su evidencia. Para un proyecto Ligero, el kit de `metodologia/kit-ligero/` los cubre todos y se completa en paralelo a este archivo.
