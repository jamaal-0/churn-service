from state import State
from llm import LLM
from ai.schemas.intent_schema import IntentClassification
from prompts import intent_prompt


class IntentClassifier():
    def __init__(self, llm:LLM):
        self. structured_llm = llm.with_structured_output(schema=IntentClassification)
        self.intent_chain = intent_prompt.prompt | self.structured_llm
        

    def classify_intent(self, state:State):
        query = state["Query"]
        result = self.intent_chain.invoke({'user_input':query})

        print(result.intent)
        print(result.reasoning)

        return{
            "intent":result.intent,
            "intent_reasoning":result.reasoning,
            'ID':result.id
            }
        

        









    