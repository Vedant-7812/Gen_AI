from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(
    model="llama-3.1-8b-instant"
)
print("Chatbot started!")
print("Type 'exit' to stop.")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break
    try:
        response = model.invoke(user_input)
        print("Bot:", response.content)
    except Exception as e:
        print("Error:", e)