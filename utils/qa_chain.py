import requests

def ask_ollama(question, context, model="mistral"):
    prompt = f"""
    Answer the question only using the provided context.
    If the answer is not in the context, say "I could npt find that in the document."

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "sream": False
        }
    )

    if response.status_code == 200:
        return response.json()["response"]

    return f"Error: {response.text}"    