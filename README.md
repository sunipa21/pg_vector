
# Getting Started

## Clone the repository

```bash
git clone https://github.com/JonathanMiz/pgvector-rag-tutorial.git

cd pgvector-rag-tutorial
```

## Create a virtual environment

```bash
python3 -m venv .venv
```

## Activate virtual environment

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
pip3 install -r requirements.txt
```

## Add OpenAI API key

Duplicate the `.env.example` file and rename it to `.env`.

```bash
OPENAI_API_KEY=your-api-key
```

## Setup local database

1. Install Docker Desktop - https://www.docker.com/products/docker-desktop/
2. Run the following command to pull the pgvector image:

```bash
docker run --name pgvector-container -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=password  -e POSTGRES_DB=postgres -p 5433:5432 -d pgvector/pgvector:pg14
```

__Note: connect to it locally to test it's working with tools like pgAdmin or DBeaver.__

```bash
psql -U postgres
```

Enable vector extension:
```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Run:
```bash
python3 pgvector_instance.py
```

## Build the vector store

```bash
python3 build_vector_db.py
```

## Query the database

```bash
python3 query_rag.py --query "How much to fix a pipe"
```

## Production

setup PostgreSQL database on AWS RDS.



## Watch the full step-by-step tutorial

[![Watch the tutorial](https://img.youtube.com/vi/RGEJhcWdXR4/sddefault.jpg)](https://youtu.be/RGEJhcWdXR4)

## Useful Links

https://python.langchain.com/docs/integrations/vectorstores/pgvector/

https://www.timescale.com/blog/a-python-library-for-using-postgresql-as-a-vector-database-in-ai-applications
