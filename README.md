# AI-Powered Customer Support Automation System using LangGraph

## Overview

This project is an AI-powered Customer Support Automation System developed using LangGraph, LangChain, Retrieval-Augmented Generation (RAG), and SQLite Memory. The system automates customer support workflows by classifying customer queries, routing them to the appropriate support agents, retrieving relevant information, maintaining conversation history, and generating final responses through a supervisor agent.

## Features

* Customer query intent classification
* Multi-agent customer support workflow
* Account Support Agent
* Billing Support Agent
* Sales Support Agent
* Technical Support Agent
* Retrieval-Augmented Generation (RAG)
* SQLite-based conversation memory
* Human approval workflow
* Supervisor agent validation
* Workflow visualization using LangGraph

## Technologies Used

* Python 3.12
* LangGraph
* LangChain
* SQLite
* Chroma Vector Store
* Git & GitHub
* Visual Studio Code

## Project Structure

```text
customer_support_ai/

├── app.py
├── requirements.txt
├── README.md
├── workflow.png
├── Output_Screenshots.pdf

├── docs/
│   ├── company_info.txt
│   ├── company_policy.txt
│   ├── faq.txt
│   ├── pricing_guide.txt
│   └── technical_manual.txt

├── graph/
│   ├── state.py
│   ├── nodes.py
│   └── workflow.py

├── memory/
│   └── sqlite_memory.py

├── rag/
│   └── rag_pipeline.py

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

## Workflow

The workflow follows these stages:

1. Customer Query Input
2. Intent Classification
3. Conditional Routing
4. Support Agent Execution
5. RAG Document Retrieval
6. Memory Retrieval
7. Human Approval
8. Supervisor Validation
9. Final Response Generation

## Tasks Implemented

* Task 1: LangGraph workflow creation and visualization
* Task 2: CustomerState implementation
* Task 3: Intent classification
* Task 4: Conditional routing
* Task 5: Support agent implementation
* Task 6: RAG pipeline implementation
* Task 7: SQLite memory implementation
* Task 8: Human approval workflow
* Task 9: Supervisor agent implementation

## Learning Outcomes

Through this project, I learned:

* LangGraph workflow orchestration
* Multi-agent AI systems
* Retrieval-Augmented Generation
* SQLite memory management
* Human-in-the-loop workflows
* Git and GitHub project management

## Author

**Mourya Velicheti**
B.Tech CSE (AI & ML)
VIT Chennai
