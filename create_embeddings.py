from sentence_transformers import SentenceTransformer

file = open("documents/company_policy.txt", "r")
text = file.read()
file.close()

chunks = text.split("\n\n")

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

print("Number of chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)