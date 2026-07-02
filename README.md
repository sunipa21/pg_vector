
# Getting Started

## Clone the repository

```bash
git clone https://github.com/JonathanMiz/pgvector-rag-tutorial.git
cd pgvector-rag-tutorial
```

## Python setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
```

> This guide does not change your `.env`. Keep your existing `.env` as-is.
> The app requires `OPENAI_API_KEY` to be present in `.env`.

## Database setup (Docker Compose)

Install Docker Desktop if needed: https://www.docker.com/products/docker-desktop/

Run from the project root:

```bash
docker compose up -d
docker compose ps
```

Useful commands:

```bash
docker compose logs -f
docker compose down
```

## Run sequence (launch -> embed -> query)

### 1) Launch DB

```bash
docker compose up -d
```

### 2) Build embeddings (vector store)

First run (or full rebuild):

```bash
python3 build_vector_db.py --clear
```

Incremental run (normal updates):

```bash
python3 build_vector_db.py
```

### 3) Query

```bash
python3 query_rag.py --query "How much to fix a pipe"
```

## Model configuration

### Embedding model

Where to change: `pgvector_instance.py`

Current default in this project:

- `OpenAIEmbeddings(model="text-embedding-3-small")`

### Generation model

Where to change: `query_rag.py`

Current default in this project:

- `Agent("openai:gpt-4o-mini")`

## Production

Use a managed PostgreSQL instance (for example AWS RDS) with pgvector enabled.

## Watch the full step-by-step tutorial

[![Watch the tutorial](https://img.youtube.com/vi/RGEJhcWdXR4/sddefault.jpg)](https://youtu.be/RGEJhcWdXR4)

## Useful Links

https://python.langchain.com/docs/integrations/vectorstores/pgvector/

https://www.timescale.com/blog/a-python-library-for-using-postgresql-as-a-vector-database-in-ai-applications
