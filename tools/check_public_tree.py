#!/usr/bin/env python3
"""
Garde-fou du dépôt public Nyaox : refuse tout fichier ou contenu qui ne doit jamais être publié.

Usage :
  python3 tools/check_public_tree.py DOSSIER [DOSSIER…]   analyse des dossiers
  python3 tools/check_public_tree.py --files F1 F2 …       analyse de fichiers précis
Code de sortie : 0 si tout est conforme, 1 sinon (liste des problèmes sur la sortie d'erreur).

Refusé :
  - extensions de code source, de configuration de compilation, de clés et de secrets ;
  - motifs de secrets (jetons GitHub, clés privées) et d'identifiants IPTV (get.php?username=,
    player_api.php, password=…) ;
  - adresses IP privées (réseau local) dans les fichiers texte.
Les fichiers binaires (APK, EXE, images, archives) sont analysés pour les motifs les plus sûrs
(jetons, clés privées, URL IPTV avec identifiants) mais pas pour les adresses IP.
"""
import os
import re
import sys

FORBIDDEN_EXT = {".kt", ".kts", ".java", ".gradle", ".jks", ".keystore", ".pem", ".p12", ".pfx", ".env",
                 ".key", ".p8", ".der", ".crt", ".cer", ".properties", ".iml"}
FORBIDDEN_NAMES = {"local.properties", "gradle.properties", "google-services.json", ".env", "id_rsa", "id_ed25519",
                   "secrets.json", "credentials.json"}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
TEXT_EXT = {".md", ".txt", ".html", ".htm", ".css", ".js", ".json", ".yml", ".yaml", ".xml", ".csv", ".py", ".ps1",
            ".sh", ".svg", ".toml", ".ini", ".cfg", ".iss", ""}

# Motifs toujours interdits (texte et binaire)
STRICT = [
    ("jeton GitHub", re.compile(rb"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}")),
    ("jeton GitHub fine-grained", re.compile(rb"\bgithub_pat_[A-Za-z0-9_]{40,}")),
    ("clé privée", re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----")),
    ("URL IPTV avec identifiants", re.compile(rb"get\.php\?[^\s\"'<>]*username=[^\s&\"'<>]+", re.I)),
    ("API Xtream avec identifiants", re.compile(rb"player_api\.php\?[^\s\"'<>]*username=[^\s&\"'<>]+", re.I)),
    ("URL avec identifiants", re.compile(rb"https?://[^/\s:@\"'<>]+:[^/\s@\"'<>]+@[^\s\"'<>]+", re.I)),
]
# Motifs interdits dans les fichiers texte
TEXT_ONLY = [
    ("mot de passe en clair", re.compile(rb"\b(?:password|passwd|pwd|mot_de_passe)\s*[=:]\s*[\"']?[^\s\"'<>{}$]{4,}", re.I)),
    ("mention get.php", re.compile(rb"get\.php\?", re.I)),
    ("mention player_api.php", re.compile(rb"player_api\.php", re.I)),
    ("adresse IP privée", re.compile(
        rb"\b(?:10\.(?:\d{1,3}\.){2}\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b")),
]
# Exceptions documentées : ce script décrit lui-même les motifs qu'il recherche.
SELF = os.path.abspath(__file__)


def scan_file(path, problems):
    name = os.path.basename(path)
    ext = os.path.splitext(name)[1].lower()
    if ext in FORBIDDEN_EXT or name in FORBIDDEN_NAMES:
        problems.append(f"{path} : extension ou nom de fichier interdit")
        return
    if os.path.abspath(path) == SELF:
        return
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as e:
        problems.append(f"{path} : illisible ({e})")
        return
    is_text = ext in TEXT_EXT and b"\x00" not in data[:8192]
    rules = STRICT + (TEXT_ONLY if is_text else [])
    for label, rx in rules:
        m = rx.search(data)
        if m:
            extrait = m.group(0)[:60].decode("utf-8", "replace")
            problems.append(f"{path} : {label} ({extrait!r})")


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    problems, count = [], 0
    if argv[0] == "--files":
        for p in argv[1:]:
            scan_file(p, problems); count += 1
    else:
        for root_arg in argv:
            for root, dirs, files in os.walk(root_arg):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for fn in files:
                    scan_file(os.path.join(root, fn), problems); count += 1
    if problems:
        print(f"REFUS — {len(problems)} problème(s) sur {count} fichier(s) :", file=sys.stderr)
        for p in problems:
            print("  - " + p, file=sys.stderr)
        return 1
    print(f"OK — {count} fichier(s) analysé(s), aucun élément interdit.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
