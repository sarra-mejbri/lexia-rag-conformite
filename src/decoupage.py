import re
from pypdf import PdfReader


def lire_pdf(chemin):
    """Lit toutes les pages d'un PDF et renvoie un seul grand texte."""
    reader = PdfReader(chemin)
    pages = [page.extract_text() for page in reader.pages]
    return "\n".join(pages)


def nettoyer(texte):
    """Supprime les en-têtes répétés en haut de chaque page (Journal officiel...)."""
    lignes_gardees = []
    for ligne in texte.split("\n"):
        if "Journal officiel" in ligne:
            continue  # on saute cette ligne
        lignes_gardees.append(ligne)
    return "\n".join(lignes_gardees)


def decouper_par_article(texte, source):
    """Découpe le texte à chaque ligne qui commence par 'Article X'."""
    # Cherche les lignes "Article premier", "Article 2", "Article 3"...
    motif = re.compile(r"^Article (premier|\d+)\s*$", re.MULTILINE)
    positions = list(motif.finditer(texte))

    articles = []
    for i, m in enumerate(positions):
        debut = m.start()
        # L'article s'arrête là où commence le suivant
        fin = positions[i + 1].start() if i + 1 < len(positions) else len(texte)
        numero = "1" if m.group(1) == "premier" else m.group(1)

        articles.append({
            "source": source,                    # ex : "RGPD"
            "article": numero,                   # ex : "6"
            "texte": texte[debut:fin].strip(),   # le contenu de l'article
        })
    return articles


# --- Test ---
if __name__ == "__main__":
    texte = nettoyer(lire_pdf("data/rgpd.pdf"))
    articles = decouper_par_article(texte, "RGPD")

    print("Nombre d'articles trouvés :", len(articles))
    print("-----")
    print(articles[5]["texte"][:800])   # affiche l'article 6