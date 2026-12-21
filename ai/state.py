from typing import TypedDict
from schemas.investigation_schema import CustomerInvestigation


class State(TypedDict):
    Query: str

    intent: str
    intent_reasoning: str
    ID: int

    investigation: CustomerInvestigation | None
    