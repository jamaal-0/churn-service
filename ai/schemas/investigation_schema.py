from pydantic import BaseModel, Field


class CustomerInvestigation(BaseModel):

    customer_summary: str = Field(
        description="Summary of the relevant customer information."
    )

    findings: list[str] = Field(
        description="Evidence-based findings from the customer data."
    )

    churn_analysis: str = Field(
        description="Interpretation of the churn prediction and probability."
    )

    conclusion: str = Field(
        description="Direct answer to the user's initial query."
    )