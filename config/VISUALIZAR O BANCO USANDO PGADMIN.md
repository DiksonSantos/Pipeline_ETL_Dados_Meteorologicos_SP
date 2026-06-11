
Passo a Passo para conectar o pgAdmin ao seu Banco
Abra a tela de registro:
Clique com o botão direito em cima da palavra Servers na barra lateral (ou vá no menu superior em Object -> Register -> Server...).

Aba "General" (Geral):
No campo Name, dê um nome para essa conexão (por exemplo: PostgreSQL Local).

Aba "Connection" (Conexão):
Aqui está o segredo. Preencha com os mesmos dados que você usou no terminal e que estão no seu .env:

Host name/address: localhost (ou 127.0.0.1)

Port: 5432

Maintenance database: postgres

Username: dikson

Password: alpha360 (marque a caixinha "Save password" para não ter que digitar toda vez)

Salvar:
Clique no botão Save (Salvar) lá embaixo.
