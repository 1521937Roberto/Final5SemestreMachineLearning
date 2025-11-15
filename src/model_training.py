# src/model_training.py
import pandas as pd
import joblib
from xgboost import XGBClassifier
from sklearn.model_selection import cross_val_score

# Cargar datos procesados
df = pd.read_csv('data/processed/tramites_procesados.csv')

# Features
X = df[['documentos_faltantes', 'hora_ingreso', 'tiempo_esperado_min',
        'tipo_tramite_cod', 'dia_semana_cod', 'urgencia_ciudadano', 'historial_retrasos']]
y = df['es_critico']

# Entrenar
modelo = XGBClassifier(random_state=42, eval_metric='logloss')
modelo.fit(X, y)

# Validación cruzada
scores = cross_val_score(modelo, X, y, cv=5)
print(f"Validación cruzada: {scores.mean():.3f}")

# GUARDAR MODELO
joblib.dump(modelo, 'models/modelo_mejorado.pkl')
print("Modelo XGBoost guardado: models/modelo_mejorado.pkl")