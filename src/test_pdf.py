from pypdf import PdfReader

# Ouvrir le PDF
reader = PdfReader("data/rgpd.pdf")

# Afficher le nombre de pages
print("Nombre de pages :", len(reader.pages))

# Afficher le début du texte de la page 5
print(reader.pages[4].extract_text()[:1000])