from memory.sqlite_memory import *
from rag.rag_pipeline import *

def format_docs(docs):

    if not docs:
        return "No relevant information found."

    return "\n\n".join(docs)

def classify_intent(state):

    q = state["query"].lower()

    if "previous" in q:
        state["intent"] = "memory"

    elif any(x in q for x in
             ["price", "pricing", "subscription", "plan"]):

        state["intent"] = "sales"

    elif any(x in q for x in
             ["error", "crash", "upload",
              "login", "installation"]):

        state["intent"] = "technical"

    elif any(x in q for x in
             ["refund", "payment",
              "invoice", "billing"]):

        state["intent"] = "billing"

    else:
        state["intent"] = "account"

    return state


def memory_agent(state):

    previous = get_previous_issue(
        state["customer_name"]
    )

    state["final_response"] = f"""
==================================================
            CUSTOMER HISTORY
==================================================

Customer : {state["customer_name"]}

Previous Support Issue:

{previous}

==================================================
"""

    return state

def sales_agent(state):

    docs = retrieve(state["query"])

    state["retrieved_docs"] = docs

    state["agent_response"] = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 SALES SUPPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━

{format_docs(docs)}
"""

    return state


def technical_agent(state):

    docs = retrieve(state["query"])

    state["retrieved_docs"] = docs

    state["agent_response"] = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━
🛠 TECHNICAL SUPPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━

{format_docs(docs)}
"""

    return state

def billing_agent(state):

    docs = retrieve(state["query"])

    state["retrieved_docs"] = docs

    state["agent_response"] = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━
💳 BILLING SUPPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━

{format_docs(docs)}
"""

    return state

def account_agent(state):

    docs = retrieve(state["query"])

    state["retrieved_docs"] = docs

    state["agent_response"] = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━
🔐 ACCOUNT SUPPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━

{format_docs(docs)}
"""

    return state


def human_approval(state):

    high_risk = [
        "refund",
        "cancel",
        "close account",
        "compensation",
        "management"
    ]

    q = state["query"].lower()

    if any(x in q for x in high_risk):

        state["approval_required"] = True

        ans = input(
            "Supervisor approve? (yes/no): "
        )

        state["approval_status"] = ans

    else:

        state["approval_required"] = False

        state["approval_status"] = "yes"

    return state


def supervisor(state):

    if state["approval_status"] == "yes":

        state["final_response"] = f"""

==================================================
        ABC TECHNOLOGIES CUSTOMER SUPPORT
==================================================

Status : APPROVED

{state["agent_response"]}

Thank you for contacting
ABC Technologies India Pvt Ltd.

==================================================
"""

    else:

        state["final_response"] = """

==================================================
        ABC TECHNOLOGIES CUSTOMER SUPPORT
==================================================

Status : REJECTED

Your request was not approved by the supervisor.

==================================================
"""

    save_memory(
        state["customer_name"],
        state["query"]
    )

    return state