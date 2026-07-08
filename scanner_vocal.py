import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
from docx import Document
import subprocess

# ---------------- Fonctions ----------------

def lire_texte():
    texte = zone.get("1.0", tk.END).strip()

    if texte:
        subprocess.run([
            "espeak-ng",
            "-v",
            "fr-fr",
            texte
        ])

def ouvrir_txt():
    pass
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
from docx import Document
import subprocess

# ---------------- Fonctions ----------------

def lire_texte():
    texte = zone.get("1.0", tk.END).strip()

    if texte:
        subprocess.run([
            "espeak-ng",
            "-v",
            "fr-fr",
            texte
        ])

def ouvrir_txt():
    fichier = filedialog.askopenfilename(
        filetypes=[("Fichiers texte", "*.txt")]
    )

    if fichier:
        with open(fichier, "r", encoding="utf-8") as f:
            zone.delete("1.0", tk.END)
            zone.insert(tk.END, f.read())

def ouvrir_word():
    fichier = filedialog.askopenfilename(
        filetypes=[("Documents Word", "*.docx")]
    )

    if fichier:
        doc = Document(fichier)
        texte = "\n".join([p.text for p in doc.paragraphs])

        zone.delete("1.0", tk.END)
        zone.insert(tk.END, texte)

def enregistrer():
    fichier = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Texte", "*.txt"),
            ("Word", "*.docx")
        ]
    )

    if not fichier:
        return

    texte = zone.get("1.0", tk.END)

    if fichier.endswith(".docx"):
        doc = Document()
        doc.add_paragraph(texte)
        doc.save(fichier)
    else:
        with open(fichier, "w", encoding="utf-8") as f:
            f.write(texte)

    messagebox.showinfo("Information", "Document enregistré.")


# ---------------- Interface ----------------
fenetre = tk.Tk()
fenetre.title("Scanner Vocal")
fenetre.geometry("900x600")

barre = tk.Frame(fenetre)
barre.pack(fill="x", padx=5, pady=5)

tk.Button(
    barre,
    text="📂 Ouvrir Word",
    command=ouvrir_word
).pack(side="left", padx=5)

tk.Button(
    barre,
    text="📂 Ouvrir TXT",
    command=ouvrir_txt
).pack(side="left", padx=5)

tk.Button(
    barre,
    text="🔊 Lire",
    command=lire_texte
).pack(side="left", padx=5)

tk.Button(
    barre,
    text="💾 Enregistrer",
    command=enregistrer
).pack(side="left", padx=5)

zone = ScrolledText(fenetre, font=("Arial", 12))
zone.pack(fill="both", expand=True, padx=10, pady=10)

fenetre.mainloop()
