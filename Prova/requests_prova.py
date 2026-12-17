# Importiamo requests: serve per scaricare contenuti dal web
import requests

# URL del PDF trovato dallo scraper
pdf_url = "https://esempio.it/documento.pdf"

# Facciamo una richiesta HTTP al server
response = requests.get(pdf_url)

# Controlliamo se il download è riuscito
if response.status_code == 200:
    # Apriamo un file locale in modalità scrittura binaria
    with open("documento.pdf", "wb") as file:
        # Scriviamo dentro il file il contenuto scaricato
        file.write(response.content)
else:
    # Se qualcosa non va, stampiamo errore
    print("Errore download:", response.status_code)