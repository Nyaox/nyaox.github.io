"""Tests du garde-fou : python3 tools/test_check_public_tree.py
Les motifs sont assemblés à l'exécution pour que ce fichier passe lui-même le garde-fou."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "check_public_tree.py")

def run(d):
    return subprocess.run([sys.executable, SCRIPT, d], capture_output=True, text=True).returncode

def case(files):
    d = tempfile.mkdtemp()
    for name, content in files.items():
        mode = "wb" if isinstance(content, bytes) else "w"
        with open(os.path.join(d, name), mode) as f:
            f.write(content)
    return run(d)

assert case({"README.md": "Nyaox, lecteur IPTV gratuit. M3U, Xtream Codes, XMLTV."}) == 0
assert case({"Main.kt": "fun main() {}"}) == 1
assert case({"signing.jks": b"\x00"}) == 1
assert case({".env": "A=1"}) == 1
assert case({"notes.md": "http://srv.example:8080/" + "get" + ".php?user" + "name=u&pass" + "word=p&type=m3u"}) == 1
assert case({"notes.md": "http://srv.example/" + "player_api" + ".php?user" + "name=u"}) == 1
assert case({"a.md": "ghp_" + "a" * 36}) == 1
assert case({"a.md": "github_pat_" + "a" * 50}) == 1
assert case({"a.md": "-----BEGIN " + "PRIVATE KEY-----"}) == 1
assert case({"a.md": "TV : 192." + "168.1.20"}) == 1
assert case({"a.yml": "pass" + "word: hunter22"}) == 1
assert case({"app.apk": b"\x00binaire sans secret"}) == 0
assert case({"app.apk": b"\x00ghp_" + b"b" * 36}) == 1
print("OK — 13 cas vérifiés")
