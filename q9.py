from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(
    model="llama-3.1-8b-instant"
)
def explain_topic(topic):
    prompt = f"""
Explain the following topic: {topic}
Give the answer in exactly this format:
Definition:
Write a short and simple definition.
Key Points:
1. First key point
2. Second key point
3. Third key point
Real-Life Example:
Give one simple real-life example.
"""
    response = model.invoke(prompt)
    return response.content
result = explain_topic("Machine Learning")
print(result)