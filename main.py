# from src.extract_data import extract_weather_data
# from src.load_data import load_weather_data
# from src.transform_data import data_transformations
#
# import os
# from pathlib import Path
# from dotenv import load_dotenv
#
# import logging
# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
#
# env_path = Path(__file__).resolve().parent / 'config' / '.env'
# load_dotenv(env_path)
#
# API_KEY = os.getenv('API_KEY')
#
# url = f'https://api.openweathermap.org/data/2.5/weather?q=Sao Paulo,BR&units=metric&appid={API_KEY}'
# table_name = 'sp_weather'
#
# def pipeline():
#     try:
#         logging.info("ETAPA 1: EXTRACT")
#         extract_weather_data(url)
#
#         logging.info("ETAPA 2: TRANSFORM")
#         df = data_transformations()
#
#         logging.info("ETAPA 3: LOAD")
#         load_weather_data(table_name, df)
#
#         print("\n" + "="*60)
#         print("✅ Pipeline concluído com sucesso!")
#         print("="*60)
#
#     except Exception as e:
#         logging.error(f"❌ ERRO no Pipeline: {e}")
#         import traceback
#         traceback.print_exc()
#
# pipeline()



"""
RESULTADO DO TESTE:

$ uv run main.py 
Salvo em /home/dikson/Documentos/Projeto_ED_Iniciante/weather_pipeline/data/weather.json
2026-06-04 15:59:38,761 - INFO - → Conectando em localhost:5432/weather_data
2026-06-04 15:59:38,798 - INFO - ETAPA 1: EXTRACT
Salvo em /home/dikson/Documentos/Projeto_ED_Iniciante/weather_pipeline/data/weather.json
2026-06-04 15:59:39,289 - INFO - ETAPA 2: TRANSFORM

 Iniciando transformações
2026-06-04 15:59:39,289 - INFO - → Criando DataFrame do arquivo JSON...
2026-06-04 15:59:39,293 - INFO - 
✓ DataFrame criado com 1 linha(s)
2026-06-04 15:59:39,298 - INFO - 
✓ Coluna 'weather' normalizada - 31 colunas
2026-06-04 15:59:39,299 - INFO - 
→ Removendo colunas: ['weather', 'base', 'cod', 'sys.type', 'sys.id']
2026-06-04 15:59:39,307 - INFO - ✓ Colunas removidas - 26 colunas restantes
2026-06-04 15:59:39,307 - INFO - 
→ Renomeando 18 colunas...
2026-06-04 15:59:39,309 - INFO - ✓ Colunas renomeadas
2026-06-04 15:59:39,309 - INFO - 
→ Convertendo colunas para datetime: ['datetime', 'sunrise', 'sunset']
2026-06-04 15:59:39,319 - INFO - ✓ Colunas convertidas para datetime

2026-06-04 15:59:39,319 - INFO - ✓ Transformações concluídas
2026-06-04 15:59:39,319 - INFO - ETAPA 3: LOAD
2026-06-04 15:59:39,473 - INFO - ✅ Dados carregados com sucesso!

2026-06-04 15:59:39,481 - INFO - Total de registros na tabela: 1


============================================================
✅ Pipeline concluído com sucesso!
============================================================


============================================================
ETAPAS: 
EXTRACT  ✅ → weather.json salvo
TRANSFORM ✅ → 31 colunas → 26 colunas renomeadas e convertidas  
LOAD      ✅ → 1 registro carregado no PostgreSQL


psql -U dikson -d weather_data -c "SELECT * FROM sp_weather;"

# Dentro do plsql:
weather_data=# SELECT * FROM sp_weather;
# O Comando a cima mostra:

visibility |        datetime        | timezone |   id    |   name    |   lon    |   lat    | temp  | feels_like | temp_min | temp_max | pressure | humidity | sea_level | grnd_level | wind_speed | wind_deg | wind_gust | clouds | country |        sunrise         |         sunset         | weather_id | weather_main | weather_description | weather_icon 
------------+------------------------+----------+---------+-----------+----------+----------+-------+------------+----------+----------+----------+----------+-----------+------------+------------+----------+-----------+--------+---------+------------------------+------------------------+------------+--------------+---------------------+--------------
      10000 | 2026-06-04 15:50:15-03 |   -10800 | 3448439 | São Paulo | -46.6361 | -23.5475 | 19.34 |      19.55 |    18.58 |    20.62 |     1026 |       85 |      1026 |        935 |       1.34 |      155 |      2.24 |    100 | BR      | 2026-06-04 06:42:31-03 | 2026-06-04 17:27:32-03 |        804 | Clouds       | overcast clouds     | 04d
(1 linha)

~
~
~
~
(END)


"""
