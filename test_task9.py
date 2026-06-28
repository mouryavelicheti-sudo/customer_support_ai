from graph.nodes import supervisor

state = {
    "customer_name": "Vishnu",
    "query": "I need a refund",
    "approval_status": "yes",
    "agent_response": "Refund approved",
    "final_response": ""
}

result = supervisor(state)

print("\n")
print("=" * 60)
print("TASK 9 - SUPERVISOR AGENT")
print("=" * 60)

print("\nCustomer Name:")
print(state["customer_name"])

print("\nCustomer Query:")
print(state["query"])

print("\nApproval Status:")
print(state["approval_status"])

print("\nAgent Response:")
print(state["agent_response"])

print("\nFinal Response:")
print(result["final_response"])

print("\n")
print("=" * 60)
print("TASK 9 COMPLETED")
print("=" * 60)