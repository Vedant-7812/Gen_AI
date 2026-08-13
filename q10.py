from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI
import os
load_dotenv()
def create_model(choice):
    if choice == "1":
        if not os.getenv("GROQ_API_KEY"):
            raise ValueError("GROQ_API_KEY is missing.")
        return ChatGroq(
            model="llama-3.1-8b-instant"
        )
    elif choice == "2":
        if not os.getenv("MISTRAL_API_KEY"):
            raise ValueError("MISTRAL_API_KEY is missing.")
        return ChatMistralAI(
            model="mistral-small-2603"
        )
    else:
        raise ValueError("Invalid model choice.")
print("================================")
print("     Multi-Model AI Assistant")
print("================================")
while True:
    print("\nChoose a model:")
    print("1. Groq")
    print("2. Mistral")
    print("Type 'quit' to exit.")
    choice = input("Enter choice: ")
    if choice.lower() == "quit":
        print("Goodbye!")
        break
    try:
        model = create_model(choice)
        question = input("\nEnter your question: ")
        if question.lower() == "quit":
            print("Goodbye!")
            break
        response = model.invoke(question)
        print("\nAI Response:")
        print(response.content)
    except Exception as e:
        print("\nError:", e)