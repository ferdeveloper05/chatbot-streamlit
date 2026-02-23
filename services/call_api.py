import requests


# Verifica que la API se encuentre activa
def verify_api(): 
    response = requests.get('http://localhost:8000/check-ollama')
    
    if response.status_code == 200: 
        data = response.json()
        return data['status']
    else:
        return f'Error {response.status_code}'

#print(verify_api())


# Realizar la consulta con la API
def ask_api(text: str):
    payload = {'question':text}
    
    response = requests.post(
        url='http://localhost:8000/pregunta',
        json=payload, 
        headers={'Content-Type':'application/json'}, 
        timeout=60
    )
    
    if response.status_code == 200: 
        data = response.json()
        return data.get('respuesta')

#print(ask_api('Que significa la serie de Fourier'))