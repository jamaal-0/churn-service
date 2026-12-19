from langgraph.graph import StateGraph, START, END
from ai.state import State
from ai.nodes.input_validation import InputValidation


#node 1 -- input validation
def input_validation_node(State):
    input_validation = InputValidation()
    validation = input_validation.validate_input(State)
    State["is_valid"] = validation
    return State

#node 2 -- intent classifier
def intent_classifier_node(State):
    return State

def customer_investigation_node(State):
    pass

def general_knowledge_node(State):
    pass

def retention_strategies_node(State):
    pass

def intent_router(State):
    if State["intent"] == "customer_investigation":
        return "route_to_customer_investigation"
    elif State["intent"] == "general_knowledge":
        return "route_to_general_knowledge"
    else:
        return "route_to_retention_strategies"

def response_generation_node(State):
    pass

def final_answer_node(State):
    pass




graph = StateGraph(State)
# graph.add_node("input_validation", input_validation_node)
# graph.add_edge(START, "input_validation")

graph.add_node("intent_classifier", intent_classifier_node)
graph.add_edge(START, "intent_classifier")

graph.add_node("customer_investigation",customer_investigation_node)
graph.add_node("general_knowledge",general_knowledge_node)
graph.add_node("retention_strategies",retention_strategies_node)

graph.add_conditional_edges(
    "intent_classifier", intent_router,
    {
        "route_to_customer_investigation":"customer_investigation",
        "route_to_general_knowledge": "general_knowledge",
        "route_to_retention_strategies": "retention_strategies"
        })

graph.add_node("response_generation", response_generation_node)
graph.add_edge("customer_investigation", "response_generation")
graph.add_edge("general_knowledge", "response_generation")
graph.add_edge("retention_strategies", "response_generation")

graph.add_node("final_answer", final_answer_node)
graph.add_edge("response_generation","final_answer")

graph.add_edge("final_answer", END)


