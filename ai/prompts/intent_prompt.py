from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an intent classification assistant.

        Classify the user's query into one of these categories:

        - customer_investigation
        - general_information
        - retention_strategies
        - out_of_scope

        Extract the customer ID when one is present in the query. 
        customer IDs should only be extracted when they are explicitly present in the query. You should never infer or invent an ID.
        Return your classification using the provided structured output schema.
        """
    ),
    (
        "human",
        "{user_input}"
    )
])