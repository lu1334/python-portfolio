from PIL import Image, ImageDraw

def redondear_bordes(imagen_path, radio, salida_path):
    # Cargar la imagen
    imagen = Image.open(imagen_path).convert("RGBA")
    
    # Crear una máscara con bordes redondeados
    mascara = Image.new("L", imagen.size, 0)
    dibujar = ImageDraw.Draw(mascara)
    dibujar.rounded_rectangle(
        (0, 0, imagen.size[0], imagen.size[1]), 
        radius=radio, 
        fill=255
    )
    
    # Aplicar la máscara para redondear los bordes
    imagen_redondeada = Image.new("RGBA", imagen.size)
    imagen_redondeada.paste(imagen, mask=mascara)
    
    # Guardar la imagen con bordes redondeados
    imagen_redondeada.save(salida_path, format="PNG")
    print(f"Imagen guardada en: {salida_path}")

# Ejemplo de uso
redondear_bordes(
    imagen_path="/Users/sandyandrial/Documents/CURSO_CONQUERBOLCKS/HTML/ejercicios/MULTIMEDIA/imagenes/logo.png",
    radio=70,
    salida_path="/Users/sandyandrial/Documents/CURSO_CONQUERBOLCKS/HTML/ejercicios/MULTIMEDIA/imagenes/logo_redondo_3.png"
)