# src/data_preprocessing.py
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import joblib
import os

def generar_datos_simulados(n=5000):
    np.random.seed(42)
    
    tramites = [
        'Licencia de Construcción', 'Certificado de Posesión', 
        'Pago de Predial', 'Denuncia Administrativa', 'Registro Civil',
        'Licencia de Funcionamiento', 'Autorización de Eventos'
    ]
    
    # GARANTIZA TODOS LOS TRÁMITES
    tipos_garantizados = np.array(tramites)
    tipos_resto = np.random.choice(
        tramites, 
        n - len(tramites), 
        p=[0.25, 0.20, 0.15, 0.15, 0.10, 0.10, 0.05]
    )
    tipos_finales = np.concatenate([tipos_garantizados, tipos_resto])
    np.random.shuffle(tipos_finales)
    
    estados = ['Pendiente', 'En Proceso', 'Aprobado', 'Rechazado']
    
    data = {
        'id_tramite': [f"T2025-{i:04d}" for i in range(1, n+1)],
        'tipo_tramite': tipos_finales,
        'documentos_faltantes': np.random.randint(0, 6, n),
        'hora_ingreso': np.random.randint(8, 18, n),
        'dia_semana': np.random.choice(['Lunes','Martes','Miércoles','Jueves','Viernes'], n),
        'tiempo_esperado_min': np.random.exponential(50, n),
        'estado_actual': np.random.choice(estados, n),
        'urgencia_ciudadano': np.random.choice([0, 1], n, p=[0.8, 0.2]),
        'historial_retrasos': np.random.randint(0, 4, n)
    }
    
    df = pd.DataFrame(data)
    
    df['es_critico'] = (
        ((df['tipo_tramite'] == 'Licencia de Construcción') & (df['documentos_faltantes'] == 0) & (df['hora_ingreso'] < 12)) |
        ((df['tipo_tramite'] == 'Certificado de Posesión') & (df['urgencia_ciudadano'] == 1)) |
        (df['historial_retrasos'] >= 3) |
        ((df['tipo_tramite'] == 'Licencia de Funcionamiento') & (df['documentos_faltantes'] == 0))
    ).astype(int)
    
    return df

def preprocesar_datos(df):
    encoders = {}
    for col in ['tipo_tramite', 'dia_semana', 'estado_actual']:
        le = LabelEncoder()
        df[f'{col}_cod'] = le.fit_transform(df[col])
        encoders[col] = le
        joblib.dump(le, f'models/le_{col}.pkl')  # ← NOMBRES CORRECTOS
    
    return df, encoders

if __name__ == "__main__":
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    df = generar_datos_simulados(5000)
    df, encoders = preprocesar_datos(df)
    
    df.to_csv('data/raw/tramites_raw.csv', index=False)
    df.to_csv('data/processed/tramites_procesados.csv', index=False)
    print("Datos generados (5000 registros) - TODOS LOS TRÁMITES GARANTIZADOS")