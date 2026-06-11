# Configuração do PostgreSQL para Conexão com Docker

## Problema
O Airflow roda dentro de containers Docker com IPs na faixa `172.x.x.x`.
Por padrão, o PostgreSQL só aceita conexões locais (`localhost`).
Precisamos liberar o acesso externo para que o container consiga conectar ao banco.

---

## Arquivo 1: postgresql.conf
**Localização:** `/etc/postgresql/17/main/postgresql.conf`

**Alteração:**

ANTES:
#listen_addresses = 'localhost'
DEPOIS:
listen_addresses = '*'

**O que faz:**
Por padrão o PostgreSQL só escuta conexões vindas do próprio computador (`localhost`).
O `'*'` faz o PostgreSQL escutar em todas as interfaces de rede,
permitindo que containers Docker e outras máquinas consigam se conectar.

---

## Arquivo 2: pg_hba.conf
**Localização:** `/etc/postgresql/17/main/pg_hba.conf`

**Linhas adicionadas no final do arquivo:**

host    all    all    172.17.0.0/16    md5
host    all    all    172.18.0.0/16    md5
host    all    all    192.168.122.0/24 md5


**O que faz:**
O `pg_hba.conf` é a lista de permissões do PostgreSQL — define quem pode conectar.
Cada linha segue o formato:

| Campo | Valor | Significado |
|---|---|---|
| `host` | — | conexão TCP/IP |
| `all` | banco | qualquer banco |
| `all` | usuário | qualquer usuário |
| `172.17.0.0/16` | IP | rede padrão do Docker |
| `172.18.0.0/16` | IP | rede secundária do Docker (onde o worker rodava) |
| `192.168.122.0/24` | IP | rede da VM QEMU/KVM |
| `md5` | método | autenticação por senha criptografada |

**Por que duas redes Docker?**
O Docker pode criar containers em redes diferentes dependendo da configuração.
O worker do Airflow estava usando `172.18.0.5` — fora da faixa `172.17.x.x` já liberada.
Liberar ambas garante que qualquer container consiga conectar.

---

## Comando para aplicar as mudanças
Após editar os arquivos, reiniciar o PostgreSQL é obrigatório:
```bash
sudo systemctl restart postgresql
```

---

## Resumo do fluxo

Container Docker (172.18.0.5)
↓
pg_hba.conf verifica se o IP está na lista ✅
↓
postgresql.conf confirma que está escutando na porta 5432 ✅
↓
Conexão estabelecida com weather_data como dikson ✅
