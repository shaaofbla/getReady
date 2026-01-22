from PIL import Image

# Logo-Dateien laden
sizes = [16, 32, 64]
images = []

print("Lade PNG-Dateien...")
for size in sizes:
    try:
        img = Image.open(f"logo_{size}x{size}.png")
        images.append(img)
        print(f"✓ logo_{size}x{size}.png geladen")
    except FileNotFoundError:
        print(f"⚠ logo_{size}x{size}.png nicht gefunden")

# .ico-Datei erstellen mit mehreren Größen
if images:
    images[0].save(
        "favicon.ico",
        format="ICO",
        sizes=[(img.width, img.height) for img in images]
    )
    print("✓ favicon.ico erstellt")
else:
    print("❌ Keine PNG-Dateien gefunden")

# Auch für Version ohne Text
images_notext = []
print("\nLade PNG-Dateien (ohne Text)...")
for size in sizes:
    try:
        img = Image.open(f"logo_notext_{size}x{size}.png")
        images_notext.append(img)
        print(f"✓ logo_notext_{size}x{size}.png geladen")
    except FileNotFoundError:
        print(f"⚠ logo_notext_{size}x{size}.png nicht gefunden")

if images_notext:
    images_notext[0].save(
        "favicon_notext.ico",
        format="ICO",
        sizes=[(img.width, img.height) for img in images_notext]
    )
    print("✓ favicon_notext.ico erstellt")
