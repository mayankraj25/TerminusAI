from langchain_community.chat_models import ChatOllama
from langchain.prompts import ProptTemplate

llm=ChatOllama(model='llama3',temperature=0.1)

ranking_prompt=PromptTemplate("""
You are a log ranking assistant. Given the following logs and a user query, rank each log from 1 (low) to 5 (very high) based on relevance and severity.

Query: {query}

Logs:
{logs}

Return a list of rankings (e.g., [4, 3, 5, 1, 2]).
""")

def rank_logs(logs: list[dict], query: str)-> list[int]:
    text="\n".join([f"{i+1}. {log["message"]}" for i,log in enumerate(logs)])
    prompt=ranking_prompt.format(query=query, logs=text)
    response=llm.invoke(prompt)
    
    try:
        return [int(x) for x in response.content.strip("[]").split(",")]
    except:
        return [3] * len(logs)