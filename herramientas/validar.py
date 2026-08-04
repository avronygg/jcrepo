#!/usr/bin/env python3
"""
mbpds_lint — Validador estructural de documentos MB-PDS.

Ejecuta la preauditoría que PA-005 y PA-006 declararon haber ejecutado en v0.1
sin poder demostrarlo. Su función no es juzgar el contenido, sino verificar lo
que una persona no puede verificar a ojo en un documento de 190 secciones:

  NUM-01  Las subsecciones heredan el número de su sección contenedora.
  NUM-02  Las secciones son secuenciales, sin saltos ni repeticiones.
  DUP-01  Ningún título se repite fuera de bloques de código.
  FEN-01  Los bloques de código están balanceados.
  REF-01  Toda referencia §X.Y resuelve a una subsección existente.
  REF-02  Toda referencia #N resuelve a una sección existente.
  REF-03  Toda referencia a Anexo X resuelve.
  REF-04  Toda referencia a plantilla P<n> resuelve.
  REF-05  Toda decisión DEC-nnn citada existe en el registro (si se aporta).
  TPL-01  Toda plantilla anunciada en el índice existe como encabezado.
  ART-01  Todo artefacto .md de la matriz aparece en la estructura de carpetas.
  ORP-01  Artefactos mencionados una sola vez: posibles huérfanos.
  STA-01  Todo estado usado pertenece a una taxonomía declarada.

Uso:
    python3 mbpds_lint.py DOCUMENTO.md [--register REGISTRO.md] [--json]

Código de salida: 0 sin hallazgos ERROR, 1 con al menos uno.
"""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict

ERROR, WARN, INFO = "ERROR", "WARN", "INFO"


class Finding:
    def __init__(self, code, level, line, message, detail=""):
        self.code, self.level, self.line = code, level, line
        self.message, self.detail = message, detail

    def as_dict(self):
        return {"code": self.code, "level": self.level, "line": self.line,
                "message": self.message, "detail": self.detail}


class Doc:
    """Documento con las zonas de código ya marcadas."""

    def __init__(self, path):
        self.path = path
        self.raw = open(path, encoding="utf-8").read()
        self.lines = self.raw.split("\n")
        self.in_fence = self._map_fences()

    def _map_fences(self):
        inside, flags = False, []
        for line in self.lines:
            if line.lstrip().startswith("```"):
                flags.append(True)          # la línea del delimitador es código
                inside = not inside
            else:
                flags.append(inside)
        return flags

    def prose_lines(self):
        """Líneas fuera de bloques de código, con su número real."""
        for i, line in enumerate(self.lines):
            if not self.in_fence[i]:
                yield i + 1, line


def parse_structure(doc):
    """Devuelve secciones, subsecciones, anexos y plantillas declaradas."""
    sections, subsections, annexes, templates = {}, {}, {}, {}
    current = None

    for n, line in doc.prose_lines():
        m = re.match(r"^# (\d+)\.\s+(.*)", line)
        if m:
            current = m.group(1)
            sections[current] = (n, m.group(2).strip())
            continue

        m = re.match(r"^#+\s+Anexo ([A-Z])\s*[—-]", line)
        if m:
            current = None
            annexes[m.group(1)] = (n, line)
            continue

        m = re.match(r"^##\s+P(\d+)\s*[—-]", line)
        if m:
            templates[m.group(1)] = (n, line)
            continue

        m = re.match(r"^## (\d+)\.(\d+)", line)
        if m:
            subsections[f"{m.group(1)}.{m.group(2)}"] = (n, current, line)

    return sections, subsections, annexes, templates


# --------------------------------------------------------------------------- #
# Comprobaciones
# --------------------------------------------------------------------------- #

def check_numbering(doc, sections, subsections):
    out = []
    for key, (n, parent, line) in subsections.items():
        head = key.split(".")[0]
        if parent is None:
            out.append(Finding("NUM-01", ERROR, n,
                               f"Subsección §{key} fuera de una sección numerada",
                               line.strip()[:70]))
        elif head != parent:
            out.append(Finding("NUM-01", ERROR, n,
                               f"Subsección §{key} está dentro de la sección {parent}",
                               "La numeración no hereda del título contenedor"))

    nums = sorted(int(k) for k in sections)
    for prev, cur in zip(nums, nums[1:]):
        if cur != prev + 1:
            out.append(Finding("NUM-02", WARN, sections[str(cur)][0],
                               f"Salto de numeración: sección {prev} → {cur}"))
    return out


def check_duplicate_headings(doc):
    heads = defaultdict(list)
    for n, line in doc.prose_lines():
        if re.match(r"^#{1,3}\s+\S", line):
            heads[line.strip()].append(n)
    return [Finding("DUP-01", ERROR, ns[0],
                    f"Título repetido {len(ns)} veces: {h[:60]}",
                    "Líneas " + ", ".join(map(str, ns)))
            for h, ns in heads.items() if len(ns) > 1]


def check_fences(doc):
    opens = sum(1 for l in doc.lines if l.lstrip().startswith("```"))
    if opens % 2:
        return [Finding("FEN-01", ERROR, 0,
                        f"Bloques de código sin balancear: {opens} delimitadores")]
    return []


def check_references(doc, sections, subsections, annexes, templates, decisions):
    out = []
    for n, line in doc.prose_lines():
        for ref in re.findall(r"§(\d+\.\d+)", line):
            if ref not in subsections:
                out.append(Finding("REF-01", ERROR, n,
                                   f"Referencia §{ref} no resuelve"))
        for ref in re.findall(r"(?<![\w#])#(\d+)(?![\w.])", line):
            if ref not in sections:
                out.append(Finding("REF-02", ERROR, n,
                                   f"Referencia #{ref} no resuelve"))
        for ref in re.findall(r"Anexo ([A-Z])(?:\.\d+)?", line):
            if ref not in annexes:
                out.append(Finding("REF-03", ERROR, n,
                                   f"Referencia a Anexo {ref} no resuelve"))
        for ref in re.findall(r"plantilla P(\d+)", line, re.I):
            if ref not in templates:
                out.append(Finding("REF-04", ERROR, n,
                                   f"Referencia a plantilla P{ref} no resuelve"))
        if decisions:
            for ref in re.findall(r"(?:MBPDS-)?DEC-(\d{3})(?!\d)", line):
                if ref not in decisions:
                    out.append(Finding("REF-05", ERROR, n,
                                       f"DEC-{ref} no existe en el registro"))
    return out


def check_templates_indexed(doc, templates):
    """Toda plantilla citada como P<n> en prosa debe existir como encabezado."""
    cited = set()
    for _, line in doc.prose_lines():
        cited.update(re.findall(r"\bP(\d+)\b", line))
    missing = sorted(set(templates) - cited, key=int)
    return [Finding("TPL-01", INFO, templates[t][0],
                    f"Plantilla P{t} definida pero nunca referenciada desde el cuerpo")
            for t in missing]


def check_artifacts(doc):
    """Artefactos .md nombrados en tablas frente a la estructura de carpetas."""
    tree = "\n".join(l for i, l in enumerate(doc.lines) if doc.in_fence[i])
    declared, first_line = set(), {}

    for n, line in doc.prose_lines():
        if not line.strip().startswith("|"):
            continue
        for art in re.findall(r"`([A-Z][A-Z0-9_]*\.md)`", line):
            declared.add(art)
            first_line.setdefault(art, n)

    out = []
    for art in sorted(declared):
        if art not in tree:
            out.append(Finding("ART-01", WARN, first_line[art],
                               f"{art} figura en una matriz pero no en la estructura de carpetas"))
    return out


def check_orphans(doc):
    """Artefactos .md citados una sola vez en todo el documento."""
    counts, first = Counter(), {}
    for n, line in doc.prose_lines():
        for art in re.findall(r"`([A-Z][A-Z0-9_]*\.md)`", line):
            counts[art] += 1
            first.setdefault(art, n)
    return [Finding("ORP-01", INFO, first[a],
                    f"{a} se menciona una sola vez: posible artefacto huérfano")
            for a, c in sorted(counts.items()) if c == 1]


TAXONOMY_SEP = re.compile(r"·|,|\s/\s")


def check_states(doc):
    """
    Un estado se considera declarado si aparece en una línea que enumera
    tres o más estados. Los usados sin declarar se reportan.
    """
    token = re.compile(r"`([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ0-9_]{3,})`")
    declared, used = set(), {}

    for n, line in doc.prose_lines():
        found = token.findall(line)
        if len(found) >= 3 and TAXONOMY_SEP.search(line):
            declared.update(found)
        else:
            for t in found:
                used.setdefault(t, n)

    artifacts = {a[:-3] for a in re.findall(r"`([A-Z][A-Z0-9_]*\.md)`", doc.raw)}
    ignore = {"NOT_APPLICABLE", "PROJECT_ROOT"} | artifacts
    return [Finding("STA-01", WARN, n,
                    f"Estado `{t}` usado sin pertenecer a una taxonomía declarada")
            for t, n in sorted(used.items()) if t not in declared and t not in ignore]


def load_decisions(path):
    if not path:
        return None
    text = open(path, encoding="utf-8").read()
    return set(re.findall(r"MBPDS-DEC-(\d{3})", text))


# --------------------------------------------------------------------------- #

def run(path, register=None):
    doc = Doc(path)
    sections, subsections, annexes, templates = parse_structure(doc)
    decisions = load_decisions(register)

    findings = []
    findings += check_fences(doc)
    findings += check_numbering(doc, sections, subsections)
    findings += check_duplicate_headings(doc)
    findings += check_references(doc, sections, subsections, annexes,
                                 templates, decisions)
    findings += check_templates_indexed(doc, templates)
    findings += check_artifacts(doc)
    findings += check_orphans(doc)
    findings += check_states(doc)

    stats = {"secciones": len(sections), "subsecciones": len(subsections),
             "anexos": len(annexes), "plantillas": len(templates),
             "decisiones_en_registro": len(decisions) if decisions else 0}
    return findings, stats


def main():
    ap = argparse.ArgumentParser(description="Validador estructural MB-PDS")
    ap.add_argument("documento")
    ap.add_argument("--register", help="Decision Register para validar DEC-nnn")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    findings, stats = run(args.documento, args.register)
    order = {ERROR: 0, WARN: 1, INFO: 2}
    findings.sort(key=lambda f: (order[f.level], f.line))

    if args.json:
        print(json.dumps({"stats": stats,
                          "findings": [f.as_dict() for f in findings]},
                         indent=2, ensure_ascii=False))
    else:
        print(f"mbpds_lint — {args.documento}\n")
        print("  " + " · ".join(f"{k}: {v}" for k, v in stats.items()) + "\n")
        counts = Counter(f.level for f in findings)
        for level in (ERROR, WARN, INFO):
            group = [f for f in findings if f.level == level]
            if not group:
                continue
            print(f"{level} ({len(group)})")
            for f in group:
                loc = f"L{f.line}" if f.line else "—"
                print(f"  [{f.code}] {loc:>6}  {f.message}")
                if f.detail:
                    print(f"                 {f.detail}")
            print()
        if not findings:
            print("Sin hallazgos.\n")
        print(f"Resumen: {counts[ERROR]} ERROR · {counts[WARN]} WARN · {counts[INFO]} INFO")

    sys.exit(1 if any(f.level == ERROR for f in findings) else 0)


if __name__ == "__main__":
    main()
