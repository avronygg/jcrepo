# Publicar el repositorio `standards`

Para quien reciba este paquete y tenga permisos en la organización de GitHub.

---

## Qué es esto

La base común de todos los desarrollos de la agencia: el estándar técnico —stack, contrato entre módulos, datos, seguridad, protección de datos personales, pruebas, despliegue y sistema de diseño— y la metodología de proceso que lo acompaña.

Cada proyecto lo consumirá como **submódulo de git**, no como copia. Por eso necesita repositorio propio.

**La carpeta `standards/` de este paquete ya es un repositorio de git completo**: cuatro commits y la etiqueta `v0.5`. No hay que inicializar nada ni reconstruir el historial.

---

## Datos de la publicación

| Campo | Valor |
|---|---|
| Organización | `mainbrain-cl` |
| Nombre del repositorio | `standards` |
| Visibilidad | **Privado** |
| Rama principal | `main` |
| Etiqueta a subir | `v0.5` |

---

## Aviso importante antes de empezar

**No subas los archivos arrastrándolos a la interfaz web de GitHub.** Eso publica el contenido pero **destruye el historial y la etiqueta**, que son parte de lo que este repositorio necesita para funcionar: los documentos no llevan la versión en el nombre precisamente porque el historial de git es quien la lleva.

Tiene que hacerse con `git push`, desde una terminal.

---

## Pasos

### 1. Crear el repositorio en GitHub, vacío

En la organización `mainbrain-cl`, nuevo repositorio privado llamado `standards`.

**Sin README, sin `.gitignore`, sin licencia.** Si GitHub crea un commit inicial, el push del paso 3 es rechazado y hay que resolver un conflicto que no debería existir.

### 2. Descomprimir y comprobar

```bash
unzip standards-para-github.zip
cd standards-para-github/standards
git log --oneline
git tag
```

Debe mostrar cuatro commits y la etiqueta `v0.5`. Si `git log` falla, el `.git/` no sobrevivió a la descompresión: usa un descompresor que conserve carpetas ocultas, o `unzip` desde terminal.

### 3. Conectar y subir

Con SSH:

```bash
git remote add origin git@github.com:mainbrain-cl/standards.git
git push -u origin main
git push origin v0.5
```

Con HTTPS, la única línea que cambia es la primera:

```bash
git remote add origin https://github.com/mainbrain-cl/standards.git
```

### 4. Comprobar que la validación automática pasa

Pestaña **Actions** del repositorio. Debe aparecer «Validar estándares» con **cuatro trabajos en verde**:

- Validación estructural de MB-PDS
- Referencias entre documentos
- La skill está sincronizada con MB-PDS
- Toda decisión declara si contradice MB-PDS

Si alguno falla, el mensaje dice exactamente qué archivo falta o qué referencia no resuelve. Los cuatro pasaban antes de empaquetar.

### 5. Proteger la rama principal

**Settings → Branches → Add rule** sobre `main`:

- Require a pull request before merging
- Require status checks to pass → selecciona los cuatro trabajos de «Validar estándares»

Sin esto la validación informa pero no bloquea, y un estándar que avisa pero no impide se degrada igual que uno que no existe.

### 6. Dar acceso al equipo

Lectura para todo el equipo de desarrollo. Escritura solo para quien mantenga el estándar.

---

## Cuando esté hecho

Avisa con la URL del repositorio y si los cuatro trabajos pasaron. A partir de ahí, cada proyecto lo añade como submódulo:

```bash
git submodule add git@github.com:mainbrain-cl/standards.git standards
```

Y quien clone un proyecto que lo use necesita:

```bash
git clone --recurse-submodules <url-del-proyecto>
```

Sin `--recurse-submodules` la carpeta `standards/` llega vacía y el estándar no carga. Conviene que quede dicho en el README de cada proyecto.

---

## Si algo no cuadra

No fuerces el push ni resuelvas conflictos a ciegas. Los dos fallos previsibles son:

**«Updates were rejected»** — el repositorio se creó con README. Bórralo y créalo vacío, o resuelve con `git push --force-with-lease origin main` **solo si estás seguro** de que el repositorio remoto no tiene nada que valga la pena.

**«Permission denied (publickey)»** — falta la clave SSH en la cuenta. Usa la URL HTTPS del paso 3.

Cualquier otra cosa, consúltala antes de tocar. El historial de este repositorio es parte del entregable.
