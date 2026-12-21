from pydantic import BaseModel, Field
from typing import Literal

class IntentClassification(BaseModel):

    intent: Literal[
        "customer_investigation",
        "retention_strategies",
        "general_information",
        "out_of_scope"
    ]

    reasoning: str = Field(
        description="Brief explanation for the classification"
    )

    id: None | int = Field(default=None, description="Customer ID extracted from the user's query, if applicable. Otherwise null")