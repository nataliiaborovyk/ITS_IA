# pyright: reportAssignmentType=false, reportArgumentType=false

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score, confusion_matrix

# Dataset simile al promemoria Pandas, senza valori mancanti.
df: pd.DataFrame = pd.DataFrame({
    'Nome': ['Anna', 'Marco', 'Luca', 'Maria', 'Paolo'],
    'Eta': [25, 30, 35, 28, 40],
    'Sesso': ['F', 'M', 'M', 'F', 'M'],
    'Altezza': [165, 180, 175, 170, 185],
    'Peso': [60, 80, 75, 65, 85],
    'Citta': ['Roma', 'Milano', 'Roma', 'Roma', 'Milano']
})

# Secondo piccolo dataset: per i grafici che mostrano un andamento nel tempo.
vendite: pd.DataFrame = pd.DataFrame({
    'Ora': [8, 9, 10, 11, 12],
    'Fatturato': [200, 350, 600, 450, 500]
})

# MAPPA RAPIDA: QUALE GRAFICO SCELGO?
# Funzione                 X                        Y / altri dati
# plt.plot(x, y)           tempo / ordine           valore misurato
# plt.scatter(x, y)        una variabile            altra variabile
# plt.bar(x, height)       categorie                quantità per categoria
# plt.barh(y, width)       quantità                 categorie (asse Y)
# plt.hist(x, bins=...)    valori numerici grezzi    frequenze automatiche
# plt.pie(x, labels=...)   nessun asse X/Y           valori e nomi delle fette
# plt.boxplot(x)           gruppo (automatico)      distribuzione dei valori
# plt.imshow(matrice)      colonne della matrice    righe della matrice

# plot(x, y)	    Come cambia un valore nel tempo o in una sequenza?
# scatter(x, y)	    Esiste una relazione tra altezza e peso?
# bar(index, values) 	Quante persone abitano in ogni città?
# barh(index, values)	Quante persone abitano in ogni città? (barre orizzontali)
# hist(df['], bins=)	Come sono distribuite le età delle persone?
# pie(values, index, autopct)	    Quale percentuale di persone abita in ogni città?
# boxplot(df[])	    Come sono distribuiti i pesi? Ci sono possibili valori anomali?
# imshow()	Come posso rappresentare graficamente i valori di una matrice?

# Per plot, scatter e bar: le due sequenze devono avere la stessa lunghezza.

plt.plot([1, 2, 3], [10, 20, 15])  # punti (1,10), (2,20), (3,15) collegati


ore: pd.Series = vendite['Ora']
ricavi: pd.Series = vendite['Fatturato']
plt.plot(ore, ricavi, marker='o')  # marker mostra anche i punti (facoltativo)

plt.plot([0, 1], [0, 1], linestyle='--', label='Riferimento casuale')

plt.plot(vendite['Ora'], vendite['Fatturato'],
         color='blue', linestyle='-', linewidth=2, marker='o', label='Ricavi')

plt.xticks(rotation=45) # ruota le etichette sull'asse X.


plt.scatter(df['Altezza'], df['Peso'])


conteggi: pd.Series = df['Citta'].value_counts()
plt.bar(conteggi.index, conteggi.values)


plt.barh(conteggi.index, conteggi.values)


plt.hist(df['Eta'], bins=4, edgecolor='black')


plt.pie(
    conteggi.values,
    labels=conteggi.index,
    autopct='%1.1f%%'
)


plt.boxplot(df['Peso'])


media_peso: pd.DataFrame = df.groupby('Citta').agg({'Peso': 'mean'})
plt.bar(media_peso.index, media_peso['Peso'])



# 10. DUE LINEE - CONFRONTO REALE E PREVISTO (REGRESSIONE)

y_test: pd.Series = pd.Series([5, 8, 3, 10, 7], index=[15, 16, 17, 18, 19])
y_pred = np.array([4, 6, 5, 8, 7])
# X = indici delle osservazioni, Y = valori del target.
# Stesso asse X per entrambe le linee: confrontiamo le stesse osservazioni.
plt.figure(figsize=(8, 4))
plt.plot(y_test.index, y_test, label='Reale')
plt.plot(y_test.index, y_pred, label='Previsto')
plt.xlabel('Osservazioni')
plt.ylabel('Valore del target')
plt.title('Reale vs previsto')
plt.legend()  # mostra i nomi indicati in label


# 11. SCATTER REALE VS PREVISTO (REGRESSIONE)

plt.scatter(y_test, y_pred, label='Previsioni')

minimo = float(min(y_test.min(), y_pred.min()))
massimo = float(max(y_test.max(), y_pred.max()))
plt.plot([minimo, massimo], [minimo, massimo], linestyle='--', label='Ideale')


# 12. CURVA ROC - CLASSIFICAZIONE BINARIA
y_reale = []
probabilita =[]

fpr, tpr, soglie = roc_curve(y_reale, probabilita)
auc = roc_auc_score(y_reale, probabilita)

plt.plot(fpr, tpr, label=f'ROC - AUC={auc:.2f}')
plt.plot([0, 1], [0, 1], linestyle='--', label='Riferimento casuale')

soglia = 0.5
predizioni = (probabilita >= soglia).astype(int)
cm = confusion_matrix(y_reale, predizioni, labels=[0, 1])
tn, fp, fn, tp = cm.ravel()
fpr_punto = fp / (fp + tn)
tpr_punto = tp / (tp + fn)
plt.scatter(fpr_punto, tpr_punto, color='red', label=f'Soglia {soglia}')

# 14. DUE GRAFICI NELLA STESSA FIGURA - SUBPLOT
# subplot(numero_righe, numero_colonne, posizione) - posizione parte da 1.
conteggi: pd.Series = df['Citta'].value_counts()
plt.figure(figsize=(11, 4))

plt.subplot(1, 2, 1)  # 1 riga, 2 colonne, primo grafico
plt.plot(vendite['Ora'], vendite['Fatturato'])
plt.xlabel('Ora')
plt.ylabel('Fatturato')

plt.subplot(1, 2, 2)  # 1 riga, 2 colonne, secondo grafico
plt.pie(conteggi.values, labels=conteggi.index, autopct='%1.1f%%')

plt.tight_layout()  # sistema gli spazi tra i grafici





# 15. SALVARE UN GRAFICO E PARAMETRI GRAFICI FACOLTATIVI
plt.plot(vendite['Ora'], vendite['Fatturato'],
         color='blue', linestyle='-', linewidth=2, marker='o', label='Ricavi')

plt.xticks(rotation=45) # ruota le etichette sull'asse X.


# 16. CONSULTAZIONE OFFLINE - SENZA COPILOT
from inspect import signature
# Togli il commento dalla riga che ti interessa ed eseguila.
# dir(plt)                      # nomi disponibili nel modulo pyplot
# help(plt.scatter)             # documentazione completa
# help(plt.hist)
# help(plt.pie)
# print(signature(plt.scatter)) # parametri della funzione
# print(signature(plt.bar))
# In Jupyter puoi anche usare: plt.pie? (non in un normale file Python).
# Alcune funzioni, come plot(), hanno *args e **kwargs: help() è più utile.


