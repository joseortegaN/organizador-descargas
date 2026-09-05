import os
import shutil
from pathlib import Path

# Carpeta que se va a organizar
DESCARGAS = Path.home() / "Downloads"

# Categorías: nombre de carpeta → extensiones que le corresponden
CATEGORIAS = {
    "Imágenes":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Vídeos":      [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Música":      [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Documentos":  [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"],
    "Código":      [".py", ".js", ".html", ".css", ".json", ".ts", ".java", ".c", ".cpp"],
    "Archivos":    [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Otros":       [],  # aquí van los que no encajan en ninguna categoría
}

def obtener_categoria(extension):
    for categoria, extensiones in CATEGORIAS.items():
        if extension.lower() in extensiones:
            return categoria
    return "Otros"

def organizar():
    archivos_movidos = 0

    for archivo in DESCARGAS.iterdir():
        # Saltar carpetas y archivos ocultos
        if archivo.is_dir() or archivo.name.startswith("."):
            continue

        categoria = obtener_categoria(archivo.suffix)
        destino = DESCARGAS / categoria

        # Crear la carpeta si no existe
        destino.mkdir(exist_ok=True)

        # Mover el archivo
        shutil.move(str(archivo), str(destino / archivo.name))
        print(f"  {archivo.name}  →  {categoria}/")
        archivos_movidos += 1

    print(f"\n✓ {archivos_movidos} archivos organizados.")

if __name__ == "__main__":
    print("Organizando Descargas...\n")
    organizar()