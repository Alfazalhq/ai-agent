import warnings
warnings.filterwarnings("ignore")

from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from typing import TypedDict


# Your Groq API key
import os
from dotenv import load_dotenv
load_dotenv()

# AI Model
llm = ChatGroq(model="llama-3.3-70b-versatile")

# Agent memory/state
class AgentState(TypedDict):
    question: str
    answer: str

# The agent's brain
def answer_question(state: AgentState):
    response = llm.invoke(state["question"])
    return {"answer": response.content}

# Build the graph
graph = StateGraph(AgentState)
graph.add_node("answer", answer_question)
graph.set_entry_point("answer")
graph.add_edge("answer", END)
agent = graph.compile()

# Run it interactively
while True:
    question = input("\nAsk anything (or type 'exit' to quit): ")
    if question.lower() == "exit":
        break
    result = agent.invoke({"question": question, "answer": ""})
    print("\nAnswer:", result["answer"])