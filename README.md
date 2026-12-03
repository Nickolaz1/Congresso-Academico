# Congresso Acadêmico — API

Sistema Orientado a Objetos de Congresso Acadêmico desenvolvido em Python com FastAPI, Pydantic, Uvicorn e persistência local em JSON.

## Estrutura do Projeto

```text
app/
  data/         # Repositorio (ABC), RepositorioJson e arquivos *.json
  models/       # Entidades de domínio (POO) e exceções de negócio
  controllers/  # Regras de aplicação
  routes/       # Rotas FastAPI e schemas Pydantic
tests/          # Testes automatizados com pytest
main.py         # Instância FastAPI, exception handlers e registro de rotas
```

## Como Executar

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Acesse a documentação interativa (Swagger) em: `http://127.0.0.1:8000/docs`

## Testes

```bash
pytest
```
