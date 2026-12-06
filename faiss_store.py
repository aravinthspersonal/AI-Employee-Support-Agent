import faiss
from sentence_transformers import SentenceTransformer

# Read document
file = open("documents/company_policy.txt", "r")
text = file.read()
file.close()

# Split into chunks
chunks = text.split("\n\n")

# Create embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(chunks)

# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

# Add embeddings to FAISS
index.add(embeddings)

print("FAISS index created")
print("Number of vectors:", index.ntotal)