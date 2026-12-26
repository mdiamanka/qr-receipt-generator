import sys
import qrcode

# Usage: python3 generate_qr.py "https://ton-lien.com" "nom_fichier.png"
url = sys.argv[1] if len(sys.argv) > 1 else "https://github.com/mdiamanka"
out = sys.argv[2] if len(sys.argv) > 2 else "qr_code.png"

img = qrcode.make(url)
img.save(out)
print(f"QR code généré : {out}")
