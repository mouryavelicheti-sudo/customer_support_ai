from graph.nodes import human_approval

state = {
    "query": "I need refund"
}

result = human_approval(state)

print("\n")
print("=" * 60)
print("TASK 8 - HUMAN APPROVAL")
print("=" * 60)

print("\nCustomer Request:")
print(state["query"])

print("\nApproval Required:")
print(result["approval_required"])

print("\nApproval Status:")
print(result["approval_status"])

print("\n")
print("=" * 60)
print("TASK 8 COMPLETED")
print("=" * 60)