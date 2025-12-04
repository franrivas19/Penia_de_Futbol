import os
from PIL import Image

def listar_imagenes(directorio):
    formatos_validos = ('.jpg', '.jpeg', '.png', '.bmp', '.gif')
    imagenes = [f for f in os.listdir(directorio) if f.lower().endswith(formatos_validos)]
    return imagenes

def redimensionar_imagen(imagen_path, ancho, alto):
    with Image.open(imagen_path) as img:
        """ if img.width >= ancho or img.height >= alto:
            print(f"Imagen {imagen_path} ya es menor o igual a las dimensiones especificadas.")
            return """
        img = img.resize((ancho, alto), Image.LANCZOS)
        img.save(imagen_path)



def redimensionar_imagenes(directorio, ancho, alto):
    imagenes = listar_imagenes(directorio)
    if not imagenes:
        print("No se encontraron imágenes en el directorio especificado.")
        return

    for imagen in imagenes:
        imagen_path = os.path.join(directorio, imagen)
        redimensionar_imagen(imagen_path, ancho, alto)
        print(f"Imagen {imagen} redimensionada a {ancho}x{alto} píxeles.")



def main():
    directorio = input("Introduce el directorio donde se encuentran las imágenes: ")
    ancho = int(input("Introduce el nuevo ancho: "))
    alto = int(input("Introduce el nuevo alto: "))

    imagenes = listar_imagenes(directorio)
    if not imagenes:
        print("No se encontraron imágenes en el directorio especificado.")
        return

    for imagen in imagenes:
        imagen_path = os.path.join(directorio, imagen)
        redimensionar_imagen(imagen_path, ancho, alto)
        print(f"Imagen {imagen} redimensionada a {ancho}x{alto} píxeles.")

if __name__ == "__main__":
    main()