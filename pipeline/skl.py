import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer, load_diabetes
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder


from sklearn.linear_model import LinearRegression, LogisticRegression

from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

from sklearn.ensemble import (
    RandomForestClassifier, 
    RandomForestRegressor,
    GradientBoostingRegressor,
    GradientBoostingClassifier,
)

from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, fbeta_score,
    classification_report, confusion_matrix, ConfusionMatrixDisplay,
    roc_curve, roc_auc_score
)

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

logistica = LogisticRegression(max_iter=1000)
albero_c = DecisionTreeClassifier(max_depth=5, random_state=42)
foresta_c = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)


lineare = LinearRegression()
albero_r = DecisionTreeRegressor(max_depth=5, random_state=42)
foresta_r = RandomForestRegressor(n_estimators=100, max_depth=5, random_state=42)


# Imputazione, scaling e apprendimento delle categorie su tutto il dataset
# PRIMA dello split possono causare data leakage. 
# la versione corretta qui impara solo sul train.

# 4. CLASSIFICAZIONE: caricamento, EDA, split
df = pd. read_csv('')
print(df['target'].value_counts(normalize=True))

X = df.drop(columns=['target'])
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

numeriche: list[str] = X_train.select_dtypes(include='number').columns.tolist()
categoriche: list[str] = X_train.select_dtypes(include=['object', 'category', 'string']).columns.tolist()

# Numeriche: prima imputazione (NaN -> mediana), poi scaling.
imputer = SimpleImputer(strategy='median')
X_train_imp: np.ndarray = imputer.fit_transform(X_train[numeriche])
X_test_imp: np.ndarray = imputer.transform(X_test[numeriche])

scaler = StandardScaler()
X_train_scal: np.ndarray = scaler.fit_transform(X_train_imp)
X_test_scal: np.ndarray = scaler.transform(X_test_imp)

imputer_cat = SimpleImputer(strategy='most_frequent')
train_cat_imp: np.ndarray = imputer_cat.fit_transform(X_train[categoriche])
test_cat_imp: np.ndarray = imputer_cat.transform(X_test[categoriche])
encoder = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
X_train_encod: np.ndarray = encoder.fit_transform(train_cat_imp)
X_test_encod: np.ndarray = encoder.transform(test_cat_imp)
nomi_cat: np.ndarray = encoder.get_feature_names_out(categoriche)
# Passiamo categoriche perché l'imputer ha restituito un array senza nomi.
# Si assume che nessuna colonna sia interamente mancante nel train.

# Ricostruiamo DataFrame: dati, nomi delle colonne, indici originali.
train_num = pd.DataFrame(X_train_scal, columns=numeriche, index=X_train.index)
test_num = pd.DataFrame(X_test_scal, columns=numeriche, index=X_test.index)
train_cat = pd.DataFrame(X_train_encod, columns=nomi_cat, index=X_train.index)
test_cat = pd.DataFrame(X_test_encod, columns=nomi_cat, index=X_test.index)
X_train_final = pd.concat([train_num, train_cat], axis=1)
X_test_final = pd.concat([test_num, test_cat], axis=1)
# axis=1 aggiunge colonne; concat allinea per indice.
# Non unire anche X_train_imp: è già contenuto (trasformato) in X_train_scal.
# y_train e y_test restano invariati (target già 0/1).
print(X_train_final.shape, X_test_final.shape)

# 6. CLASSIFICAZIONE: addestramento e predizione
rf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
rf.fit(X_train_final, y_train)
rf_y_pred: np.ndarray = rf.predict(X_test_final)  # classi 0/1
rf_y_proba: np.ndarray = rf.predict_proba(X_test_final)[:, 1]  # probabilità classe 1
# predict_proba restituisce una matrice: righe=persone, colonne=classi.
# [:, 1] prende tutte le righe e la seconda colonna. Qui rf.classes_ = [0, 1].
# Controllare rf.classes_ se le etichette delle classi sono diverse.

# 7. CLASSIFICAZIONE: metriche principali (più alte = meglio)
# accuracy  = (TP+TN)/(TP+TN+FP+FN) : quota di previsioni corrette.
# precision = TP/(TP+FP) : dei positivi PREVISTI, quanti sono veri positivi?
# recall    = TP/(TP+FN) : dei positivi REALI, quanti sono riconosciuti? = TPR.
# F1        = equilibrio tra precision e recall.
# F2        = privilegia recall rispetto a precision.
# ROC-AUC   = capacità di distinguere le classi attraverso tutte le soglie.
# 1 è il valore ideale; AUC circa 0.5 = nessun potere discriminante.
# Non esiste un valore minimo universalmente buono: dipende dal problema.
# Accuracy può ingannare quando le classi sono sbilanciate.
acc: float = accuracy_score(y_test, rf_y_pred)
prec: float = precision_score(y_test, rf_y_pred, zero_division=0)
rec: float = recall_score(y_test, rf_y_pred, zero_division=0)
f1: float = f1_score(y_test, rf_y_pred, zero_division=0)
f2: float = fbeta_score(y_test, rf_y_pred, beta=2, zero_division=0)
auc_rf: float = roc_auc_score(y_test, rf_y_proba)  # probabilità, NON classi
print('Accuracy:', acc, 'Precision:', prec, 'Recall:', rec)
print('F1:', f1, 'F2:', f2, 'AUC:', auc_rf)
print(classification_report(y_test, rf_y_pred, zero_division=0))

# 8. CONFUSION MATRIX (matrice di confusione, non decision matrix)
cm: np.ndarray = confusion_matrix(y_test, rf_y_pred, labels=[0, 1])
print(cm)
# Righe = classi REALI; colonne = classi PREVISTE.
# [[TN, FP],
#  [FN, TP]]
# TN: negativo corretto; FP: falso positivo.
# FN: falso negativo; TP: positivo corretto.
tn, fp, fn, tp = cm.ravel()  # da matrice 2x2 ad array con quattro elementi
ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=[0, 1]).plot()
plt.title('Confusion Matrix - Random Forest')
plt.show()

# 9. CAMBIARE SOGLIA (nessun nuovo fit!)
soglia: float = 0.4
pred_soglia: np.ndarray = (rf_y_proba >= soglia).astype(int)
cm_soglia: np.ndarray = confusion_matrix(y_test, pred_soglia, labels=[0, 1])
print(cm_soglia)
print('F1:', f1_score(y_test, pred_soglia, zero_division=0))
print('F2:', fbeta_score(y_test, pred_soglia, beta=2, zero_division=0))
ConfusionMatrixDisplay(cm_soglia).plot()
plt.title(f'Matrice di confusione - soglia {soglia}')
plt.show()
# Abbassare soglia: più positivi previsti; recall e FPR non diminuiscono.
# Alzare soglia: meno positivi previsti; precision tende ad aumentare, non sempre.
# F1/F2: confrontare valori e scegliere il più alto della metrica desiderata.
# Se la soglia è assegnata dal docente, si può valutarla sul test.
# Se dobbiamo CERCARE la soglia migliore, usare dati di validazione, non il test.

# 10. ROC, AUC E PUNTO DI UNA SOGLIA
fpr_rf, tpr_rf, soglie_rf = roc_curve(y_test, rf_y_proba, drop_intermediate=False)
# Tutti e tre sono np.ndarray. Stesso indice = stesso punto e stessa soglia.
# X = FPR = FP/(FP+TN) : falsi positivi tra i negativi reali (basso = meglio).
# Y = TPR = TP/(TP+FN) : recall (alto = meglio).
# AUC è l'area sotto tutta la curva; non cambia modificando una singola soglia.
auc_rf = roc_auc_score(y_test, rf_y_proba)
# Punto relativo alla soglia 0.4: recuperiamo le coordinate dalla matrice.
tn, fp, fn, tp = cm_soglia.ravel()
fpr_punto: float = float(fp / (fp + tn))
tpr_punto: float = float(tp / (tp + fn))
plt.figure(figsize=(7, 5))
plt.plot(fpr_rf, tpr_rf, label=f'Random Forest (AUC={auc_rf:.3f})')
plt.plot([0, 1], [0, 1], '--', label='Riferimento casuale')
plt.scatter(fpr_punto, tpr_punto, color='red', label=f'Soglia={soglia}')
plt.xlabel('FPR')
plt.ylabel('TPR (Recall)')
plt.title('Curva ROC')
plt.legend()
plt.grid()
plt.show()
# Il punto ideale è (0,1). Un possibile criterio: massimizzare TPR-FPR
# (indice di Youden), su dati di validazione. Non è l'unico criterio.

# 11. CONFRONTARE DUE CLASSIFICATORI
lr = LogisticRegression(max_iter=1000)
lr.fit(X_train_final, y_train)
lr_pred: np.ndarray = lr.predict(X_test_final)
lr_proba: np.ndarray = lr.predict_proba(X_test_final)[:, 1]
fpr_lr, tpr_lr, soglie_lr = roc_curve(y_test, lr_proba)
auc_lr: float = roc_auc_score(y_test, lr_proba)
risultati_c = pd.DataFrame({
    'Modello': ['Random Forest', 'Logistic Regression'],
    'Accuracy': [accuracy_score(y_test, rf_y_pred), accuracy_score(y_test, lr_pred)],
    'F1': [f1_score(y_test, rf_y_pred), f1_score(y_test, lr_pred)],
    'AUC': [auc_rf, auc_lr]
})
print(risultati_c)
plt.figure(figsize=(7, 5))
plt.plot(fpr_rf, tpr_rf, label=f'RF AUC={auc_rf:.3f}')
plt.plot(fpr_lr, tpr_lr, label=f'LR AUC={auc_lr:.3f}')
plt.plot([0, 1], [0, 1], '--')
plt.xlabel('FPR')
plt.ylabel('TPR')
plt.title('Confronto ROC')
plt.legend()
plt.show()
# Confronto didattico sul test. Per scegliere il modello/parametri in un progetto
# usare validazione o cross-validation, e tenere il test per la verifica finale.

# 12. OVERFITTING: confronto train/test
print('RF Accuracy train:', rf.score(X_train_final, y_train))
print('RF Accuracy test:', rf.score(X_test_final, y_test))
# score() per questi classificatori = Accuracy.
# Train molto alto, test molto più basso -> possibile overfitting.
# Entrambi bassi -> possibile underfitting (controllare anche baseline e dati).
# Entrambi buoni e simili -> buon segnale di generalizzazione.
# Non esiste una differenza fissa che dimostri overfitting.

# 13. REGRESSIONE: dataset, EDA e split (tutte feature numeriche)
dati_r = load_diabetes(as_frame=True)
df_r = dati_r.frame.copy()
print(df_r.head())
print(df_r.isna().sum())
X_r = df_r.drop(columns=['target'])
y_r = df_r['target']
X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(
    X_r, y_r, test_size=0.2, random_state=42
)
# Non usiamo stratify=y perché il target è continuo.
# In questo dataset non ci sono NaN né categorie. Mostriamo comunque l'imputer.
imputer_r = SimpleImputer(strategy='median')
train_r_imp: np.ndarray = imputer_r.fit_transform(X_train_r)
test_r_imp: np.ndarray = imputer_r.transform(X_test_r)
X_train_r_final = pd.DataFrame(train_r_imp, columns=X_train_r.columns, index=X_train_r.index)
X_test_r_final = pd.DataFrame(test_r_imp, columns=X_test_r.columns, index=X_test_r.index)
# Nessuno scaling necessario per LinearRegression e RandomForestRegressor.

# 14. REGRESSIONE: addestramento, predizione e metriche
reg = LinearRegression()
reg.fit(X_train_r_final, y_train_r)
y_pred_r: np.ndarray = reg.predict(X_test_r_final)
# MAE = media errori assoluti; unità originale del target; più basso = meglio.
# MSE = media errori al quadrato; penalizza errori grandi; più basso = meglio.
# RMSE = radice MSE; unità originale; più basso = meglio.
# R2 = miglioramento rispetto a previsione costante basata sulla media reale.
# R2=1 perfetto; R2=0 come riferimento; R2<0 peggio del riferimento.
# R2 NON è percentuale di predizioni corrette.
mae: float = mean_absolute_error(y_test_r, y_pred_r)
mse: float = mean_squared_error(y_test_r, y_pred_r)
rmse: float = float(np.sqrt(mse))
r2: float = r2_score(y_test_r, y_pred_r)
print('MAE:', mae, 'MSE:', mse, 'RMSE:', rmse, 'R2:', r2)
# Per regressione NON si usa ROC, AUC ROC o confusion_matrix sui valori continui.
# score() per LinearRegression e RandomForestRegressor = R2, NON Accuracy.
print('R2 train:', reg.score(X_train_r_final, y_train_r))
print('R2 test:', reg.score(X_test_r_final, y_test_r))

# 15. REGRESSIONE: grafico reale vs previsto (scatter)
# X = valori reali (y_test_r). Y = valori previsti (y_pred_r).
# Ogni punto = una osservazione. Più vicino alla diagonale y=x, minore errore.
plt.figure(figsize=(7, 5))
plt.scatter(y_test_r, y_pred_r, label='Previsioni')
minimo: float = min(float(y_test_r.min()), float(y_pred_r.min()))
massimo: float = max(float(y_test_r.max()), float(y_pred_r.max()))
# Due punti: (minimo,minimo) e (massimo,massimo). Li colleghiamo.
plt.plot([minimo, massimo], [minimo, massimo], '--', label='Previsione ideale')
plt.xlabel('Valori reali')
plt.ylabel('Valori previsti')
plt.title('Regressione: reale vs previsto')
plt.legend()
plt.show()

# 16. REGRESSIONE: grafico a linee (utile soprattutto per dati temporali)
# X = posizione della osservazione nel test; Y = valore reale/previsto.
# Qui lo split è casuale: le linee NON rappresentano un andamento temporale.
# Per dati temporali ordinare per data e utilizzare split shuffle=False.
posizioni: np.ndarray = np.arange(len(y_test_r))
plt.figure(figsize=(9, 4))
plt.plot(posizioni, y_test_r, label='Reale')
plt.plot(posizioni, y_pred_r, label='Previsto')
plt.xlabel('Posizione nel test')
plt.ylabel('Valore target')
plt.legend()
plt.show()

# 17. REGRESSIONE: confronto tra modelli
rf_r = RandomForestRegressor(n_estimators=100, max_depth=5, random_state=42)
rf_r.fit(X_train_r_final, y_train_r)
rf_pred_r: np.ndarray = rf_r.predict(X_test_r_final)
risultati_r = pd.DataFrame({
    'Modello': ['LinearRegression', 'RandomForestRegressor'],
    'MAE': [mae, mean_absolute_error(y_test_r, rf_pred_r)],
    'RMSE': [rmse, np.sqrt(mean_squared_error(y_test_r, rf_pred_r))],
    'R2': [r2, r2_score(y_test_r, rf_pred_r)]
})
print(risultati_r)
# MAE/RMSE: scegliere valori inferiori; R2: superiore.
# Confrontare modelli sugli stessi dati e con le stesse metriche.

# 18. RIFERIMENTO RAPIDO: CROSS-VALIDATION E HELP OFFLINE
# Cross-validation: ripete addestramento e valutazione su diversi fold del train.
# cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
# Restituisce ndarray di 5 punteggi; scores.mean() = media.
# Se il preprocessing apprende dai dati, va ripetuto DENTRO ciascun fold.
# Non usare direttamente X_train_final già trasformato per una CV rigorosa.
# Non serve GridSearchCV per un semplice confronto train/test.
# GridSearchCV ricerca iperparametri; cross-validation è la tecnica di valutazione.
# Consultazione offline (togliere il commento per eseguire):
# help(RandomForestClassifier)
# help(rf.fit)
# help(roc_curve)
# dir(rf)
# rf.get_params()
# from inspect import signature
# print(signature(RandomForestClassifier))
# print(signature(confusion_matrix))
# Salvataggio grafici: plt.savefig('grafico.png', dpi=150, bbox_inches='tight')
# chiamare savefig PRIMA di plt.show().
