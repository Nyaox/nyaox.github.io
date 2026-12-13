#!/usr/bin/env python3
"""
Met à jour le manifeste releases.json du dépôt public (lu par le site pour afficher les téléchargements).

  publier : update_manifest.py releases.json publier --plateforme android|windows --version 0.7.2
            --fichier CHEMIN --url URL [--notes-file NOTES.md]
            → crée ou remplace l'entrée (android : android-tv + android-mobile), "public": true.
  retirer : update_manifest.py releases.json retirer --plateforme android|windows --version 0.7.2 --motif "…"
            → "public": false + motif ; le site repropose automatiquement la version publique précédente.

Les entrées restent dans l'ordre chronologique : le site affiche la DERNIÈRE entrée publique de chaque plateforme.
"""
import argparse, datetime, hashlib, json, os, re, sys

PLATFORMS = {"android": ["android-tv", "android-mobile"], "windows": ["windows"]}
NOTE_MOBILE = "Même fichier que la version TV. Tablette testée ; smartphone non vérifié."


def premiere_phrase(path):
    if not path or not os.path.exists(path):
        return ""
    for line in open(path, encoding="utf-8"):
        t = line.strip()
        if t and not t.startswith("#"):
            t = re.sub(r"[*_`]", "", t)
            return t[:220]
    return ""


def main():
    a = argparse.ArgumentParser()
    a.add_argument("manifest"); a.add_argument("action", choices=["publier", "retirer"])
    a.add_argument("--plateforme", required=True, choices=list(PLATFORMS))
    a.add_argument("--version", required=True)
    a.add_argument("--fichier"); a.add_argument("--url"); a.add_argument("--notes-file"); a.add_argument("--motif", default="")
    o = a.parse_args()
    m = json.load(open(o.manifest, encoding="utf-8")) if os.path.exists(o.manifest) else {"schema": 1, "releases": []}
    m.setdefault("releases", [])
    label = f"{o.version} Alpha"
    plats = PLATFORMS[o.plateforme]

    def same(r):
        return r.get("platform") in plats and r.get("version", "").split(" ")[0] == o.version

    if o.action == "publier":
        if not (o.fichier and o.url):
            sys.exit("--fichier et --url sont requis pour publier")
        h = hashlib.sha256()
        with open(o.fichier, "rb") as f:
            for c in iter(lambda: f.read(1 << 20), b""):
                h.update(c)
        notes = premiere_phrase(o.notes_file)
        m["releases"] = [r for r in m["releases"] if not same(r)]
        for p in plats:
            m["releases"].append({
                "platform": p, "version": label, "file": os.path.basename(o.fichier),
                "size": os.path.getsize(o.fichier), "date": datetime.date.today().isoformat(),
                "url": o.url, "sha256": h.hexdigest(),
                "notes": NOTE_MOBILE if p == "android-mobile" else notes,
                "public": True, "retiree": None})
    else:
        found = False
        for r in m["releases"]:
            if same(r):
                r["public"] = False
                r["retiree"] = {"date": datetime.date.today().isoformat(), "motif": o.motif}
                found = True
        if not found:
            sys.exit(f"Aucune entrée {o.plateforme} {o.version} dans le manifeste")
    with open(o.manifest, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2); f.write("\n")
    print(json.dumps([r for r in m["releases"] if same(r)], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
