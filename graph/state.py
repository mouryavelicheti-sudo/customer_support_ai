from typing import TypedDict, List


class CustomerState(TypedDict):

    customer_name: str

    query: str

    intent: str

    retrieved_docs: List[str]

    memory: List[str]

    approval_required: bool

    approval_status: str

    agent_response: str

    final_response: str