# src/prediction.py
import joblib
import pandas as pd
import os

def predecir_prioridad(tramite):
    # RUTA ABSOLUTA
    base_dir = os.path.dirname(os.path.abspath(__file__))
    models_dir = os.path.join(base_dir, '..', 'models')

    # CARGAR MODELOS
    modelo = joblib.load(os.path.join(models_dir, 'modelo_mejorado.pkl'))
    le_tramite = joblib.load(os.path.join(models_dir, 'le_tipo_tramite.pkl'))
    le_dia = joblib.load(os.path.join(models_dir, 'le_dia_semana.pkl'))

    # Preparar datos
    data = {
        'documentos_faltantes': [tramite['documentos_faltantes']],
        'hora_ingreso': [tramite['hora_ingreso']],
        'tiempo_esperado_min': [tramite.get('tiempo_esperado_min', 50)],
        'tipo_tramite_cod': [le_tramite.transform([tramite['tipo_tramite']])[0]],
        'dia_semana_cod': [le_dia.transform([tramite['dia_semana']])[0]],
        'urgencia_ciudadano': [tramite.get('urgencia_ciudadano', 0)],
        'historial_retrasos': [tramite.get('historial_retrasos', 0)]
    }
    
    X = pd.DataFrame(data)
    prediccion = modelo.predict(X)[0]
    probabilidad = float(modelo.predict_proba(X)[0].max())

    # Explicación
    explicacion = []
    if tramite['documentos_faltantes'] == 0:
        explicacion.append("Documentos completos")
    if tramite['tipo_tramite'] in ['Licencia de Construcción', 'Licencia de Funcionamiento']:
        explicacion.append(f"Tipo crítico: {tramite['tipo_tramite']}")
    if tramite.get('urgencia_ciudadano', 0) == 1:
        explicacion.append("Ciudadano marcó urgencia")
    if tramite.get('historial_retrasos', 0) >= 3:
        explicacion.append("Historial de retrasos")
    
    explicacion = "; ".join(explicacion) if explicacion else "Sin factores críticos"
    
    return {
        'es_critico': bool(prediccion),
        'probabilidad': round(probabilidad, 3),
        'recomendacion': 'PRIORIDAD ALTA - Atender inmediatamente' if prediccion else 'Procesar en orden normal',
        'explicacion': explicacion
    }