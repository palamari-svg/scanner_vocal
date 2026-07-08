from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def enregistrer_pdf(nom_fichier, texte):
    doc = SimpleDocTemplate(nom_fichier, pagesize=A4)
    styles = getSampleStyleSheet()

    contenu = []

    for ligne in texte.split("\n"):
        contenu.append(Paragraph(ligne, styles["Normal"]))

    doc.build(contenu)
