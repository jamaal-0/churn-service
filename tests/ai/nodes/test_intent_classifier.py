from unittest.mock import Mock
from ai.nodes.intent_classifier import IntentClassifier
import pytest


def test_classify_intent_returns_correct_output():

    classifier = IntentClassifier.__new__(IntentClassifier)

    mock_result = Mock()
    mock_result.intent = "customer_investigation"
    mock_result.reasoning = "The user is asking to investigate a customer."

    classifier.intent_chain = Mock()
    classifier.intent_chain.invoke.return_value = mock_result

    state = {
        "Query": "Investigate customer 123",
    }

    result = classifier.classify_intent(state)

    assert result["intent"] == "customer_investigation"
    assert result["reasoning"] == "The user is asking to investigate a customer."

def test_classify_intent_passes_query_to_llm():

    classifier = IntentClassifier.__new__(IntentClassifier)

    mock_result = Mock()
    mock_result.intent = "general_knowledge"
    mock_result.reasoning = "General question."

    classifier.intent_chain = Mock()
    classifier.intent_chain.invoke.return_value = mock_result

    state = {
        "Query": "What is customer churn?"
    }

    classifier.classify_intent(state)

    classifier.intent_chain.invoke.assert_called_once_with({
        "user_input": "What is customer churn?"
    })




def test_classify_intent_handles_llm_failure():

    classifier = IntentClassifier.__new__(IntentClassifier)

    classifier.intent_chain = Mock()

    classifier.intent_chain.invoke.side_effect = Exception(
        "LLM API unavailable"
    )

    state = {
        "Query": "Investigate customer 123"
    }

    with pytest.raises(Exception, match="LLM API unavailable"):
        classifier.classify_intent(state)

        