import os
from typing import TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


class AgentState(TypedDict):
    days_left: int #number of days left for exams
    number_of_subjects: int #number if subjects
    planner: str

def planner_node(state: AgentState):
    prompt =f"your jon is to make a realistic schedule for a student who has {state['days_left']} days left for exams and {state['number_of_subjects']} subjects"   
    response = llm.invoke(prompt)
    return {"planner": response.content}
    
workflow = StateGraph(AgentState)
workflow.add_node("planner", planner_node)
workflow.set_entry_point("planner")
workflow.add_edge("planner", END)

app = workflow.compile()

if __name__ == "__main__":
    user_input = input("Enter number of days left for exams: ")
    user_input2 = input("Enter number of subjects: ")
    final_state = app.invoke({"days_left": user_input, "number_of_subjects": user_input2})
    print(final_state["planner"])