file = open("documents/company_policy.txt", "r")

text = file.read()

file.close()

chunks = text.split("\n\n")

for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)