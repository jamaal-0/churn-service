import os
import sys
import subprocess
import argparse


def get_database_uri():
    """
    Construct the PostgreSQL connection URI
    using environment variables.
    """

    required_variables = [
        "DB_USERNAME",
        "DB_PASSWORD",
        "DB_HOST",
        "DB_NAME"
    ]

    for variable in required_variables:
        if not os.getenv(variable):
            raise ValueError(
                f"Missing environment variable: {variable}"
            )

    username = os.environ["DB_USERNAME"]
    password = os.environ["DB_PASSWORD"]
    host = os.environ["DB_HOST"]
    port = os.getenv("DB_PORT", "5432")
    database = os.environ["DB_NAME"]

    #the database password can contain special characters so this needs to be handled accordingly using sqlalchemy
    
    return (
        f"postgresql+psycopg2://{username}:{password}"
        f"@{host}:{port}/{database}"
    )


def prepare_database():
    """
    Initialise or upgrade the MLflow database schema.
    """

    database_uri = get_database_uri()

    print("Preparing MLflow database...")

    subprocess.run(
        [
            "mlflow",
            "db",
            "upgrade",
            database_uri
        ],
        check=True
    )

    print("MLflow database preparation complete.")


def start_server():
    """
    Start the MLflow tracking server.
    """

    database_uri = get_database_uri()

    artifact_destination = os.getenv(
        "MLFLOW_ARTIFACTS_DESTINATION"
    )

    if not artifact_destination:
        raise ValueError(
            "Missing MLFLOW_ARTIFACTS_DESTINATION"
        )

    port = os.getenv("MLFLOW_PORT", "5000")

    print("Starting MLflow tracking server...")

    command = [
        "mlflow",
        "server",
        "--backend-store-uri",
        database_uri,
        "--artifacts-destination",
        artifact_destination,
        "--host",
        "0.0.0.0",
        "--port",
        port
    ]

    os.execvp(command[0], command)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "mode",
        choices=["prepare", "server"],
        help="Execution mode"
    )

    args = parser.parse_args()

    if args.mode == "prepare":
        prepare_database()

    elif args.mode == "server":
        start_server()


if __name__ == "__main__":
    main()