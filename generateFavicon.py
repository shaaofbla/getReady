"""
Generate favicon for Lernatlas
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_favicon():
    """Create a simple favicon with 'LA' for Lernatlas"""
    
    # Größen für verschiedene Formate
    sizes = [16, 32, 48, 64, 128, 256]
    
    # Farben
    primary_color = (249, 65, 68)  # Rot aus dem Theme
    background_color = (46, 45, 45)  # Grau aus dem Theme
    text_color = (255, 255, 255)  # Weiß
    
    # Erstelle für verschiedene Größen
    for size in sizes:
        # Neue Bildgröße
        img = Image.new('RGB', (size, size), background_color)
        draw = ImageDraw.Draw(img)
        
        # Hintergrund-Kreis (gefüllt)
        margin = int(size * 0.1)
        draw.ellipse(
            [margin, margin, size - margin, size - margin],
            fill=primary_color,
            outline=primary_color
        )
        
        # Text "LA"
        try:
            # Versuche, eine größere Schrift zu verwenden
            font_size = int(size * 0.5)
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
        except:
            # Fallback auf Standard-Schrift
            font = ImageFont.load_default()
        
        # Text zentrieren
        text = "LA"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        text_x = (size - text_width) // 2
        text_y = (size - text_height) // 2
        
        draw.text((text_x, text_y), text, fill=text_color, font=font)
        
        # Speichere temporär
        temp_path = f'/tmp/favicon_{size}.png'
        img.save(temp_path, 'PNG')
        print(f"✓ Generated {size}x{size} favicon")
    
    # Konvertiere zu .ico (mit 32x32 und 16x16 Größen)
    favicon_16 = Image.open('/tmp/favicon_16.png')
    favicon_32 = Image.open('/tmp/favicon_32.png')
    favicon_64 = Image.open('/tmp/favicon_64.png')
    
    # Speichere als .ico
    os.makedirs('assets', exist_ok=True)
    favicon_64.save(
        'assets/favicon.ico',
        format='ICO',
        sizes=[(16, 16), (32, 32), (64, 64)]
    )
    print("✓ Favicon saved to assets/favicon.ico")
    
    # Speichere auch als PNG für moderne Browser
    favicon_32.save('assets/favicon.png', 'PNG')
    print("✓ Favicon PNG saved to assets/favicon.png")
    
    # Cleanup
    for size in sizes:
        try:
            os.remove(f'/tmp/favicon_{size}.png')
        except:
            pass

if __name__ == '__main__':
    print("🎨 Generiere Favicon für Lernatlas...\n")
    create_favicon()
    print("\n✅ Favicon generiert!")
    print("   Browser sollte das neue Logo automatisch laden.")
