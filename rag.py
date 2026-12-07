import os
import time
import faiss
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai
from google.genai import errors

load_dotenv()

with open("documents/company_policy.txt", "r", encoding="utf-8") as file:
    text = file.read()

chunks = [c.strip() for c in text.split("\n\n") if c.strip()]

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

MODEL_NAME = "gemini-3.5-flash-lite"
MAX_RETRIES = 2


def ask_rag(question):

    question_embedding = model.encode([question])

    distance, result = index.search(
        question_embedding,
        k=1
    )

    best_chunk = chunks[result[0][0]]

    prompt = f"""
You are an employee support assistant.

Use ONLY the company policy information below.

Company policy:
{best_chunk}

Employee question:
{question}

Give a clear and concise answer.
"""

    for attempt in range(MAX_RETRIES):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )
            return response.text

        except errors.ServerError as e:
            print(f"Gemini server error (attempt {attempt + 1}/{MAX_RETRIES}): {e}")
            if attempt < MAX_RETRIES - 1:
                time.sleep(1)

    # Gemini still busy: fall back to the retrieved policy text
    return (
        "The AI service is busy right now, so here is the most relevant "
        "policy text I found:\n\n" + best_chunk
    )