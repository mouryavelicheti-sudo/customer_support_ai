from graph.nodes import classify_intent

state = {
    "query": "I forgot my account password"
}

result = classify_intent(state)

print("\n")
print("=" * 60)
print("TASK 3 - INTENT CLASSIFICATION")
print("=" * 60)

print("\nCustomer Query:")
print(state["query"])

print("\nDetected Intent:")
print(result["intent"])

print("\n")
print("=" * 60)
print("TASK 3 COMPLETED")
print("=" * 60)