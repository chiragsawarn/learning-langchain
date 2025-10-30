from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

load_dotenv()

def google_llm_connector():
    LLM_API_KEY = os.environ.get("GOOGLE_API_KEY")
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", google_api_key=LLM_API_KEY)
    response = llm.invoke([HumanMessage(content="Write a haiku about the moon.")])
    print(response.content)

def main():
    print("Hello from learning-langchain!")
    google_llm_connector()


if __name__ == "__main__":
    main()
