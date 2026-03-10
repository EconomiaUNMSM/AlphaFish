import os
import urllib.request
from PIL import Image, ImageDraw, ImageFont

def download_font(url, save_path):
    if not os.path.exists(save_path):
        print("Descargando fuente premium...")
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response, open(save_path, 'wb') as out_file:
            out_file.write(response.read())
    return save_path

def create_banner():
    # Rutas relativas
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logo_path = os.path.join(base_dir, "assets", "logo.png")
    output_path = os.path.join(base_dir, "assets", "banner.png")
    font_path = os.path.join(base_dir, "assets", "Montserrat-Black.ttf")
    
    if not os.path.exists(logo_path):
        print(f"Error: No se encuentra {logo_path}.")
        return

    # 1. Abrir y escalar la imagen del pez
    fish_img = Image.open(logo_path).convert("RGBA")
    target_height = 280  # Pez más grande e imponente
    aspect_ratio = fish_img.width / fish_img.height
    new_width = int(target_height * aspect_ratio)
    fish_img = fish_img.resize((new_width, target_height), Image.Resampling.LANCZOS)
    
    # 2. Descargar y cargar fuente Montserrat Black (moderna y muy gruesa)
    text = "ALPHAFISH"
    # URL directa del repositorio oficial de Google Fonts (ruta corregida)
    font_url = "https://github.com/google/fonts/raw/main/ofl/montserrat/static/Montserrat-Black.ttf"
    
    try:
        download_font(font_url, font_path)
        font = ImageFont.truetype(font_path, 170)
    except Exception as e:
        print(f"No se pudo descargar la fuente ({e}), usando fallback.")
        try:
            font = ImageFont.truetype("impact.ttf", 170)
        except:
            font = ImageFont.load_default()

    # 3. Calcular medidas
    temp_img = Image.new("RGBA", (1, 1))
    temp_draw = ImageDraw.Draw(temp_img)
    text_bbox = temp_draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    # 4. Crear lienzo (Fondo completamente transparente)
    padding_x = 40
    banner_width = new_width + padding_x + text_width + 80
    banner_height = max(target_height, text_height) + 100
    
    banner = Image.new("RGBA", (banner_width, banner_height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(banner)
    
    # Pegar el pez centrado verticalmente
    y_fish = (banner_height - target_height) // 2
    banner.paste(fish_img, (10, y_fish), mask=fish_img)
    
    # 5. Dibujar el texto ("ALPHAFISH")
    x_text = 10 + new_width + padding_x
    # Ajuste manual del eje Y para la fuente Montserrat
    y_text = (banner_height - text_height) // 2 - 60 
    
    # Efecto 3D Extruido Estilo "OpenClaw" (Sombra dura naranja)
    shadow_color = (255, 69, 0, 255) # Naranja fuego
    depth = 18 # Profundidad del 3D
    
    # Dibujar las capas de la sombra 3D
    for d in range(depth, 0, -1):
        draw.text((x_text + d, y_text + d), text, font=font, fill=shadow_color)
        
    # Texto principal Blanco con borde oscuro para que destaque
    outline_color = (20, 20, 20, 255)
    outline_width = 3
    for dx in [-outline_width, 0, outline_width]:
        for dy in [-outline_width, 0, outline_width]:
            if dx != 0 or dy != 0:
                draw.text((x_text + dx, y_text + dy), text, font=font, fill=outline_color)
    
    # Capa final: Texto en Blanco
    draw.text((x_text, y_text), text, font=font, fill=(255, 255, 255, 255))
    
    # 6. Guardar la imagen final
    banner.save(output_path, format="PNG")
    print(f"✅ Éxito: El banner HD ESTILIZADO se ha guardado en {output_path}")

if __name__ == "__main__":
    create_banner()
