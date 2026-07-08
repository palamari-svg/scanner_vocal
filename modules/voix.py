import subprocess

def lire_texte(texte):
    texte = texte.strip()

    if not texte:
        return

    moteurs = ["espeak-ng", "espeak"]

    for moteur in moteurs:
        try:
            subprocess.run(
                [moteur, "-v", "fr-fr", texte],
                check=True
            )
            return
        except FileNotFoundError:
            continue

    raise RuntimeError(
        "Aucun moteur vocal trouvé (espeak-ng ou espeak)."
    )
