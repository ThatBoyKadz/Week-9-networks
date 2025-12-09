from ollama import chat

model = "smollm2:1.7b"   # change if using a different model

resp = chat(
    model=model,
    messages=[{"role": "user", "content": "Give me a random fun fact."}]
)

print("\n=== MODEL RESPONSE ===")
print(resp.message.content)
