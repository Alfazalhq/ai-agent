# AI Q&A Agent 🤖

An interactive AI agent built with LangGraph and Groq API that answers any question in real time.

## Tech Stack
- Python
- LangGraph — state graph architecture
- LangChain — LLM orchestration
- Groq API (LLaMA 3.3 70B) — AI brain

## Features
- Multi-turn question answering
- Stateful graph nodes
- Live CLI interface — just type and get answers

## How to Run

1. Clone the repo
   git clone https://github.com/Alfazalhq/ai-agent.git

2. Install dependencies
   pip install langgraph langchain-groq python-dotenv

3. Add your Groq API key in a .env file
   GROQ_API_KEY=your_key_here

4. Run the agent
   python agent.py
