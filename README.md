# AI Research Agent 🔍

A research agent built with LangGraph that autonomously generates 
search queries, searches the web and writes a structured research report.

Unlike basic LangChain agents, LangGraph gives full control over 
the flow and steps taken by the agent.

---

## Why LangGraph?

With basic agents you have zero control over what happens between 
start and finish. LangGraph lets you design the exact flow like a 
flowchart — what happens at each step, which path to take, when to loop.

---

## Core LangGraph Concepts Used

**State — Shared Memory:**
```python
class ResearchState(TypedDict):
    topic: str
    queries: list
    current_query_index: int
    all_results: list
    report: str
```
State is a shared notebook that travels through every node.
Each node reads what it needs and writes what it produces.
TypedDict defines the exact structure — prevents mistakes.

**Nodes — Functions that process state:**
- `generate_queries` — LLM generates 3 search queries
- `search` — searches web for current query
- `write_report` — LLM writes final structured report

**Edges — Connect nodes in order:**
- Normal edge → always go from A to B
- Conditional edge → decide based on condition

---

## How it Works
You give a topic
↓
Generate Queries Node
→ LLM generates 3 different search queries
  ↓
Search Node (runs 3 times)
→ searches each query one by one
→ collects all results
  ↓
  Conditional Edge
→ more queries? → search again
→ all done? → write report
  ↓
Write Report Node
→ LLM reads all collected results
→ writes structured markdown report
  ↓
END → return final report

---

## Why 3 Queries?

Single query gives one perspective.
3 different queries give 3 different angles:
Topic: "AI agents in 2026"
Query 1: "AI agents 2026 market trends"
Query 2: "AI agents role in customer service 2026"
Query 3: "Emerging technologies for AI agents 2026"

Combined results → deeper, wider, more comprehensive report.

---

## Report Structure

Every report includes:
- Overview
- Latest Developments
- Key Players
- Future Outlook
- Conclusion

---

## Tech Stack
- **LangGraph** — agent flow control
- **LangChain** — LLM interface
- **Groq (Llama 3.3)** — LLM brain
- **DuckDuckGo** — free web search
- **python-dotenv** — API key management

---

## Run Locally

**Step 1 — Clone:**
```bash
git clone https://github.com/Uday1vADDE/research-agent.git
cd research-agent
```

**Step 2 — Install:**
```bash
pip install -r requirements.txt
```

**Step 3 — Create .env:**
GROQ_API_KEY=your-groq-key-here
**Step 4 — Run:**
```bash
python research_agent.py
```

**Step 5 — Change topic:**
```python
result = app.invoke({
    "topic": "your topic here",  # ← change this
    ...
})
```

---

## What I Learned
- How LangGraph gives flow control over agents
- Difference between LangChain chains and LangGraph
- How state travels through nodes as shared memory
- How conditional edges create dynamic loops
- Why multiple search queries give better research results
- How to combine web search + LLM to produce research reports
