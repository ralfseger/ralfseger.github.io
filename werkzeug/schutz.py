#!/usr/bin/env python3
"""Passwortschutz der Homepage. Passwort kommt aus der Umgebungsvariable SEITE_PW.

  schutz.py auspacken ZIEL     quelle.enc nach ZIEL entschlüsseln (Astro-Projekt)
  schutz.py bauen PROJEKT      PROJEKT (mit fertigem dist/) nach seite/ und quelle.enc verschlüsseln
Benötigt: pip install cryptography
"""
import base64, io, json, os, re, shutil, sys, tarfile
from pathlib import Path
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

W = Path(__file__).resolve().parent.parent
PW = os.environ["SEITE_PW"].encode()
N = 600000

def key(salt): return AESGCM(PBKDF2HMAC(hashes.SHA256(), 32, salt, N).derive(PW))
def enc(b):  # Aufbau: 16 Byte Salt, 12 Byte IV, Chiffrat
    s, iv = os.urandom(16), os.urandom(12)
    return s + iv + key(s).encrypt(iv, b, None)
def dec(b): return key(b[:16]).decrypt(b[16:28], b[28:], None)

def auspacken(ziel):
    with tarfile.open(fileobj=io.BytesIO(dec((W/"quelle.enc").read_bytes()))) as t:
        t.extractall(ziel, filter="data")

def bauen(p):
    p, dist = Path(p), Path(p)/"dist"
    h = (dist/"index.html").read_text()
    uri = lambda u, m: f"data:{m};base64," + base64.b64encode((dist/u.lstrip("/")).read_bytes()).decode()
    def bild(m):  # je Bild nur die größte WebP-Fassung, direkt eingebettet
        b = m.group(0)
        src = re.search(r'srcset="([^"]*)" type="image/webp"', b).group(1).split(",")[-1].split()[0]
        b = re.sub(r"<source[^>]*>", "", b)
        b = re.sub(r' (srcset|sizes)="[^"]*"', "", b)
        return re.sub(r' src="[^"]*"', lambda _: f' src="{uri(src, "image/webp")}"', b)
    h = re.sub(r"<picture.*?</picture>", bild, h, flags=re.S)
    h = re.sub(r'<link rel="stylesheet" href="([^"]*)">', lambda m: "<style>" + (dist/m.group(1).lstrip("/")).read_text() + "</style>", h)
    assert "/_astro/" not in h, "Nicht eingebettete Datei gefunden"
    s = W/"seite"
    shutil.rmtree(s, ignore_errors=True); s.mkdir()
    shutil.copytree(dist/"fonts", s/"fonts"); shutil.copy(dist/"favicon.svg", s)
    (s/".nojekyll").touch(); (s/"robots.txt").write_text("User-agent: *\nDisallow: /\n")
    (s/"inhalt.bin").write_bytes(enc(h.encode()))
    shutil.copy(W/"werkzeug"/"tor.html", s/"index.html")
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode="w:gz") as t:
        for f in ("src", "public", "package.json", "package-lock.json", "astro.config.mjs", ".gitignore"):
            t.add(p/f, f)
    (W/"quelle.enc").write_bytes(enc(b.getvalue()))

{"auspacken": auspacken, "bauen": bauen}[sys.argv[1]](sys.argv[2])
