# Importiamo Selenium
from selenium import webdriver

# Importiamo By per cercare elementi HTML
from selenium.webdriver.common.by import By

# Importiamo requests per scaricare file
import requests


# =========================
# 1. Apriamo browser Chrome
# =========================

driver = webdriver.Chrome()


# ==========================================
# 2. Apriamo una pagina con link PDF pubblici
# ==========================================

driver.get("https://www.un.org/en/about-us/universal-declaration-of-human-rights")


# ==================================================
# 3. Troviamo tutti i link della pagina
# ==================================================

links = driver.find_elements(By.TAG_NAME, "a")


# ============================================
# 4. Cerchiamo un link che contiene ".pdf"
# ============================================

pdf_url = None

for link in links:

    href = link.get_attribute("href")

    # Controlliamo che sia un PDF
    if href and ".pdf" in href:

        pdf_url = href

        print("PDF trovato:")
        print(pdf_url)

        break


# ============================================
# 5. Scarichiamo il PDF con requests
# ============================================

if pdf_url:

    response = requests.get(pdf_url)

    if response.status_code == 200:

        with open("onu_document.pdf", "wb") as file:

            file.write(response.content)

        print("PDF scaricato correttamente!")

    else:

        print("Errore download:", response.status_code)

else:

    print("Nessun PDF trovato")


# =========================
# 6. Chiudiamo browser
# =========================

driver.quit()