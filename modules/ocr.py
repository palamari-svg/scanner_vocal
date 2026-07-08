import subprocess
import os

def image_vers_texte(image):
    if not os.path.exists(image):
        raise FileNotFoundError(image)

    sortie = "/tmp/ocr_resultat"

    subprocess.run([
        "tesseract",
        image,
        sortie,
        "-l",
        "fra",
        "--psm",
        "6"
    ], check=True)

    with open(sortie + ".txt", "r", encoding="utf-8") as f:
        return f.read()
