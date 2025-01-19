import asyncio
from pydantic_ai import Agent
import pgvector_instance


async def _run(question: str):
    db = pgvector_instance.get()
    documents = db.similarity_search_with_score(query=question, k=3)
    for doc, score in documents:
        print(f"* [SIM={score:3f}] {doc.page_content} [{doc.metadata}]")

    def format_docs(docs):
        return "\n\n ********* \n\n".join([d.page_content for d, _ in docs])

    prompt_template = """Answer the question based only on the following context:

    {context}

    Question: {question}
    """
    prompt = prompt_template.format(context=format_docs(documents), question=question)

    query_agent = Agent("openai:gpt-4o")
    response = await query_agent.run(prompt, model_settings={'temperature': 0.0})
    print(response.usage())
    return response.data


async def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", type=str, help="Query to ask the RAG model")
    args = parser.parse_args()
    user_query = args.query
    if not args.query:
        print("Please provide a query to ask the RAG model.")
        return
    result = await _run(user_query)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())