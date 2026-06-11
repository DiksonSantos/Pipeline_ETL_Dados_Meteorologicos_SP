# uv — Guia de Referência

O `uv` substitui tanto o `pip` quanto o `virtualenv` em um único comando,
muito mais rápido e com melhor controle de dependências.

---

## Equivalência com ferramentas antigas

| Ferramenta antiga | Equivalente no uv |
|---|---|
| `python -m venv` / `virtualenv` | `uv venv` |
| `pip install requests` | `uv add requests` |
| `pip freeze > requirements.txt` | `uv` usa `pyproject.toml` |
| `conda create -n env` | `uv venv` |

---

## Comparando com o que você já conhece

**virtualenv/venv** → cria ambiente isolado. O `uv` faz isso mais rápido.

**pip** → instala pacotes. O `uv` também instala, mas resolve conflitos de dependências
melhor e é muito mais rápido.

**Anaconda/Miniconda** → faz tudo junto (ambiente + pacotes + Python). O `uv` é o mais
parecido com isso, mas focado só em Python puro, sem os pacotes científicos que o Conda
traz por padrão. A diferença principal é que o `uv` não gerencia o Python do sistema —
só o ambiente do projeto.

---

## Criar e ativar o ambiente

```bash
# Criar o projeto e o ambiente virtual
uv init weather_pipeline
cd weather_pipeline

# Ativar o ambiente (mesmo comando do virtualenv tradicional)
source .venv/bin/activate
```

---

## Instalar dependências

```bash
uv add requests
uv add pandas
uv add sqlalchemy
uv add psycopg2-binary
uv add python-dotenv
```

Todas as dependências ficam registradas automaticamente no `pyproject.toml`.

---

## Rodar scripts

```bash
# Garante que o script rode no ambiente virtual do projeto
uv run extrac_data.py
```

| Comando | Usa |
|---|---|
| `python3 script.py` | Python do sistema (global) |
| `uv run script.py` | Python do ambiente virtual do projeto ✅ |

> Dentro de projetos `uv`, sempre prefira `uv run` — é a forma correta e portável.
