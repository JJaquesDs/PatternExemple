# API de Usuários com FastAPI + SQLModel

Este projeto é uma API simples de gerenciamento de usuários para a disciplina Arquitetura de Software utilizando:

- FastAPI
- SQLModel
- PostgreSQL
- Padrão Facade
- Injeção de dependência (Depends)

---
## Tecnologias

- FastAPI
- SQLModel
- PostgreSQL
- Uvicorn

---

##  Configuração

Crie um arquivo `.env` na raiz de acordo com o encontrado em [.env-examplo](.env-example):

```env
POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_DB=NOME_DO_BANCO_DE_DADOS
POSTGRES_USER=postgres
POSTGRES_PASSWORD=SUA_SENHA_DO_USÁRIO_POSTGRES
````
-------

## Banco de Dados

A conexão é criada automaticamente via SQLModel:

Engine configurada em [database](app/core/database.py) via .env para criar sessões com o banco de dados

Tabelas criadas automaticamente no startup em [on_startup](app/main.py):

````python
from sqlmodel import SQLModel
from app.core.database import engine

SQLModel.metadata.create_all(engine)
````
----
# Como rodar o projeto

1. Criar um ambiente virtual

- CMD ou PowerShell:
````bash
python -m venv .venv
````

2. Ative o ambiente virtual:

- CMD:
```bash
.venv\Scripts\activate
```

- PowerShell
```shell
.venv\Scripts\Activate.ps1
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute a aplicação:

```bash
pip install -r requirements.txt
```
----

## Endpoints:

### Criar usuário

````text
POST /user/create
````

Body:
````json
{
  "nome": "João",
  "email": "joao@email.com",
  "senha": "123456"
}
````

### Listar Usuários

````text
GET /user/read
````

Body:
````json
[
  {
    "user_id": 1,
    "nome": "João",
    "email": "joao@email.com"
  },
  {
    "user_id": 2,
    "nome": "Gabi",
    "email": "gabi@email.com"
  },
  {
    "user_id": 3,
    "nome": "Nicole",
    "email": "nicole@email.com"
  },
  {
    "user_id": 4,
    "nome": "Thiago",
    "email": "tiago@email.com"
  }
]
````
> [!NOTE]
> **A senha não é retornada por segurança**.

----

## Arquitetura

O projeto segue uma separação de responsabilidades:

### Facade

Centraliza a lógica de negócio:

- validações
- regras
- orquestração

## Repository

Responsável pelo acesso ao banco:

## Service

Lógica isolada (ex: senha hashed, obrigatória):

## Schema

Separação clara entre entrada e saída:

- UserCreate → entrada
- UserRead → saída (sem senha)

## Segurança
- Senhas são armazenadas com hash (bcrypt)
- Nunca retornadas na API

# Boas práticas aplicadas
- Separação de camadas
- Uso de schemas para evitar vazamento de dados
- Facade para simplificar uso da API