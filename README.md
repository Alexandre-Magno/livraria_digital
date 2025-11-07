# Livraria Digital API

API REST construída com FastAPI para gerenciamento de uma livraria digital.

## Instalação

1. Crie um ambiente virtual:
```bash
python -m venv venv
```

2. Ative o ambiente virtual:
```bash
# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Executar

```bash
uvicorn main:app --reload
```

A API estará disponível em: http://localhost:8000

## Documentação

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Endpoints

- `GET /` - Mensagem de boas-vindas
- `GET /livros` - Lista todos os livros
- `GET /livros/{livro_id}` - Obtém um livro específico
- `POST /livros` - Adiciona um novo livro

