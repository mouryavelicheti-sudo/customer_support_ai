from rag.rag_pipeline import retrieve

query = "pricing plans"

docs = retrieve(query)
docs = list(dict.fromkeys(docs))

print("\n")
print("=" * 60)
print("TASK 6 - RAG DOCUMENT RETRIEVAL")
print("=" * 60)

print("\nQuery:")
print(query)

print("\nRetrieved Documents:")

for i, doc in enumerate(docs, 1):
    print("\n" + "-" * 40)
    print(f"Document {i}")
    print("-" * 40)
    print(doc)

print("\n")
print("=" * 60)
print("TASK 6 COMPLETED")
print("=" * 60)