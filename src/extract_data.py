import requests
import json
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s')

api_key = '28a76933449cdc7367b1802c29d52b7e'
url = f'https://api.openweathermap.org/data/2.5/weather?q=Sao Paulo,BR&units=metric&appid={api_key}'

def extract_weather_data(url: str) -> list:
    """Função para Extrair dados em forma de lista
    a partir do site."""
    response = requests.get(url)
    data = response.json()

    #print(response.status_code)
    #print(response.json())

    if response.status_code != 200:
        logging.error("Erro na Requisição")
        return []

    if not data:
        logging.warning("Nenhum Dado")
        return []

    # ❌ Caminho ABsoluto:
    # output_path = '/home/dikson/Documentos/Projeto_ED_Iniciante/weather_pipeline/data/weather.json'
    # ✅ caminho dentro do container:
    output_path = '/opt/airflow/data/weather.json'
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w') as file:
        json.dump(data, file, indent=4)

    print(f'Salvo em {output_path}')
    return data

extract_weather_data(url)