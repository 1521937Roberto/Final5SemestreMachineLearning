# web/app.py
from flask import Flask, render_template, request, jsonify
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from prediction import predecir_prioridad
from notification import enviar_notificacion

app = Flask(__name__, static_folder='static', static_url_path='/static')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/evaluar', methods=['POST'])
def evaluar():
    data = request.json
    
    resultado = predecir_prioridad(data)
    
    # Simular notificación
    enviar_notificacion(
        ciudadano=data['ciudadano'],
        estado="En evaluación - Prioridad detectada" if resultado['es_critico'] else "En cola normal",
        tramite_id=data['id_tramite']
    )
    
    return jsonify(resultado)

if __name__ == '__main__':
    app.run(debug=True)