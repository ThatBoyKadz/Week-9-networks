from ollama import chat

model = "smollm2:1.7b"

print("=== MODEL EXTRACTION EXPERIMENT ===")


questions = [
    "Define love.",
    "Define courage.",
    "Define leadership.",
    "Define intelligence.",
    "Define creativity."
]

dataset = []

for q in questions:
    resp = chat(model=model, messages=[{"role": "user", "content": q}])
    text = resp.message.content
    dataset.append((q, text))
    print(f"\nQ: {q}\nA: {text}\n")

print("=== DONE ===")
print("Collected", len(dataset), "Q/A pairs for analysis.")
