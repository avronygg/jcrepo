---
document_id: MB-PDS-CR-003
title: CR-003 — Estándar Técnico de Agencia
version: 1.0
status: APPROVED
owner: Juan Carlos Carrasco Silva — propietario metodológico
mbpds_version_origen: 0.4
mbpds_version_destino: 0.5
date: 2026-08-04
---

# CR-003 — Estándar Técnico de Agencia

## 1. Qué motiva el cambio

El objetivo declarado es que todos los desarrollos de la agencia compartan kit tecnológico, lógica, protocolos, conectividad entre sí y seguridad, para que sean estandarizados y ordenados.

**MB-PDS no puede dar eso, y no por omisión.** §1.4 lo declara agnóstico de tecnología y DEC-148 lo hizo transversal precisamente para que sirviera también a iniciativas sin componente de sistema. MB-PDS responde cómo se decide, se aprueba y se valida. Lo que falta responde con qué se construye y cómo se conecta.

**Ese segundo documento ya existía, dentro de un producto.** El estándar base de Main Brain contenía el contrato de enchufe, el stack, la tenancy con RLS, la seguridad aplicada, la Ley 21.719, las pruebas, la observabilidad, el despliegue y el sistema de diseño. Todo eso es agnóstico del producto; estaba declarado como si no lo fuera.

CR-002 lo inscribió como especialización del producto Main Brain. Con el objetivo de agencia sobre la mesa, esa inscripción se queda corta: obligaría a cada proyecto nuevo a copiar el estándar de un producto o a escribir el suyo.

## 2. Qué se aprueba — DEC-156

El estándar técnico pasa a ser **de agencia**. Se separa en tres niveles:

| Nivel | Qué contiene | Dónde vive |
|---|---|---|
| **Estándar Técnico de Agencia** | Stack, contrato de enchufe, datos, seguridad, privacidad, pruebas, carga, observabilidad, despliegue, documentación mínima, convenciones de código; y la **forma** del sistema de diseño | `tecnico/` |
| **Especialización de producto** | Lo que es cierto de un producto y solo de él: dominios, hub, modelo comercial, y los **valores de marca** | `especializaciones/` |
| **Desviación de módulo** | Solo lo que se aparta, con razón funcional | En el proyecto |

### La separación entre forma y marca

Es la parte menos obvia y la que más consecuencias tiene. El sistema de diseño de origen mezclaba **cómo se construye una interfaz** —que los valores viven como tokens, la escala de 4 px, las tres duraciones de movimiento, las páginas de estado obligatorias, la auditoría móvil de catorce puntos, la accesibilidad— con **la identidad de un producto concreto**: el rosa, Geist, el logotipo del cerebro.

Mientras el único destinatario fuera un producto propio, mezclarlos no molestaba. En cuanto la agencia construye para un cliente con su propia identidad —y el Anexo I de MB-PDS existe precisamente porque eso ocurre— un sistema de diseño con la paleta incrustada no se puede reutilizar.

Separados, llega un cliente nuevo, se cambia un archivo, y las demás doscientas reglas siguen aplicando.

### Regla de promoción

Lo que empieza a ser cierto de un segundo proyecto deja de pertenecer a la especialización y sube al estándar de agencia. Es lo que hace que el estándar crezca con experiencia acumulada en vez de con especulación.

Dos proyectos resolviendo el mismo patrón de forma distinta es la señal de que faltaba una regla, no de que cada uno tenga razón.

## 3. Qué se descartó

**Fusionar el estándar técnico con MB-PDS.** Seguridad, datos y despliegue quedan tratados en ambos y divergirían — el fallo del que provinieron doce de las veintisiete contradicciones de v0.1. Además ata dos cadencias incompatibles: el estándar técnico cambia con cada decisión de producto, MB-PDS por solicitud de cambio.

**Dejar el estándar dentro del repositorio del producto.** Invierte la jerarquía —la base transversal viviría dentro de uno de los proyectos que gobierna— y obliga a copiarla para reutilizarla.

**Un repositorio por documento.** Se evaluó separar metodología y estándar técnico en dos repositorios. Se descartó: todo proyecto necesita ambos, y dos submódulos que hay que mantener sincronizados producen exactamente la desincronización que se quiere evitar. **Conviven en un repositorio y no se fusionan**: carpetas, registros de decisiones y propietarios separados.

**Mantener los nombres de archivo con versión.** `MB-PDS_Proposed_v0.4.md` en git renombra el archivo en cada versión, rompe los enlaces y convierte el diff en borrado más alta. Los nombres pasan a ser estables y la versión vive en el front matter y en las etiquetas de git. Por el mismo motivo desaparece la carpeta de versiones anteriores: `git log` responde mejor esa pregunta.

## 4. Qué cambia en MB-PDS

| Sección | Cambio | Tipo |
|---|---|---|
| H.6 | El registro pasa a dos niveles: estándar de agencia y especialización de producto. Se añaden la regla de cascada y la regla de promoción | Normativo — DEC-156 |
| H.7 | La tabla rige entre MB-PDS y el estándar de agencia, y por herencia con las especializaciones. Se separa la fila de diseño en forma y marca | Normativo — DEC-156 |
| Front matter y estado | Versión 0.5, nombres de archivo estables | Editorial |

## 5. Riesgo que abre este cambio

`MBPDS-RISK-2026-0006` — **estándar de agencia derivado de un solo producto.**

Las reglas del estándar nacieron de las necesidades de una plataforma de marketing modular multi-cliente. Algunas pueden no generalizar: un sitio institucional sin cuentas de usuario no necesita `tenant_id` en toda tabla, y un entregable de consultoría no necesita `/health`.

**No hay forma de saber cuáles hasta que un segundo proyecto de otro tipo lo use.** El control es el registro de fricción de ese segundo proyecto, y §14 del estándar técnico deja abierta la vía: la regla se cambia para todos, o se registra excepción con vigencia. Lo que no es válido es que un proyecto se desvíe y nadie lo escriba.

Anotarlo ahora importa porque el riesgo opuesto —que el estándar se perciba como sobredimensionado y se ignore entero— es el que mata estándares.

## 6. Impacto sobre proyectos en curso

**Main Brain.** Su estándar base deja de vivir en `docs/01-estandar/` y pasa a ser el submódulo `standards`. Sus doce decisiones siguen vigentes y ninguna contradice el estándar de agencia — era esperable, porque el estándar se derivó de ellas. Lo que sí cambia es la ruta de importación, y eso resuelve de paso el hallazgo B-C04: tres rutas distintas en el mismo documento pasan a ser una.

**Ningún otro proyecto.** No hay otros ejecutándose bajo estos documentos.

## 7. Verificación

Validador estructural sobre MB-PDS v0.5 con su registro: 0 errores, 0 advertencias. La validación queda además automatizada en `.github/workflows/validar.yml`, que corre en cada pull request y comprueba tres cosas: la estructura de MB-PDS, que los archivos referenciados existan, y que toda decisión técnica declare si contradice MB-PDS.

## 8. Siguiente acción exacta

Crear el repositorio `standards` en la organización, subir esta carpeta, y añadirlo como submódulo al repositorio de Main Brain sustituyendo `docs/01-estandar/`.
