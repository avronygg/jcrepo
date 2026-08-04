---
document_id: ESP-MAIN-BRAIN-MIGRACION
title: Main Brain — migración a standards
version: 1.0
status: ACTIVE
alcance: operación única
last_updated: 2026-08-04
language: es-CL
---

# Main Brain — migración al repositorio `standards`

Operación única. Convierte `docs/01-estandar/` en el submódulo `standards`, unifica las rutas de importación y cierra el hallazgo B-C04.

**Se hace en dos commits, no en uno.** El primero añade el submódulo y cambia las rutas; el segundo elimina los archivos viejos. Así, si Claude Code no carga bien el estándar, revertir es un solo commit y nada se ha perdido.

> **Advertencia honesta.** No tengo acceso al repositorio de Main Brain, así que **este procedimiento no está probado contra él**. El script comprueba sus condiciones previas y se detiene si algo no cuadra, en lugar de seguir a ciegas. Aun así, ejecútalo en una rama.

---

## Requisito previo

El repositorio `standards` tiene que existir en GitHub y estar subido. Si no, el `git submodule add` falla.

---

## Paso 1 — Rama y script

```bash
cd <ruta-del-repo-main-brain>
git checkout -b migracion-standards
```

Guarda esto como `migrar-a-standards.sh` en la raíz del repositorio y ejecútalo:

```bash
#!/usr/bin/env bash
set -euo pipefail

REPO_STANDARDS="git@github.com:mainbrain-cl/standards.git"

echo "== Comprobaciones previas =="

[ -d .git ] || { echo "ERROR: no estás en la raíz de un repositorio git."; exit 1; }

if [ -n "$(git status --porcelain)" ]; then
  echo "ERROR: hay cambios sin confirmar. Confírmalos o guárdalos antes de migrar."
  exit 1
fi

rama=$(git rev-parse --abbrev-ref HEAD)
if [ "$rama" = "main" ] || [ "$rama" = "master" ]; then
  echo "ERROR: estás en $rama. Crea una rama: git checkout -b migracion-standards"
  exit 1
fi

if [ -e standards ]; then
  echo "ERROR: ya existe 'standards'. Revísalo antes de continuar."
  exit 1
fi

[ -f CLAUDE.md ] || { echo "ERROR: no encuentro CLAUDE.md en la raíz."; exit 1; }

echo "  OK — rama '$rama', árbol limpio, sin 'standards' previo."

echo "== Copia de seguridad de CLAUDE.md =="
cp CLAUDE.md CLAUDE.md.antes-de-migrar
echo "  Guardada como CLAUDE.md.antes-de-migrar (no se sube: va a .gitignore)"
grep -qxF 'CLAUDE.md.antes-de-migrar' .gitignore 2>/dev/null || echo 'CLAUDE.md.antes-de-migrar' >> .gitignore

echo "== Añadiendo el submódulo =="
git submodule add "$REPO_STANDARDS" standards

for f in tecnico/ESTANDAR.md tecnico/DISENO.md especializaciones/main-brain.md; do
  [ -f "standards/$f" ] || { echo "ERROR: falta standards/$f. ¿Subiste el repositorio completo?"; exit 1; }
done
echo "  OK — el submódulo trae los tres archivos esperados."

echo "== Reescribiendo las rutas de importación =="
# Elimina TODA línea @ que apunte al estándar antiguo, por cualquiera de las
# tres rutas que convivían (hallazgo B-C04), y deja las tres correctas arriba.
python3 - <<'PY'
import io, re
src = open('CLAUDE.md').read().split('\n')
patron = re.compile(r'^@.*(01-estandar|standards/CLAUDE\.|CLAUDE\.base\.md|DESIGN\.md)')
eliminadas = [l for l in src if patron.match(l)]
cuerpo = [l for l in src if not patron.match(l)]
while cuerpo and cuerpo[0].strip() == '':
    cuerpo.pop(0)
cabecera = [
    '@standards/tecnico/ESTANDAR.md',
    '@standards/tecnico/DISENO.md',
    '@standards/especializaciones/main-brain.md',
    '',
]
open('CLAUDE.md','w').write('\n'.join(cabecera + cuerpo))
print(f"  Líneas de importación antiguas eliminadas: {len(eliminadas)}")
for l in eliminadas:
    print(f"    - {l}")
PY

echo
echo "== Rutas de importación resultantes =="
grep '^@' CLAUDE.md || echo "  (ninguna — revisa CLAUDE.md a mano)"

echo
echo "== Otras referencias al estándar antiguo que quedan en el repositorio =="
grep -rn '01-estandar\|CLAUDE\.base\.md' --include='*.md' . \
  --exclude-dir=standards --exclude-dir=.git || echo "  Ninguna."

cat <<'FIN'

== Listo para el primer commit ==

Revisa CLAUDE.md antes de confirmar. Si está bien:

  git add -A
  git commit -m "Adoptar el estándar de agencia como submódulo standards"

Después, ANTES de borrar nada, abre una sesión de Claude Code en este
repositorio y comprueba que carga el estándar: pregúntale cuál es el techo
de autonomía de agentes. Debe responder A1, citando el §0b del estándar.

Si responde eso, el submódulo está cargando. Continúa con el paso 2.
Si no, revierte con:  git revert HEAD

FIN
```

---

## Paso 2 — Eliminar el estándar antiguo, en un commit aparte

Solo después de verificar que Claude Code carga el submódulo.

```bash
git rm -r docs/01-estandar
git commit -m "Eliminar el estándar antiguo, ya provisto por el submódulo standards"
```

**Los `assets/` del logotipo no se borran.** Si viven en `docs/01-estandar/assets/`, muévelos antes:

```bash
git mv docs/01-estandar/assets docs/assets
```

---

## Paso 3 — La quinta pregunta en la plantilla de decisiones

Es el control contra la deriva, y sin él los tres documentos divergen en unos meses sin que nadie lo note. Añade a la plantilla de `docs/04-decisiones/`:

```markdown
## 5. ¿Contradice MB-PDS o el estándar de agencia?

- [ ] No — es materia de este documento según la tabla de precedencia (Anexo H.7
      de MB-PDS), o no la toca
- [ ] Sí, y es **más estricta** → válido, no requiere nada más
- [ ] Sí, y es **menos estricta** → requiere excepción registrada, con motivo,
      alcance y vigencia, antes de aprobarse
- [ ] No está claro qué documento manda en esta materia → se resuelve añadiendo
      la fila a H.7, no decidiendo caso a caso
```

Las doce decisiones ya tomadas están respondidas en `especializaciones/main-brain.md` §6. Ninguna contradice el estándar — era esperable, porque el estándar se derivó de ellas. La pregunta importa para la decimocuarta.

---

## Paso 4 — Fusionar

```bash
git push -u origin migracion-standards
```

Y abre el pull request. Con la rama principal protegida, la CI del repositorio de Main Brain corre antes de fusionar.

---

## Verificación final

- [ ] `git submodule status` muestra `standards`
- [ ] `CLAUDE.md` tiene exactamente tres líneas `@`, todas bajo `@standards/`
- [ ] No queda ninguna referencia a `01-estandar` ni a `CLAUDE.base.md` fuera del submódulo
- [ ] Claude Code responde A1 al preguntarle por el techo de autonomía
- [ ] `docs/01-estandar/` eliminado, con los `assets/` a salvo
- [ ] La plantilla de decisiones tiene la quinta pregunta
- [ ] Un clon nuevo funciona: `git clone --recurse-submodules`

Ese último punto importa. Quien clone sin `--recurse-submodules` obtiene `standards/` vacío y el estándar no carga. Conviene decirlo en el README del repositorio.

---

## Para traer cambios del estándar, después

```bash
git submodule update --remote standards
git add standards && git commit -m "Actualizar el estándar de agencia"
```

El submódulo apunta a un commit concreto, no a una rama en movimiento. Eso es deliberado: **un cambio en el estándar no altera un proyecto hasta que ese proyecto decide adoptarlo.** Es lo que evita que una regla nueva rompa una build a las tres de la mañana.
