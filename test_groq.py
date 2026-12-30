import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

key = os.getenv("GROQ_API_KEY", "").strip()

print("API key found:", bool(key))
print("Correct format:", key.startswith("gsk_"))

if not key:
    print("API key missing!")
    exit()

client = Groq(api_key=key)

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": "What is AI?"
            }
        ]
    )

    print("\nSHANKAR AI RESPONSE:")
    print(response.choices[0].message.content)

except Exception as e:
    print("ERROR:", e)