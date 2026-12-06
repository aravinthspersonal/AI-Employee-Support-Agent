import os
import faiss
from sentence_transformers import SentenceTransformer
from google import genai

# Read document
file = open("documents/company_policy.txt", "r")
text = file.read()
file.close()

# Split document into chunks
chunks = text.split("\n\n")

# Create embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(chunks)

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# Get user question
question = input("Ask a question: ")

# Convert question into embedding
question_embedding = model.encode([question])

# Search for the most relevant chunk
distance, result = index.search(question_embedding, k=1)

best_chunk = chunks[result[0][0]]

print("\nRetrieved information:")
print(best_chunk)

# Connect to Gemini
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

# Create prompt
prompt = f"""
You are an employee support assistant.

Use ONLY the following company policy information to answer the question.

Company policy:
{best_chunk}

Employee question:
{question}

Give a clear and concise answer.
"""

# Ask Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print("\nAI Answer:")
print(response.text)