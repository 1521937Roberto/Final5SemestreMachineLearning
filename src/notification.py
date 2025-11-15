# src/notification.py
def enviar_notificacion(ciudadano, estado, tramite_id):
    mensaje = f"""
    Estimado/a {ciudadano},
    
    Su trámite ID: {tramite_id}
    Estado actual: {estado}
    
    Gracias por usar el sistema automatizado de la Municipalidad de Yau.
    """
    print("\n" + "="*50)
    print("NOTIFICACIÓN ENVIADA")
    print("="*50)
    print(mensaje)
    print("="*50)