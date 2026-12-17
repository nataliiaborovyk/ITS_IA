# Importiamo webdriver: serve per controllare il browser
from selenium import webdriver

# Importiamo By: serve per cercare elementi nella pagina
from selenium.webdriver.common.by import By

# Creiamo un browser controllato da Python
driver = webdriver.Chrome()

# Apriamo una pagina web
# driver.get("https://esempio.it/amministrazione-trasparente")
driver.get("https://google.com")

# # Troviamo tutte le righe della tabella
# righe = driver.find_elements(By.CSS_SELECTOR, "table tr")

# # Cicliamo ogni riga trovata
# for riga in righe:
#     # Prendiamo tutto il testo della riga
#     testo_riga = riga.text

#     # Stampiamo il testo per controllare cosa abbiamo trovato
#     print(testo_riga)

print(driver.title)

# Chiudiamo il browser
driver.quit()