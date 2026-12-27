#!/usr/bin/env python3
"""Scan post-deploy des pages légales rendues : vérifications typographiques.

Usage : python3 typo-check.py https://site.fr/mentions-legales [URL2 ...]
Signale :
  1. mots collés aux éléments inline (mot<a>, mot<strong>, </a>mot, </strong>mot)
     — sauf apostrophe française (l'<strong> est légitime)
  2. adresses sur une ligne (rue + code postal dans le même nœud texte sans <br>)
Sortie : liste des problèmes, exit 1 si problème trouvé.
"""
import re
import subprocess
import sys

APOSTROPHE_PREFIXES = (
    "l", "d", "n", "s", "j", "c", "m", "t",
    "qu", "jusqu", "lorsqu", "puisqu",
)
APOSTROPHE_OK = tuple(f"{p}{q}" for p in APOSTROPHE_PREFIXES for q in ("'", "\u2019"))
INLINE = "a|strong|em|code|b|i"
STREET_RE = re.compile(
    r"(?i)\b\d+\s*(?:bis|ter)?\s*(?:rue|avenue|av\.|boulevard|bd\.?|place|impasse|allée|chemin|route|quai|cours|square|passage|str\.|weg)\b"
)


def fetch(url):
    r = subprocess.run(
        ["curl", "-fsSL", "--max-time", "15", "--", url],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        err = (r.stderr or "").strip() or f"exit {r.returncode}"
        return None, err
    if not r.stdout.strip():
        return None, "réponse vide"
    return r.stdout, None


def check(url):
    page, err = fetch(url)
    if err is not None:
        return [f"erreur de récupération HTTP : {err}"]
    return check_html(page)


def check_html(page):
    issues = []
    # 1. espaces manquants
    for m in re.finditer(r"([^\s<>]{2,30})(<(%s)[ >])" % INLINE, page):
        w = m.group(1)
        if w.startswith("data-") or "</" in w:
            continue
        if any(w.lower().endswith(a) for a in APOSTROPHE_OK):
            continue
        issues.append(f"mot collé AVANT <{m.group(3)}> : '...{w[-24:]}'")
    for m in re.finditer(r"</(%s)>([a-zA-ZÀ-ÖØ-öø-ÿŒœÆæ]{2,20})" % INLINE, page):
        issues.append(f"mot collé APRÈS </{m.group(1)}> : '{m.group(2)[:24]}...'")
    # 2. adresse sur une ligne : nœud texte contenant rue + code postal
    for m in re.finditer(r">([^<>]{10,120})<", page):
        t = m.group(1)
        if STREET_RE.search(t) and re.search(r"\b\d{5}\b", t):
            issues.append(f"adresse sur une ligne : '{t.strip()[:60]}'")
    return issues


def main():
    urls = sys.argv[1:]
    if not urls:
        print(__doc__)
        sys.exit(2)
    total = 0
    for url in urls:
        issues = check(url)
        print(f"== {url}")
        if not issues:
            print("   OK")
        for i in issues:
            print(f"   !! {i}")
        total += len(issues)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
