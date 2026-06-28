from langgraph.graph import StateGraph, END

from graph.state import CustomerState

from graph.nodes import *


def router(state):

    return state["intent"]


builder = StateGraph(CustomerState)

builder.add_node(
    "classifier",
    classify_intent
)

builder.add_node(
    "memory",
    memory_agent
)

builder.add_node(
    "sales",
    sales_agent
)

builder.add_node(
    "technical",
    technical_agent
)

builder.add_node(
    "billing",
    billing_agent
)

builder.add_node(
    "account",
    account_agent
)

builder.add_node(
    "approval",
    human_approval
)

builder.add_node(
    "supervisor",
    supervisor
)

builder.set_entry_point(
    "classifier"
)

builder.add_conditional_edges(
    "classifier",
    router,
    {
        "memory": "memory",
        "sales": "sales",
        "technical": "technical",
        "billing": "billing",
        "account": "account"
    }
)

builder.add_edge(
    "sales",
    "approval"
)

builder.add_edge(
    "technical",
    "approval"
)

builder.add_edge(
    "billing",
    "approval"
)

builder.add_edge(
    "account",
    "approval"
)

builder.add_edge(
    "approval",
    "supervisor"
)

builder.add_edge(
    "memory",
    END
)

builder.add_edge(
    "supervisor",
    END
)

graph = builder.compile()