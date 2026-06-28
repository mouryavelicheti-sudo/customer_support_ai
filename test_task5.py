from graph.nodes import sales_agent

state = {
    "query": "pricing plans",
    "retrieved_docs": []
}

result = sales_agent(state)

print("\n" + "=" * 60)
print("TASK 5 - SALES AGENT")
print("=" * 60)

print("\nQuery:")
print(result["query"])

print("\nRetrieved Documents:")
docs = list(dict.fromkeys(result["retrieved_docs"]))

for i, doc in enumerate(docs, 1):
    print(f"\nDocument {i}")
    print("-" * 40)
    print(doc)

print("\nAgent Response:")
print(result["agent_response"])

print("\n" + "=" * 60)
print("TASK 5 COMPLETED")
print("=" * 60)