import os
from dotenv import load_dotenv
from openai import OpenAI
import time

load_dotenv()

start = time.perf_counter()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    
)

response = client.chat.completions.create(
    model="gemini-4-hydrogen",
    reasoning_effort="low",
    messages=[
    {
        "role": "system",
        "content": "You are a  Python Mentor. Answer in 50 words"
    },
    {
        "role": "user",
        "content": "What is a Python decorator?"
    }
]
)

# print(response)

end = time.perf_counter()

print(response.choices[0].message.content)
print("Total tokens:", response.usage.total_tokens)
print(f"Latency: {end - start:.2f} seconds")
