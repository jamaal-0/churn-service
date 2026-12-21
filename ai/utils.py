import pandas as pd
import requests

# #turn this into a utils function 
# def get_data(ID):
#     #Query the csv file using the customer identifier to obtain their data
#     data = pd.read_csv('data/customer_data.csv')
#     customer_data = data[data['ID']==ID]

#     return customer_data
# #turn this into a utils function
# def call_churn_api():
#     #Pass that data to the api to obtain the churn prediction and probability
#     pass




API_URL = "http://YOUR_ALB_URL/prediction/single"



def get_data(ID: int) -> dict:
    """
    Retrieve a customer's features from the customer CSV using their ID.
    """

    # Load customer dataset
    data = pd.read_csv("data/customer_data.csv")

    # Find customer
    customer = data[data["ID"] == ID]

    # Check customer exists
    if customer.empty:
        raise ValueError(f"Customer with ID {ID} not found.")

    # Convert customer record into a dictionary
    customer_data = customer.iloc[0].to_dict()

    # Remove ID because it is not a model feature
    customer_data.pop("ID", None)

    # # Remove target column if present
    # customer_data.pop("Churn", None)

    return customer_data


def call_churn_api(customer_data: dict) -> dict:
    """
    Send customer features to the churn prediction API.
    """

    # Call single prediction endpoint
    response = requests.post(
        API_URL,
        json=customer_data,
        timeout=30
    )

    # Raise exception if API returns an error
    response.raise_for_status()

    # Extract prediction response
    prediction = response.json()

    return {
        "churn_prediction": prediction["churn_prediction"],
        "churn_probability": prediction["churn_probability"]
    }