import pandas as pd
import numpy as np

df: pd.DataFrame = pd.DataFrame({
    'Nome': ['Anna', 'Marco', 'Luca', 'Maria', 'Paolo'],
    'Eta': [25, 30, 35, np.nan, 40],
    'Sesso': ['F', 'M', 'M', 'F', 'M'],
    'Altezza': [165, 180, 175, 170, 185],
    'Peso': [60, 80, 75, 65, np.nan],
    'Citta': ['Roma', 'Milano', 'Roma', 'Roma', 'Milano'],
    'Data': ['2026-01-01 10:15', '2026-01-02 11:30',
             '2026-01-03 12:00', '2026-01-04 09:00', '2026-01-05 10:00']
})


# 2. CARICAMENTO E SALVATAGGIO

df = pd.read_csv('dati.csv')                      # Carica CSV
df = pd.read_excel('dati.xlsx')                   # Carica Excel
df.to_csv('dati.csv', index=False)                # Salva CSV senza indice
df.to_excel('dati.xlsx', index=False)             # Salva Excel


# 3. EDA - ESPLORAZIONE DEI DATI

df.head(5)                                        # Prime 5 righe
df.tail(5)                                        # Ultime 5 righe
df.shape                                          # (numero righe, numero colonne)
df.info()                                         # Informazioni generali (stampa)
df.describe()                                     # Statistiche descrittive
df.dtypes                                         # Tipi delle colonne
df.columns                                        # Nomi delle colonne (pd.Index)
df.index                                          # Indici delle righe (pd.Index)
df.values                                         # Valori come ndarray
len(df)                                           # Numero di righe
type(df)                                          # Tipo dell'oggetto
df['Sesso'].unique()                              # Valori distinti: F, M
df['Sesso'].nunique()                             # Numero di valori distinti: 2
df['Sesso'].value_counts()                        # Frequenze: M=3, F=2
df['Sesso'].value_counts(normalize=True)          # Proporzioni: M=0.6, F=0.4


# 4. SELEZIONE DI RIGHE E COLONNE

df['Eta']                                         # Series
df[['Eta']]                                       # DataFrame con una colonna
df[['Eta', 'Peso']]                               # DataFrame con due colonne
df.iloc[0]                                        # Prima riga per posizione
df.iloc[0:3]                                      # Prime tre righe
df.iloc[:, 0:2]                                   # Prime due colonne
df.loc[2]                                         # Riga con etichetta 2
df.loc[2, 'Eta']                                  # Valore della cella
df.loc[:, ['Eta', 'Peso']]                        # Seleziona colonne
# iloc = posizioni; loc = etichette


# 5. FILTERING - FILTRAGGIO

df[df['Eta'] > 30]                                # Eta maggiore di 30
df[df['Sesso'] == 'F']                            # Solo donne
df[df['Citta'] != 'Roma']                         # Esclude Roma
df[df['Eta'].between(20, 40)]                    # Eta tra 20 e 40 inclusi
df[df['Citta'].isin(['Roma', 'Milano'])]          # Mantiene le citta indicate
df[~df['Citta'].isin(['Roma', 'Milano'])]         # Esclude le citta indicate

# AND (&): entrambe le condizioni
filtro_and: pd.DataFrame = df[(df['Eta'] > 25) & (df['Sesso'] == 'F')]
# OR (|): almeno una condizione
filtro_or: pd.DataFrame = df[(df['Eta'] > 25) | (df['Sesso'] == 'F')]
# ~ = NOT; == uguale; != diverso


# 6. CLEANING - VALORI MANCANTI

df.isna()                                         # True dove manca un valore
df.isna().sum()                                   # Mancanti per colonna
df.isna().sum().sum()                             # Totale mancanti
df['Eta'].isna().sum()                            # Mancanti in Eta
df[df['Eta'].isna()]                              # Righe con Eta mancante
df.dropna()                                       # Elimina righe con mancanti
df.dropna(subset=['Eta'])                         # Controlla soltanto Eta
df.dropna(axis=1)                                 # Elimina colonne con mancanti
df['Eta'].fillna(0)                               # Sostituisce mancanti con zero

# Imputazione: lavoriamo su una copia per conservare df originale.
df_n: pd.DataFrame = df.copy()
df_n['Eta'] = df_n['Eta'].fillna(df_n['Eta'].mean())        # Media
df_n['Peso'] = df_n['Peso'].fillna(df_n['Peso'].median())   # Mediana
df_n['Citta'] = df_n['Citta'].fillna(df_n['Citta'].mode().iloc[0])  # Moda


# 7. CLEANING - DUPLICATI

df.duplicated()                                   # Series di booleani
df.duplicated().sum()                             # Numero di duplicati
df[df.duplicated()]                               # Righe duplicate
df.drop_duplicates()                              # Elimina righe duplicate
df.drop_duplicates(subset=['Nome'])               # Duplicati rispetto a Nome


# 8. ELIMINAZIONE, MODIFICA E CREAZIONE DELLE COLONNE

df.drop(columns=['Nome'])                        # Elimina Nome
df.drop(columns=['Nome', 'Citta'])                # Elimina piu colonne
df.drop(index=[0, 2])                             # Elimina righe con indici 0 e 2
df.rename(columns={'Eta': 'Age'})                 # Rinomina colonna
df['Eta'].astype(float)                           # Converte il tipo
df['Sesso'].replace({'F': 0, 'M': 1})            # Sostituisce valori indicati
df['Sesso'].map({'F': 0, 'M': 1})                # Associa valori (non presenti: NaN)

# Modifiche effettive su una copia
df_n = df.copy()
df_n = df_n.drop(columns=['Nome'])
df_n['Altezza_m'] = df_n['Altezza'] / 100
df_n['BMI'] = df_n['Peso'] / df_n['Altezza_m'] ** 2
df_n['Over30'] = (df_n['Eta'] > 30).astype(int)  # 1 se >30, altrimenti 0 (anche NaN)
df_n['Sesso'] = df_n['Sesso'].map({'F': 0, 'M': 1})


# 9. ORDINAMENTO E INDICI

df.sort_values(by='Eta')                         # Crescente
df.sort_values(by='Eta', ascending=False)        # Decrescente
df.sort_values(by=['Sesso', 'Eta'])              # Ordina per piu colonne
df.sort_index()                                  # Ordina per indice
df.reset_index(drop=True)                        # Nuovi indici da zero
df.reset_index()                                 # Vecchio indice diventa colonna
df.set_index('Nome')                             # Nome diventa indice

# Le tre persone piu alte
df_n = df.sort_values(by='Altezza', ascending=False)
top_3: pd.DataFrame = df_n.head(3)
# head() restituisce un DataFrame, non stampa direttamente.


# 10. STATISTICHE E AGGREGAZIONI

df['Eta'].mean()                                  # Media
df['Eta'].median()                                # Mediana
df['Eta'].mode()                                  # Moda (Series)
df['Eta'].min()                                   # Minimo
df['Eta'].max()                                   # Massimo
df['Eta'].sum()                                   # Somma
df['Eta'].count()                                 # Numero di valori non mancanti
df['Eta'].nunique()                               # Numero di valori distinti
df['Eta'].std()                                   # Deviazione standard
df['Eta'].var()                                   # Varianza
df['Eta'].quantile(0.25)                          # Primo quartile
df['Eta'].idxmax()                                # Indice del massimo
df['Eta'].idxmin()                                # Indice del minimo
df['Eta'].corr(df['Peso'])                        # Correlazione

# Differenza tra count, unique, nunique, value_counts
# Sesso contiene: F, M, M, F, M
df['Sesso'].count()                               # 5 (numero)
df['Sesso'].unique()                              # F, M (array in questo esempio)
df['Sesso'].nunique()                             # 2 (numero)
df['Sesso'].value_counts()                        # M:3, F:2 (Series)
df['Sesso'].value_counts().max()                  # 3 (numero)
df['Sesso'].value_counts().idxmax()               # M (stringa)


# 11. GROUPBY E AGG - RAGGRUPPAMENTO

# Eta media per sesso
eta_media: pd.DataFrame = df.groupby('Sesso').agg({'Eta': 'mean'})

# Piu aggregazioni
df_n = df.groupby('Sesso').agg({
    'Eta': 'mean',
    'Peso': 'max',
    'Altezza': 'min'
})

# Raggruppamento per piu colonne
df_n = df.groupby(['Sesso', 'Citta']).agg({
    'Eta': 'mean',
    'Peso': 'sum'
})


# Di default la colonna di raggruppamento diventa indice.
# as_index=False mantiene Sesso come colonna normale.
df_n = df.groupby('Sesso', as_index=False).agg({'Eta': 'mean'})


# 12. DATA INTEGRATION - MERGE E CONCAT

# Due DataFrame di esempio con una chiave comune
df1: pd.DataFrame = pd.DataFrame({'CustomerID': [1, 2], 'Nome': ['Anna', 'Marco']})
df2: pd.DataFrame = pd.DataFrame({'CustomerID': [1, 2], 'Citta': ['Roma', 'Milano']})

df_final: pd.DataFrame = df1.merge(df2, on='CustomerID', how='inner')
# how='inner' -> INNER JOIN
# how='left'  -> LEFT JOIN
# how='right' -> RIGHT JOIN
# how='outer' -> FULL OUTER JOIN

# Se le colonne comuni hanno nomi differenti
df1_id = df1.rename(columns={'CustomerID': 'ID'})
df_final = df1_id.merge(df2, left_on='ID', right_on='CustomerID', how='inner')

# concat verticale: aggiunge righe
df_final = pd.concat([df.iloc[:2], df.iloc[2:]], axis=0)
# concat orizzontale: aggiunge colonne associando gli indici
df_final = pd.concat([df[['Nome', 'Eta']], df[['Peso']]], axis=1)


# 13. STRINGHE

df['Nome'].str.lower()                            # Minuscolo
df['Nome'].str.upper()                            # Maiuscolo
df['Nome'].str.title()                            # Iniziali maiuscole
df['Nome'].str.strip()                            # Elimina spazi iniziali e finali
df['Nome'].str.len()                              # Lunghezza
df['Nome'].str.contains('Anna')                   # Contiene Anna?
df['Nome'].str.startswith('A')                    # Inizia con A?
df['Nome'].str.replace('a', 'o', regex=False)     # Sostituisce caratteri


# 14. DATE

df_n = df.copy()
df_n['Data'] = pd.to_datetime(df_n['Data'], errors='coerce')
# errors='coerce': date non valide diventano NaT (valore temporale mancante)
df_n['Data'].dt.year                             # Anno
df_n['Data'].dt.month                            # Mese
df_n['Data'].dt.day                              # Giorno del mese
df_n['Data'].dt.hour                             # Ora
df_n['Data'].dt.minute                           # Minuti
df_n['Data'].dt.dayofweek                        # Giorno settimana (0 = lunedi)
df_n['Data'].diff()                              # Differenza tra date consecutive


# 15. PREPROCESSING CON PANDAS

df.select_dtypes(include='number')               # Colonne numeriche
df.select_dtypes(include=['object', 'category', 'string'])  # Testuali/categoriche
df.columns.tolist()                               # Nomi delle colonne come lista
df.to_numpy()                                     # DataFrame -> ndarray
df.copy()                                         # Copia del DataFrame

# Separazione feature e target (esempio)
X: pd.DataFrame = df.drop(columns=['Peso'])
y: pd.Series = df['Peso']

# Conversione ndarray -> DataFrame

dati: np.ndarray = df[['Eta', 'Altezza']].to_numpy()
nomi_colonne: list[str] = ['Eta', 'Altezza']
indici: pd.Index = df.index
df_n = pd.DataFrame(dati, columns=nomi_colonne, index=indici)

# One-Hot Encoding
df_n = pd.get_dummies(df, columns=['Sesso'], dtype=int)
# Nel ML: apprendere le statistiche solo sul Training Set.
# Se si usa get_dummies separatamente, allineare le colonne del test al train.


# 16. REGOLE FONDAMENTALI

# TIPI DI DATO
# df                         -> pd.DataFrame
# df['Eta']                  -> pd.Series
# df[['Eta']]                -> pd.DataFrame
# df.index                  -> pd.Index
# df.columns                -> pd.Index
# df.to_numpy()             -> np.ndarray
# df.shape                  -> tuple
# df['Eta'] > 30             -> pd.Series di booleani
# df['Sesso'].value_counts() -> pd.Series
# df.groupby('Sesso').agg({'Eta': 'mean'}) -> pd.DataFrame

# ATTRIBUTI (senza parentesi): shape, columns, index, dtypes, values
# METODI (con parentesi): head(), info(), describe(), dropna(), sort_values()

# AXIS
# axis=0: aggregazione per colonna; concat aggiunge righe.
# axis=1: aggregazione per riga; concat aggiunge colonne.

# MODIFICA DEL DATAFRAME
df.dropna()                 # Restituisce il risultato senza modificare df
df_n = df.dropna()          # Salva il risultato in un altro DataFrame
# df = df.dropna()          # Sostituisce il DataFrame nella variabile df

# CONSULTAZIONE OFFLINE (togliere # per eseguire)
from inspect import signature
# dir(df)                   # Metodi e attributi disponibili
# help(df.sort_values)      # Documentazione del metodo
# print(type(df))           # Tipo dell'oggetto
# print(signature(df.sort_values))  # Parametri del metodo

# Nota: in un file .py, usare print() per visualizzare i risultati.
# In Jupyter, l'ultima espressione di una cella viene mostrata automaticamente.
