from graph.workflow import graph

graph_png = graph.get_graph().draw_mermaid_png()

with open("workflow.png", "wb") as f:
    f.write(graph_png)

print("Workflow diagram saved as workflow.png")
print("\nTASK 1 COMPLETED")