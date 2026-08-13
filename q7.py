from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
prompt = "Write a short creative story about a robot learning to cook."
temperatures = [0.1, 0.7, 1.2]
for temp in temperatures:
    print("\n==============================")
    print("Temperature:", temp)
    print("==============================")
    model = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=temp
    )
    response = model.invoke(prompt)
    print(response.content)