# Importiamo Selenium:
# serve per controllare automaticamente un browser reale
from selenium import webdriver

# Importiamo By:
# serve per cercare elementi HTML nella pagina
from selenium.webdriver.common.by import By

# Importiamo requests:
# serve per fare richieste HTTP e scaricare file
import requests


# ======================================================
# 1. Apriamo un browser Chrome controllato da Python
# ======================================================

driver = webdriver.Chrome()


# ======================================================
# 2. Apriamo la pagina web desiderata
# ======================================================

driver.get("https://www.un.org/en/about-us/universal-declaration-of-human-rights")


# ======================================================
# 3. Cerchiamo tutti i tag HTML <a>
# ======================================================
#
# <a> rappresenta un link HTML.
# Quindi qui stiamo raccogliendo tutti i link presenti nella pagina.
#

links = driver.find_elements(By.TAG_NAME, "a")


# ======================================================
# 4. Variabile che conterrà URL del PDF trovato
# ======================================================

pdf_url = None


# ======================================================
# 5. Cicliamo tutti i link trovati nella pagina
# ======================================================

for link in links:

    # ==================================================
    # Estraiamo il valore dell'attributo "href"
    # ==================================================
    #
    # href contiene l'URL reale del link.
    #
    # Esempio:
    # <a href="https://sito.it/file.pdf">
    #

    href = link.get_attribute("href")


    # ==================================================
    # Controlliamo se il link esiste
    # e contiene ".pdf"
    # ==================================================

    if href and ".pdf" in href:

        # Salviamo URL del PDF trovato
        pdf_url = href

        # Stampiamo URL per controllo
        print("PDF trovato:")
        print(pdf_url)

        # Usciamo dal ciclo appena troviamo il primo PDF
        break


# ======================================================
# 6. Se abbiamo trovato un PDF, proviamo a scaricarlo
# ======================================================

if pdf_url:

    # ==================================================
    # Creiamo intestazioni HTTP (headers)
    # ==================================================
    #
    # User-Agent serve per far sembrare requests
    # un browser reale e non un bot automatico.
    #

    headers = {
        "User-Agent": "Mozilla/5.0"
    }


    # ==================================================
    # Facciamo richiesta HTTP per scaricare PDF
    # ==================================================

    response = requests.get(pdf_url, headers=headers)


    # ==================================================
    # Stampiamo status code della risposta HTTP
    # ==================================================
    #
    # 200 = successo
    # 403 = accesso vietato
    # 404 = file non trovato
    #

    print("Status code:", response.status_code)


    # ==================================================
    # Se download è riuscito
    # ======================================================

    if response.status_code == 200:

        # ==============================================
        # Apriamo un file locale in modalità binaria
        # ==============================================
        #
        # "wb" significa:
        # w = write (scrittura)
        # b = binary (file binario)
        #
        # I PDF devono essere salvati in modalità binaria.
        #

        with open("onu_document.pdf", "wb") as file:

            # ==========================================
            # Scriviamo contenuto scaricato nel file
            # ==========================================

            file.write(response.content)


        # Conferma finale
        print("PDF scaricato correttamente!")


    # ==================================================
    # Se il server restituisce errore
    # ==================================================

    else:

        print("Errore download:", response.status_code)


# ======================================================
# 7. Caso in cui nessun PDF è stato trovato
# ======================================================

else:

    print("Nessun PDF trovato")


# ======================================================
# 8. Chiudiamo il browser Chrome
# ======================================================

driver.quit()