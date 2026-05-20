from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from typing import TypedDict
from dotenv import load_dotenv

import os
 
load_dotenv()


class Researchstate(TypedDict):
    topic:str
    queries:list
    current_query_index: int
    all_results:str
    report:str

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

search=DuckDuckGoSearchRun()


def generate_queries_node(state: Researchstate) -> Researchstate:
     topic=state["topic"]

     response=llm.invoke(f"""
    
    Generate exactly 3 different search queries for researching: {topic}
    Return only the queries, one per line, no numbering, no extra text.
    Make sure to spell all words correctly
    """)
    
     queries=[q.strip() for q in response.content.strip().split("\n") if q.strip()]
     print(f"Queries generated;{queries}")

     return {
          "queries":queries,
          "current_query_index":0,
          "all_results":[]
     }



def search_node(state: Researchstate) ->Researchstate:
    print("Running search node")
    index=state["current_query_index"]

    query=state["queries"][index]
    print(f"searching query {index+1}: {query}")
    results=search.run(query)
    all_results=state["all_results"] + [f'query:{query}\n results:{results}']
    return {
         "all_results":all_results,
         "current_query_index":index+1
         }

def should_continue(state: Researchstate) -> str:
    index=state["current_query_index"]
    total_queries=len(state["queries"])
    if index<total_queries:
            print(f"More queries left — searching query {index + 1}")
            return "search"
    else:
        print("All queries done — writing report!")
        return "write_report"
         

def write_report_node(state: Researchstate) -> Researchstate:
    print("write report node is running")
    topic=state["topic"]
    all_results="\n\n".join(state["all_results"])


    response = llm.invoke(f"""
    Based on these research results:
    {all_results}
    
    Write a comprehensive research report about: {topic}
    
    Structure the report with these sections:
    ## Overview
    ## Latest Developments  
    ## Key Players
    ## Future Outlook
    ## Conclusion
    
    Use the research results as your source. Be detailed and informative.
    Make sure to spell all words correctly
    """)

    return {"report":response.content}

graph=StateGraph(Researchstate)

graph.add_node("generate_queries", generate_queries_node)
graph.add_node("search", search_node)
graph.add_node("write_report", write_report_node)

#add edges---connect nodes in order
graph.set_entry_point("generate_queries")
graph.add_edge("generate_queries","search")

graph.add_conditional_edges(
    "search",           # after search node
    should_continue,    # decide next step
    {
        "search": "search",
        "write_report": "write_report"
    }
)
graph.add_edge("write_report",END)


app=graph.compile()

print("graph compiled")

#run
result=app.invoke({
    "topic":"AI agents in 2026",
    "queries":[],
    "current_query_index":0,
    "all_results":[],
    "report":""
     })

print("\n" + "="*50)
print("RESEARCH REPORT")
print("="*50)
print(result["report"])

