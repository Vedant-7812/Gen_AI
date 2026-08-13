from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
load_dotenv()
groq_model = ChatGroq(
    model="llama-3.1-8b-instant"
)
mistral_model = ChatMistralAI(
    model="mistral-small-2603"
)
question = "What are the advantages of using LangChain?"
groq_response = groq_model.invoke(question)
mistral_response = mistral_model.invoke(question)
print("===== Groq Response =====")
print(groq_response.content)
print("\n===== Mistral Response =====")
print(mistral_response.content)