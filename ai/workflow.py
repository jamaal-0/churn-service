from langgraph.graph import StateGraph, START, END
from ai.state import State
from llm import LLM
from ai.nodes.input_validation import InputValidation
from nodes.intent_classifier import IntentClassifier
from nodes.customer_investigation import CustomerInvestigation

#initialise the llm
llm = LLM()

#initialise intent classifier
intent_classifier = IntentClassifier(llm)

#init customer investifation
customer_investigator = CustomerInvestigation(llm)

#init general knowdldge 

#init retention stratgies

#node 1 -- input validation
# def input_validation_node(State):
#     input_validation = InputValidation()
#     validation = input_validation.validate_input(State)
#     State["is_valid"] = validation
#     return State


#node 2 -- intent classifier
def intent_classifier_node(state: State):
    state_update = intent_classifier.classify_intent(state)
    return {
        "intent": state_update["intent"],
        "intent_reasoning": state_update["intent_reasoning"],
        "ID": state_update["ID"]
    }


def customer_investigation_node(state:State):
    state_update = customer_investigator.investigate(state)
    
    return {"investigation": state_update}


def general_knowledge_node(state:State):
    #simple RAG 
    pass


def retention_strategies_node(state:State):
    pass

def intent_router(State):
    if State["intent"] == "customer_investigation":
        return "route_to_customer_investigation"
    elif State["intent"] == "general_knowledge":
        return "route_to_general_knowledge"
    elif State["intent"] == "retention_strategies":
        return "route_to_retention_strategies"
    else:
        return "route_to_out_of_scope"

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
        "route_to_retention_strategies": "retention_strategies",
        "route_to_out_of_scope": END
        })

graph.add_node("response_generation", response_generation_node)
graph.add_edge("customer_investigation", "response_generation")
graph.add_edge("general_knowledge", "response_generation")
graph.add_edge("retention_strategies", "response_generation")

graph.add_node("final_answer", final_answer_node)
graph.add_edge("response_generation","final_answer")

graph.add_edge("final_answer", END)


