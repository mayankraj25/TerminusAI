from langchain_commnity.chat_models import ChatOlama
from langchain.prompts import PromptTemplate    

llm=ChatOllama(model="llama3",temperature=0.3)
prompt=PromptTemplate("""
You are an expert DevOps assistant. Summarize the following log entries in plain English.
Focus on identifying patterns, errors, or any system malfunctions.

Logs:
{logs}

Return a concise 3-5 line summary.
""")
def summarize_logs(logs: list[dict])->str:
    text="\n".join([f"{log[timestamp]} [{log[level]}] : {log[message]}" for log in logs])
    final_prompt=prompt.format(logs=text)
    response=llm.invoke(final_prompt)
    return response.content.strip()