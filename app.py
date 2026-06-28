from graph.workflow import graph


while True:

    name = input(
        "\nCustomer Name: "
    )

    query = input(
        "Query: "
    )

    if query == "exit":
        break

    result = graph.invoke(
        {
            "customer_name": name,
            "query": query,
            "intent": "",
            "retrieved_docs": [],
            "memory": [],
            "approval_required": False,
            "approval_status": "",
            "agent_response": "",
            "final_response": ""
        }
    )
    print()
    print(result["final_response"])
    print()