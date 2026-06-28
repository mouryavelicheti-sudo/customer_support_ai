# AI-Powered Customer Support Automation System using LangGraph

## Project Description

This project is an AI-powered Customer Support Automation System developed using **LangGraph**, **LangChain**, **RAG (Retrieval-Augmented Generation)**, and **SQLite Memory**. The main objective of this project is to automate customer support by identifying customer queries, routing them to the appropriate support agent, retrieving relevant information, and generating suitable responses.

The system uses a workflow-based architecture where customer queries pass through multiple stages such as intent classification, document retrieval, memory retrieval, human approval, and supervisor validation.

---

## Objectives

* To automate customer support operations using AI agents.
* To implement workflow orchestration using LangGraph.
* To classify customer queries based on their intent.
* To retrieve relevant information using RAG.
* To store and retrieve previous customer interactions using SQLite.
* To implement a human approval mechanism for sensitive requests.
* To generate final validated responses using a supervisor agent.

---

## Technologies Used

* Python 3.12
* LangGraph
* LangChain
* SQLite
* Retrieval-Augmented Generation (RAG)
* Chroma Vector Database
* Git & GitHub
* Visual Studio Code

---

## Project Structure

```text
customer_support_ai/

├── app.py
├── requirements.txt
├── README.md
├── workflow.png

├── graph/
│   ├── state.py
│   ├── nodes.py
│   └── workflow.py

├── memory/
│   └── sqlite_memory.py

├── rag/
│   ├── rag_pipeline.py
│   └── knowledge_base.txt

├── test_task1.py
├── test_task2.py
├── test_task3.py
├── test_task4.py
├── test_task5.py
├── test_task6.py
├── test_task7.py
├── test_task8.py
└── test_task9.py
```

---

## Workflow

The workflow of the system is implemented using LangGraph. The customer query passes through the following stages:

1. Intent Classification
2. Conditional Routing
3. Specialized Agent Processing
4. Document Retrieval (RAG)
5. Memory Retrieval
6. Human Approval
7. Supervisor Validation
8. Final Response Generation

---

## Features

* Intent Classification
* Conditional Routing
* Account Support Agent
* Billing Support Agent
* Sales Support Agent
* Technical Support Agent
* Retrieval-Augmented Generation
* SQLite Conversation Memory
* Human-in-the-Loop Approval
* Supervisor Agent
* Workflow Visualization

---

## Tasks Implemented

### Task 1

Generated the LangGraph workflow diagram.

### Task 2

Created the CustomerState using TypedDict.

### Task 3

Implemented customer query intent classification.

### Task 4

Implemented conditional routing based on detected intent.

### Task 5

Implemented specialized customer support agents.

### Task 6

Implemented Retrieval-Augmented Generation (RAG).

### Task 7

Implemented SQLite memory for storing previous customer interactions.

### Task 8

Implemented Human-in-the-Loop approval mechanism.

### Task 9

Implemented Supervisor Agent for final response generation.

---

## Sample Execution

```text
Customer Name: David

Customer Query:
I forgot my account password

Detected Intent:
Account

Response:
Go to:
Settings → Account → Reset Password

Approval Status:
Approved

Final Response:
Your request has been processed successfully.
```

---

## Learning Outcomes

Through this project, I learned:

* LangGraph workflow development
* State management using TypedDict
* Conditional graph routing
* Multi-agent systems
* Retrieval-Augmented Generation
* SQLite database integration
* Human approval workflows
* Supervisor agent architecture
* Git and GitHub project management

---

## Conclusion

This project demonstrates how AI agents, workflow orchestration, retrieval systems, and memory management can be integrated to build an intelligent customer support automation system. It helped me gain practical experience in LangGraph, LangChain, RAG, and multi-agent architectures.

---

## Author

**Name:** Mourya Velicheti
**Course:** B.Tech CSE (AI & ML)
**Institution:** VIT Chennai

---