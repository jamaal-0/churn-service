# Customer investigation node
# Query the csv file using the customer identifier to obtain their data
# Pass that data to the api to obtain the churn prediction and probability 
# Combine the data + the prediction + query into the prompt template
# Pass the prompt and the schema to the llm to obtain an answer in a standardised format 

from utils import get_data, call_churn_api
from prompts import investigation_prompt
from schemas.investigation_schema import CustomerInvestigation
from llm import LLM
from state import State


class CustomerInvestigation():
    def __init__(self, llm:LLM):
        self.structured_llm = llm.with_structured_output(schema=CustomerInvestigation)
        self.intent_chain = investigation_prompt.customer_investigation_prompt | self.structured_llm
        

    def investigate(self, state:State):
        #Combine the data + the prediction + query into the prompt template
        customer_data = get_data(ID=state['ID'])
        response = call_churn_api(customer_data=customer_data)
        proba = response['churn_probability']
        pred = response['churn_prediction']


        result = self.intent_chain.invoke({
            'initial_query':state['Query'],
            'customer_id':state['ID'],
            'customer_data':customer_data,
            'churn_prediction':pred,
            'churn_probability':proba
            })

        
        return result


    

