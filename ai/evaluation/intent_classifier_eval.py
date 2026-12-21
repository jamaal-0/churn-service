import os
from dotenv import load_dotenv
from langsmith import Client
from langsmith.evaluation import evaluate

from llm import LLM
from nodes.intent_classifier import IntentClassifier


load_dotenv()

# Initialise LangSmith
client = Client()

# Initialise classifier
llm = LLM()


intent_classifier = IntentClassifier(llm)


# ----------------------------------
# 1. Create evaluation dataset
# ----------------------------------

dataset_name = "intent-classifier-evaluation"

if not client.has_dataset(dataset_name=dataset_name):

    dataset = client.create_dataset(
        dataset_name=dataset_name,
        description="Dataset for evaluating intent classification"
    )

    examples = [

        # CUSTOMER INVESTIGATION
        {
            "inputs": {"Query": "Why is customer 102 likely to churn?"},
            "outputs": {
                "intent": "customer_investigation",
                "id": 102
            }
        },
        {
            "inputs": {"Query": "Investigate the churn probability of customer 45"},
            "outputs": {
                "intent": "customer_investigation",
                "id": 45
            }
        },
        {
            "inputs": {"Query": "Can you investigate customer 250?"},
            "outputs": {
                "intent": "customer_investigation",
                "id": 250
            }
        },
        {
            "inputs": {"Query": "Why are they likely to leave?"},
            "outputs": {
                "intent": "customer_investigation",
                "id": None
            }
        },

        # RETENTION STRATEGIES
        {
            "inputs": {"Query": "How can I reduce customer churn?"},
            "outputs": {
                "intent": "retention_strategies",
                "id": None
            }
        },
        {
            "inputs": {"Query": "What retention strategies should I implement?"},
            "outputs": {
                "intent": "retention_strategies",
                "id": None
            }
        },
        {
            "inputs": {"Query": "How can I improve customer loyalty?"},
            "outputs": {
                "intent": "retention_strategies",
                "id": None
            }
        },

        # GENERAL INFORMATION
        {
            "inputs": {"Query": "What is customer churn?"},
            "outputs": {
                "intent": "general_information",
                "id": None
            }
        },
        {
            "inputs": {"Query": "Explain the difference between churn and retention"},
            "outputs": {
                "intent": "general_information",
                "id": None
            }
        },
        {
            "inputs": {"Query": "What factors typically influence customer churn?"},
            "outputs": {
                "intent": "general_information",
                "id": None
            }
        },

        # OUT OF SCOPE
        {
            "inputs": {"Query": "What is the weather like in London?"},
            "outputs": {
                "intent": "out_of_scope",
                "id": None
            }
        },
        {
            "inputs": {"Query": "Can you recommend a good restaurant?"},
            "outputs": {
                "intent": "out_of_scope",
                "id": None
            }
        }
    ]

    client.create_examples(
        dataset_id=dataset.id,
        examples=examples
    )

 


# ----------------------------------
# 2. Target function
# ----------------------------------

def predict_intent(inputs: dict):

    state = {
        "Query": inputs["Query"]
    }

    result = intent_classifier.classify_intent(state)

    return {
        "intent": result["intent"],
        "id": result["ID"]
    }


# ----------------------------------
# 3. Custom evaluator
# ----------------------------------

def evaluate_intent(inputs, outputs, reference_outputs):

    intent_correct = (
        outputs["intent"] == reference_outputs["intent"]
    )

    id_correct = (
        outputs["id"] == reference_outputs["id"]
    )

    return [
        {
            "key": "intent_accuracy",
            "score": int(intent_correct)
        },
        {
            "key": "id_accuracy",
            "score": int(id_correct)
        }
    ]


# ----------------------------------
# 4. Run evaluation
# ----------------------------------

results = evaluate(
    predict_intent,
    data=dataset_name,
    evaluators=[evaluate_intent],
    experiment_prefix="intent-classifier"
)

print(results)