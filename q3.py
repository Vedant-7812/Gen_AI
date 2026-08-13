from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="llama-3.1-8b-instant"
)

response = model.invoke(
    "Introduce yourself in 3 sentences."
)

print(response.content)