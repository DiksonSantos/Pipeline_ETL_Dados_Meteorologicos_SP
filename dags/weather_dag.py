
from datetime import datetime, timedelta
from airflow.sdk import dag, task # Airflow 3.1.7.
#from airflow.decorators import dag, task
from pathlib import Path 
import sys, os 


sys.path.insert(0, '/opt/airflow/src')


from extract_data import extract_weather_data
from load_data import load_weather_data
from transform_data import data_transformations
from dotenv import load_dotenv


"""
# ESTA LINHA - Monta o caminho até o arquivo .env Da Seguinte Maneira:
# __file__ = dags/weather_dag.py -(__file__) é uma variável especial do Python que sempre 
 aponta para o arquivo atual que está sendo executado.
#  '.resolve()' -> serve para transformar o caminho relativo em caminho absoluto, 
garantindo que funcione independente de onde o script é chamado. .resolve() garante que o 
caminho até o .env sempre será encontrado corretamente. 
# .parent  = dags/ - É a pasta que contém o arquivo __file__ (ou, que esta sneod executado)
# .parent.parent = weather_pipeline/ - Sobe DOIS niveis a cima da pasta que contem __file__
# / 'config' / '.env' = weather_pipeline/config/.env - Especifica o caminho até '.env'
"""
env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'
# LINHA que Lê o arquivo .env e carrega as variáveis no sistema
load_dotenv(env_path)


"""
O dotenv é uma biblioteca Python que lê o arquivo .env e carrega as variáveis 
dele como variáveis de ambiente do sistema.

USANDO:
from dotenv import load_dotenv
import os

load_dotenv('config/.env')   # lê o arquivo .env
os.getenv('DB_USER')         # retorna 'dikson' ✅

É como um "ponte" entre o arquivo .env e o os.getenv(). Sem ela o Python não 
encontra as variáveis que você definiu no .env.

No meu projeto foi adicionada usando:
uv add python-dotenv
"""

# Pega o valor da variavel API_KEY dentro do arquivo '.env' :
API_KEY = os.getenv('API_KEY')

# Escopo Global:
url = f'https://api.openweathermap.org/data/2.5/weather?q=Sao Paulo,BR&units=metric&appid={API_KEY}'


"""
O que é:        -  Responsabilidade:

@dag            -  Quando rodar, com que frequência, quem é o dono
Escop Glo/Dados -  Quais dados/configurações usar (url, API_KEY)  
@task           -  O que fazer com esses dados


DAG = Directed Acyclic Graph
Em português: Grafo Acíclico Dirigido

Directed (Dirigido) → as tarefas têm uma direção, uma ordem definida
Acyclic (Acíclico) → não tem ciclos, não volta para uma tarefa anterior
Graph (Grafo) → é uma estrutura de nós conectados
"""


@dag(
    # Nome único do DAG no Airflow — aparece na interface web
    dag_id='Dag_weather_pipeline',
    
    default_args={
        # Dono/responsável pelo DAG — exibido na interface web
        'owner': 'airflow',
        
        # False = cada execução é independente
        # True = só roda se a execução anterior teve sucesso
        'depends_on_past': False,
        
        # Quantas vezes tenta novamente em caso de falha
        'retries': 2,
        
        # Quanto tempo espera entre cada tentativa
        'retry_delay': timedelta(minutes=5)
    },
    
    # Descrição exibida na interface web do Airflow
    description='Pipeline ETL - CLima SP',
    
    # Agendamento no formato cron: "0 */1 * * *" = a cada 1 hora
    # minuto | hora | dia | mês | dia_da_semana
    schedule='0 */1 * * *',
    
    # Data de início do agendamento
    # start_date=datetime(2026, 6, 7),
    # OU PODEMOS USAR SEMPRE A DATA ATUAL COM A LINHA:
    # start_date=datetime.now(),
    
    # MELHOR PRÁTICA:
    #✔️ Isso estabiliza o scheduler
    #✔️ Evita execuções inesperadas
    #✔️ Mantém previsibilidade total
    start_date=datetime(2026, 6, 9, 0, 0), 
    
    
    # False = não executa as rodadas passadas que ficaram pendentes
    # True = executaria todas as rodadas desde o start_date
    catchup=False,
    
    # Etiquetas para organizar e filtrar DAGs na interface web
    tags=['weather', 'etl', 'Projeto.']
)


def weather_pipeline():
    # Função principal que define o pipeline do Airflow.
    # Cada @task dentro dela é uma etapa isolada que o Airflow executa e monitora separadamente.
    
    @task
    def extract():
        # ETAPA 1 - Chama a API do OpenWeatherMap e salva o resultado em weather.json
        extract_weather_data(url) # ← pega a url do escopo global
        
    @task
    def transform():
        # ETAPA 2 - Lê o weather.json, transforma o em um DataFrame (normaliza, renomeia, converte datas)
        # e salva em formato parquet — um formato colunar mais eficiente que CSV para dados tabulares.
        df = data_transformations()
        df.to_parquet('/opt/airflow/data/temp_data.parquet', index=False)
        
    @task 
    def load():
        # ETAPA 3 - Lê o parquet gerado pela etapa anterior
        # e carrega os dados na tabela 'sp_weather' do PostgreSQL.
        import pandas as pd
        df = pd.read_parquet('/opt/airflow/data/temp_data.parquet')
        load_weather_data('sp_weather', df)
        
    # Define a ordem de execução das tarefas:
    # extract primeiro, depois transform, depois load.
    # O >> é o operador de dependência do Airflow — "execute após".
    extract() >> transform() >> load()

# Instancia e registra o DAG no Airflow.
# Sem esta linha o Airflow não reconhece o pipeline.
weather_pipeline()
