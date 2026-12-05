# RefundFlow AI
### AI-Powered Course Refund Automation

## Project Overview

RefundFlow AI is an AI-powered conversational agent designed to automate course refund management for online learning platforms.

The solution enables students to interact with an AI agent using natural language to check refund eligibility, submit refund requests, and track refund status.

The agent interacts with backend services and databases through function tools to retrieve student information, validate refund policies, and manage refund requests.

## Business Problem

Online learning platforms often handle refund requests manually, requiring customer support teams to verify student details, retrieve course enrollment information, evaluate refund eligibility, and process requests.

This creates repetitive operational work, delays in responding to students, and potential inconsistencies in refund policy enforcement.

## Proposed Solution

RefundFlow AI automates the refund request lifecycle through an intelligent conversational interface.

The agent can:
- Identify students using their registered email.
- Retrieve enrolled courses.
- Check refund eligibility based on predefined business rules.
- Collect refund reasons and confirm refund amounts.
- Submit and record refund requests.
- Retrieve refund request status.

## Key Business Rule

The initial implementation follows two refund eligibility conditions:

- Course purchased within the last 7 days.
- Course completion below 20%.

Both conditions must be satisfied to qualify for a full refund.

## Key Capabilities

- Conversational AI interaction.
- AI agent orchestration and tool calling.
- Backend function integration.
- Database connectivity and data retrieval.
- Business rule validation.
- Refund request management.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Agent Framework | Google ADK |
| LLM | OpenAI GPT-4o mini |
| Database | SQLite |
| Interface | ADK Web |
| Version Control | GitHub |

## Project Objective

The objective is to demonstrate how Agentic AI can automate a real-world business workflow by combining LLM-powered reasoning, function calling, backend integrations, and deterministic business logic.

**Note:** The initial version will simulate refund request processing without integrating with an actual payment gateway.