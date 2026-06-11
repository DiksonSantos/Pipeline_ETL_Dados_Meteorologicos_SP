from pathlib import Path
import pandas as pd
import logging
import json




#logging.basicConfig(level=logging.INFO,
#    format='%(asctime)s - %(levelname)s - %(message)s')

logging.basicConfig(level=logging.DEBUG, 
    format='%(asctime)s - %(levelname)s - %(message)s')

#path_name = Path(__file__).parent.parent / 'data' / 'weather.json'
path_name = Path('/opt/airflow/data/weather.json')

#_
# Colunas a remover — desnecessárias para análise
columns_names_to_drop = [
    'weather', 'base', 'cod', 'sys.type', 'sys.id'
]

# Colunas a renomear {'nome_antigo': 'nome_novo'}
columns_names_to_rename = {
    'dt': 'datetime',
    'main.temp': 'temp',
    'main.feels_like': 'feels_like',
    'main.temp_min': 'temp_min',
    'main.temp_max': 'temp_max',
    'main.pressure': 'pressure',
    'main.humidity': 'humidity',
    'main.sea_level': 'sea_level',
    'main.grnd_level': 'grnd_level',
    'wind.speed': 'wind_speed',
    'wind.deg': 'wind_deg',
    'wind.gust': 'wind_gust',
    'clouds.all': 'clouds',
    'coord.lon': 'lon',
    'coord.lat': 'lat',
    'sys.country': 'country',
    'sys.sunrise': 'sunrise',
    'sys.sunset': 'sunset'
}

# Colunas de timestamp Unix a converter para datetime
columns_to_normalize_datetime = ['datetime', 'sunrise', 'sunset']
#_

def create_dataframe(path_name: str) -> pd.DataFrame:
    """
    Lê um arquivo JSON do caminho informado e retorna um DataFrame do Pandas.
    Usa json_normalize para achatar estruturas aninhadas (ex: main.temp, wind.speed).
    Lança FileNotFoundError se o arquivo não existir.
    """
    logging.info("→ Criando DataFrame do arquivo JSON...")
    path = path_name
    
    # Verifica se o arquivo existe antes de tentar abrir
    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")
    
    # Carrega o JSON e converte para DataFrame achatado
    with open(path) as f:
        data = json.load(f)
        
    df = pd.json_normalize(data)
    logging.info(f"\n✓ DataFrame criado com {len(df)} linha(s)")
    return df


def normalize_weather_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    A coluna 'weather' vem como uma lista de dicts no JSON.
    Esta função extrai o primeiro elemento de cada linha, achata em colunas
    separadas e as renomeia para evitar conflito com outras colunas do DataFrame.
    """
    df_weather = pd.json_normalize(df['weather'].apply(lambda x: x[0]))
    
    df_weather = df_weather.rename(columns={
        'id': 'weather_id',
        'main': 'weather_main',
        'description': 'weather_description',
        'icon': 'weather_icon'
    })
    
    df = pd.concat([df, df_weather], axis=1)
    logging.info(f"\n✓ Coluna 'weather' normalizada - {len(df.columns)} colunas")
    return df


def drop_columns(df: pd.DataFrame, columns_names: list[str]) -> pd.DataFrame:
    """
    Remove colunas desnecessárias do DataFrame.
    Recebe uma lista com os nomes das colunas a serem excluídas.
    """
    logging.info(f"\n→ Removendo colunas: {columns_names}")
    df = df.drop(columns=columns_names)
    logging.info(f"✓ Colunas removidas - {len(df.columns)} colunas restantes")
    return df


def rename_columns(df: pd.DataFrame, columns_names: dict[str, str]) -> pd.DataFrame:
    """
    Renomeia colunas do DataFrame a partir de um dicionário
    no formato {'nome_antigo': 'nome_novo'}.
    """
    logging.info(f"\n→ Renomeando {len(columns_names)} colunas...")
    df = df.rename(columns=columns_names)
    logging.info("✓ Colunas renomeadas")
    return df


def normalize_datetime_columns(df: pd.DataFrame, columns_names: list[str]) -> pd.DataFrame:
    """
    Converte colunas de timestamp Unix (segundos) para datetime,
    ajustando o fuso horário para America/Sao_Paulo.
    """
    logging.info(f"\n→ Convertendo colunas para datetime: {columns_names}")
    for name in columns_names:
        df[name] = pd.to_datetime(df[name], unit='s', utc=True).dt.tz_convert('America/Sao_Paulo')
    logging.info("✓ Colunas convertidas para datetime\n")
    return df


def data_transformations():
    try:
        print("\n Iniciando transformações")
        df = create_dataframe(path_name)
        logging.debug(f"DataFrame criado com colunas: {df.columns.tolist()}")
        
        df = normalize_weather_columns(df)
        df = drop_columns(df, columns_names_to_drop)
        df = rename_columns(df, columns_names_to_rename)
        df = normalize_datetime_columns(df, columns_to_normalize_datetime)
        
        logging.info("✓ Transformações concluídas")
        
        if df.empty:
            logging.warning("DataFrame final está vazio!")
            
        return df
    
    except FileNotFoundError as e:
        logging.error(f"Arquivo não encontrado: {e}")
        return None
    
    except Exception as e:
        logging.critical(f"Erro inesperado nas transformações: {e}")
        raise

"""
# TIPOS DE WARNINGs;
logging.debug("Detalhe técnico")    # desenvolvimento
logging.info("Tudo certo")          # informação normal
logging.warning("Atenção!")         # algo suspeito
logging.error("Deu erro!")          # erro recuperável
logging.critical("Sistema caindo!") # erro grave
"""    
