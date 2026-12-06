#!/usr/bin/env python3
"""Verifica que els wikilinks d'Obsidian resolen (fitxer i ancoratge de títol).

Ús:
    python3 verify-wikilinks.py NOTA.md [NOTA.md ...]
    python3 verify-wikilinks.py --vault /ruta/vault NOTA.md

Sense --vault s'inferreix el vault cercant un directori '.obsidian' pares.
Torna 0 si tot resol, 1 si hi ha algun link trencat.
"""
import argparse
import os
import re
import sys

LINK_RE = re.compile(r"\[\[([^\[\]|#]*)(#[^\[\]|]*)?(?:\|[^\[\]]*)?\]\]")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$", re.M)


def slug(text: str) -> str:
    """Títol de capçalera tal com Obsidian el normalitza dins un [[#...]]."""
    s = re.sub(r"[*_`~]", "", text)  # treu formatatge inline
    s = re.sub(
        r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]",
        lambda m: m.group(2) or m.group(1),
        s,
    )
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)  # links md -> etiqueta
    return re.sub(r"\s+", " ", s).strip()


def headings_of(path):
    """Conjunt de títols amb format d'ancoratge, o None si el fitxer no es pot llegir."""
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return None
    return {slug(m.group(1)) for m in HEADING_RE.finditer(text)}


def find_vault(start: str) -> str:
    """Primer directori mare que contingui .obsidian (sinó, l'arrel de la nota)."""
    cur = os.path.abspath(start)
    if os.path.isfile(cur):
        cur = os.path.dirname(cur)
    while True:
        if os.path.isdir(os.path.join(cur, ".obsidian")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return os.path.dirname(os.path.abspath(start))
        cur = parent


def index_by_basename(vault: str):
    """{nom: [caminys...]} dels .md + imatges/PDF del vault (Obsidian resol per nom)."""
    MEDIA = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf", ".bmp")
    idx = {}
    for root, _dirs, files in os.walk(vault):
        if ".obsidian" in root.split(os.sep):
            continue
        for f in files:
            if f.endswith(".md") or f.lower().endswith(MEDIA):
                idx.setdefault(f, []).append(os.path.join(root, f))
    return idx


def resolve_note(target: str, note: str, vault: str, by_name):
    """Resol l'objectiu d'un [[target]]. Torna (cami, problema_o_None)."""
    if not target:
        return note, None
    if target.startswith("/"):
        cand = os.path.join(vault, target.lstrip("/")) + ".md"
        if os.path.exists(cand):
            return cand, None
        return None, "ruta absoluta inexistent: %s" % target

    here = os.path.join(os.path.dirname(note), target)
    for cand in (here + ".md", os.path.join(vault, target) + ".md"):
        if os.path.exists(cand):
            return os.path.normpath(cand), None

    # Obsidian cau a la resolució per nom de fitxer
    hits = by_name.get(os.path.basename(target) + ".md") or by_name.get(target)
    if hits:
        if len(hits) > 1:
            return hits[0], "ambigú (%d coincidències)" % len(hits)
        return hits[0], None
    return None, "fitxer no trobat: [[%s]]" % target


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("notes", nargs="+")
    ap.add_argument("--vault", help="arrel del vault Obsidian")
    args = ap.parse_args()

    problems = 0
    checked = 0
    vault = args.vault or find_vault(args.notes[0])
    by_name = index_by_basename(vault)
    head_cache = {}

    for note in args.notes:
        note = os.path.abspath(note)
        if not os.path.exists(note):
            print("FALTA  %s" % note)
            problems += 1
            continue
        text = open(note, encoding="utf-8").read()
        for target, anchor in LINK_RE.findall(text):
            checked += 1
            path, err = resolve_note(target, note, vault, by_name)
            if err:
                problems += 1
                print("TRENCAT %s -> %s" % (os.path.relpath(note, vault), err))
                continue
            if not anchor:
                continue
            if path not in head_cache:
                h = headings_of(path)
                if h is None:
                    problems += 1
                    print("TRENCAT %s -> no es pot llegir %s" % (
                        os.path.relpath(note, vault), path))
                    continue
                head_cache[path] = h
            a = slug(anchor[1:].rstrip("\\"))  # \| dins una taula: el \ és l'escapament, no part del títol
            if a not in head_cache[path]:
                problems += 1
                print("TRENCAT %s -> ancoratge inexistent #%s (%s)" % (
                    os.path.relpath(note, vault), a, os.path.relpath(path, vault)))

    print("\n%d links comprovats, %d problemes" % (checked, problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
