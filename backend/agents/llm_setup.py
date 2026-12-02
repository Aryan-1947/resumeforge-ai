import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq


load_dotenv()


llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0.3,
    max_tokens=4096,
    reasoning_effort="low",
)

def invoke_llm(prompt, retries=2):
    """Call the LLM and retry if it returns an empty reply."""
    text = ""
    for _ in range(retries + 1):
        response = llm.invoke(prompt)
        content = response.content
        if isinstance(content, list):
            content = "".join(
                part.get("text", "") if isinstance(part, dict) else str(part)
                for part in content
            )
        text = (content or "").strip()
        if text:
            return text
    return ""