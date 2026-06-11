# Pipeline ETL — Dados Meteorológicos de São Paulo

Pipeline de Engenharia de Dados que coleta dados climáticos da API OpenWeatherMap,
transforma e carrega automaticamente no PostgreSQL, orquestrado pelo Apache Airflow via Docker.

---

## Stack do Projeto

| Ferramenta | Papel |
|---|---|
| Python | Extração e carga (ETL) |
| OpenWeatherMap API | Fonte dos dados |
| PostgreSQL | Banco de dados |
| Docker | Containerização do Airflow |
| Apache Airflow | Orquestração e agendamento do pipeline |
| GitHub | Versionamento do código |

---

## Arquitetura do Pipeline

```
API OpenWeatherMap
        ↓  (extract_data.py)
   weather.json
        ↓  (transform_data.py)
   DataFrame transformado
        ↓  (load_data.py)
   PostgreSQL → tabela sp_weather
        ↑
   Orquestrado pelo Airflow a cada hora
```

### Etapas do ETL

| Etapa | Sigla | Arquivo | O que faz |
|---|---|---|---|
| Extract | E | `extract_data.py` | Chama a API e salva o JSON bruto em `data/weather.json` |
| Transform | T | `transform_data.py` | Achata o JSON aninhado, renomeia colunas, converte timestamps |
| Load | L | `load_data.py` | Carrega o DataFrame transformado na tabela `sp_weather` |

---

## Estrutura do Projeto

```
weather_pipeline/
├── config/
│   ├── .env                              # Credenciais (não versionado)
│   └── Configuracao_PostgreSQL_Docker.md # Guia de configuração do banco
├── dags/
│   └── weather_dag.py                   # DAG do Airflow (pipeline orquestrado)
├── data/
│   └── weather.json                     # Dados brutos da API (não versionado)
├── logs/                                # Logs do Airflow (não versionado)
├── notebooks/
│   └── analysis_data.ipynb              # Análise exploratória dos dados
├── plugins/                             # Extensões do Airflow
├── src/
│   ├── extract_data.py                  # Extração dos dados da API
│   ├── transform_data.py                # Transformação e limpeza dos dados
│   └── load_data.py                     # Carga no PostgreSQL
├── .env                                 # AIRFLOW_UID (não versionado)
├── .gitignore
├── docker-compose.yaml                  # Infraestrutura do Airflow
├── main.py                              # Execução manual do pipeline
└── pyproject.toml                       # Dependências do projeto (uv)
```

---

## Pré-requisitos

- Python 3.13+
- [uv](https://astral.sh/uv) — gerenciador de pacotes e ambientes virtuais
- Docker Engine
- PostgreSQL 17
- Conta na [OpenWeatherMap API](https://home.openweathermap.org)

---

## Configuração

### 1. Clone o repositório

```bash
git clone https://github.com/DiksonSantos/Pipeline_ETL_Dados_Meteorologicos_SP.git
cd Pipeline_ETL_Dados_Meteorologicos_SP
```

### 2. Crie o ambiente virtual e instale as dependências

```bash
uv venv
source .venv/bin/activate
uv add requests pandas sqlalchemy psycopg2-binary python-dotenv
```

### 3. Configure as variáveis de ambiente

Crie o arquivo `config/.env`:

```env
API_KEY=sua_chave_openweathermap
DB_NAME=weather_data
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=5432
```

### 4. Configure o PostgreSQL

Crie o banco e o usuário:

```sql
CREATE USER seu_usuario WITH PASSWORD 'sua_senha';
CREATE DATABASE weather_data OWNER seu_usuario;
GRANT ALL PRIVILEGES ON DATABASE weather_data TO seu_usuario;
ALTER USER seu_usuario WITH SUPERUSER;
```

> Para configurar o PostgreSQL para aceitar conexões do Docker,
> consulte `config/Configuracao_PostgreSQL_Docker.md`.

---

## Executando o Pipeline

### Execução manual (sem Airflow)

```bash
source .venv/bin/activate
cd src
uv run main.py
```

### Execução com Airflow (agendada a cada hora)

**1. Crie as pastas necessárias e o `.env` do Airflow:**

```bash
mkdir -p dags logs plugins
echo "AIRFLOW_UID=$(id -u)" > .env
```

**2. Baixe o docker-compose do Airflow:**

```bash
curl -LfO 'https://airflow.apache.org/docs/apache-airflow/3.1.7/docker-compose.yaml'
```

**3. Suba os containers:**

```bash
docker compose up -d
```

**4. Acesse a interface web:**

```
http://localhost:8080
usuário: airflow
senha: airflow
```

**5. Dispare o DAG manualmente ou aguarde o agendamento automático.**

**Para desligar:**

```bash
docker compose down
```

---

## Retomando o Projeto (após reinicialização)

```bash
cd ~/caminho/para/weather_pipeline
source .venv/bin/activate
sudo systemctl start postgresql
docker compose up -d
docker ps  # confirme que os 7 containers estão healthy
```

Acesse `http://localhost:8080` para monitorar o pipeline.

---

## Comandos Úteis

```bash
# Verificar containers rodando
docker ps

# Ver logs de um container específico
docker logs weather_pipeline-airflow-worker-1

# Reiniciar após editar docker-compose.yaml
docker compose down && docker compose up -d

# Consultar dados no banco
psql -U seu_usuario -d weather_data -c "SELECT * FROM sp_weather;"
```

---

## Contexto Didático

Este é um projeto introdutório de Engenharia de Dados. Na vida real a complexidade é maior:

- **Dados:** na vida real chegam sujos, incompletos, com encoding errado e datas em formatos diferentes
- **Origens:** um pipeline real pode juntar Oracle legado + planilhas Excel + APIs REST + arquivos CSV via FTP + streaming em tempo real
- **Volume:** aqui é 1 registro por chamada — na vida real são milhões de linhas que exigem Spark ou Dask
- **Infraestrutura:** aqui roda na máquina local — na vida real é cloud (AWS, GCP, Azure) com monitoramento e alertas

Os conceitos são os mesmos — só a escala e a complexidade mudam.

---

## Autor

**Dikson Santos**
[GitHub](https://github.com/DiksonSantos)
