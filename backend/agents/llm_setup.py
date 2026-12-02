import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq


load_dotenv()


llm = ChatGroq(

    groq_api_key=os.getenv("GROQ_API_KEY"),

    model_name=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),

    temperature=0.3
)