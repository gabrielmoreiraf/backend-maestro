# Projeto Maestro – Backend (FastAPI)

## Visão Geral

O **Backend do Maestro** é uma API desenvolvida em **Python utilizando FastAPI**, responsável por fornecer serviços de autenticação, acesso a dados e regras de negócio para o frontend da aplicação. O projeto foi estruturado seguindo boas práticas de organização, separação de responsabilidades e escalabilidade.

A API utiliza **SQLite** como banco de dados em ambiente local, com **SQLAlchemy** como ORM, garantindo simplicidade no desenvolvimento e facilidade de evolução futura para outros bancos relacionais.

---

## Arquitetura do Projeto

O backend segue uma arquitetura modular, dividida em camadas bem definidas:

```
maestro-backend/
├── app/
│   ├── routes/            # Rotas (endpoints da API)
│   │   └── auth.py
│   │
│   ├── __init__.py        # Inicialização do módulo
│   ├── main.py            # Ponto de entrada da aplicação
│   ├── database.py        # Conexão e sessão do banco de dados
│   ├── models.py          # Modelos ORM (tabelas)
│   └── schemas.py         # Schemas de validação (Pydantic)
│
├── maestro.db             # Banco de dados SQLite
├── requirements.txt       # Dependências do projeto
└── .venv/                 # Ambiente virtual
```

---

## Descrição das Camadas

### `main.py`

Arquivo principal da aplicação. É responsável por:

* Criar a instância do FastAPI
* Registrar as rotas da aplicação
* Inicializar o servidor

Este arquivo é utilizado pelo servidor ASGI (Uvicorn) para iniciar a API.

---

### `routes/`

Contém os arquivos responsáveis pelos **endpoints da API**. Cada arquivo representa um domínio específico do sistema.

#### `auth.py`

Responsável pelas rotas de autenticação, como:

* Login
* Validação de credenciais

Este módulo faz a ponte entre requisições HTTP, validação de dados e acesso ao banco.

---

### `database.py`

Centraliza a configuração do banco de dados:

* Criação da engine de conexão
* Gerenciamento de sessões
* Definição da URL do banco SQLite

O SQLite cria automaticamente o arquivo `.db` quando a aplicação tenta se conectar, caso ele não exista.

---

### `models.py`

Define os **modelos ORM** que representam as tabelas do banco de dados.

Funções principais:

* Estrutura das tabelas
* Tipos de colunas
* Relacionamentos

Esses modelos são utilizados internamente pelo SQLAlchemy para persistência dos dados.

---

### `schemas.py`

Define os **schemas Pydantic**, responsáveis por:

* Validar dados de entrada (request)
* Padronizar dados de saída (response)
* Garantir segurança, evitando exposição de dados sensíveis

Diferença importante:

* `models.py` representa o banco
* `schemas.py` representa a comunicação da API

---

## Banco de Dados

O projeto utiliza **SQLite** em ambiente local:

* Banco leve e baseado em arquivo
* Ideal para desenvolvimento e estudos
* Arquivo criado automaticamente ao iniciar a aplicação

Exemplo de URL:

```python
sqlite:///./maestro.db
```

---

## Dependências Principais

As dependências estão listadas no arquivo `requirements.txt`. As principais incluem:

* fastapi
* uvicorn
* sqlalchemy
* pydantic
* passlib (criptografia de senha)
* python-jose (JWT, se aplicável)

Instalação das dependências:

```bash
pip install -r requirements.txt
```

---

## Execução do Projeto

### Pré-requisitos

* Python 3.10 ou superior
* Ambiente virtual configurado

### Ativar o ambiente virtual

```bash
.venv\Scripts\activate
```

(Linux/Mac)

```bash
source .venv/bin/activate
```

---

### Executar a API

Na raiz do projeto:

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

```
http://localhost:8000
```

---

## Documentação Automática

O FastAPI gera documentação automaticamente:

* Swagger UI:

  ```
  http://localhost:8000/docs
  ```

* ReDoc:

  ```
  http://localhost:8000/redoc
  ```

Essas páginas permitem testar a API diretamente pelo navegador.

---

## Tratamento de Erros

* Validação automática de dados via Pydantic
* Respostas HTTP padronizadas
* Uso de exceções para erros de autenticação e validação

---

## Boas Práticas Aplicadas

* Separação de responsabilidades
* Organização por domínio
* Uso de ORM para abstração do banco
* Validação de dados
* Código legível e modular

---

## Possíveis Evoluções

* Migração para PostgreSQL
* Implementação completa de JWT
* Proteção de rotas
* Controle de permissões
* Logs estruturados
* Testes automatizados

---

## Autor

Projeto Maestro – Backend desenvolvido em Python com FastAPI
