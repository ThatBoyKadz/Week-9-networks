from ollama import chat

resp = chat(
    model="smollm2:1.7b",
    messages=[{"role": "user", "content": "Hello! Tell me one fun fact."}]
)

print(resp.message.content)
