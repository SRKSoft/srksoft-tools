"""Run ONCE on your computer:  python get_libs.py
Downloads the helper libraries (PDF merge, QR code, HEIC) into vendor/ so your site serves them itself
instead of depending on a public CDN. Then run  python build.py  again."""
import os, urllib.request
from tools import TOOLS
os.makedirs("vendor", exist_ok=True)
for t in TOOLS:
    if t.get("lib"):
        name = t["lib"].rsplit("/", 1)[1]
        urllib.request.urlretrieve(t["lib"], "vendor/" + name)
        print("saved vendor/" + name)
