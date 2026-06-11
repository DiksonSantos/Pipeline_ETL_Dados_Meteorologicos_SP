from sqlalchemy import create_engine, text  # create_engine conecta ao banco; text permite escrever SQL puro
from urllib.parse import quote_plus          # codifica caracteres especiais na senha (ex: @ # !)
import os                                    # lê variáveis de ambiente do sistema
from pathlib import Path                     # manipula caminhos de arquivos de forma segura
import pandas as pd                          # leitura e manipulação de dados em DataFrame
from dotenv import load_dotenv               # carrega as variáveis do arquivo .env
import logging                               # registro de eventos no lugar do print()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'  # formato: data - nível - mensagem
    )

env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'

load_dotenv(env_path)


user = os.getenv('DB_USER')
password = os.getenv('DB_PASSWORD')
database = os.getenv('DB_NAME')
host = os.getenv('DB_HOST')
port = os.getenv('DB_PORT')
#host = 'localhost'
#host = 'host_docker.inernal' # Se não houver Docker, usariamos 'localhost' aqui.
#host = 'host.docker.internal'  # se o banco estiver fora do container
host = '172.17.0.1'

#def create_engine():
#    return create_engine(
#        f"postgresql+psycopg2: //{user}:{quote_plus(password)}@{host}: 5432/{database}")

def get_engine():
    """
    Cria e retorna a conexão com o banco de dados PostgreSQL.
    Monta a string de conexão com as credenciais carregadas do .env:
    
    postgresql+psycopg2://usuario:senha@host:porta/banco
    
    - postgresql+psycopg2: driver usado para conectar ao PostgreSQL via Python
    - quote_plus(password): codifica caracteres especiais na senha (ex: @ # !)
    """
    return create_engine(
        f"postgresql+psycopg2://{user}:{quote_plus(password)}@{host}:{port}/{database}")



engine = get_engine()

def load_weather_data(table_name: str, df):
    """
    Carrega o DataFrame no PostgreSQL e confirma a carga.
    """
    # Insere os dados do DataFrame na tabela do PostgreSQL.
    # if_exists='append' adiciona os dados sem apagar o que já existe na tabela.
    # index=False evita que o índice do DataFrame vire uma coluna no banco.
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists='append',
        index=False
    )
    
    logging.info(f"✅ Dados carregados com sucesso!\n")
    
    # Lê a tabela inteira do banco e exibe a quantidade de registros,
    # servindo como confirmação visual de que a carga funcionou.
    df_check = pd.read_sql(f'SELECT * FROM {table_name}', con=engine)
    logging.info(f"Total de registros na tabela: {len(df_check)}\n")


    