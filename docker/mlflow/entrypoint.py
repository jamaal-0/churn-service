import os
import argparse
import subprocess
from urllib.parse import quote_plus

def get_backend_store_uri():
    """
    Construct the MLflow backend database URI.
    """

    db_host = os.getenv("DB_HOST")
    db_name = os.getenv("DB_NAME")
    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")

    if not all([db_host, db_name, db_user, db_password]):
        raise ValueError("Missing database environment variables")

    return (
        f"postgresql+psycopg2://{quote_plus(db_user)}:"
        f"{quote_plus(db_password)}@{db_host}:5432/{db_name}"
    )


def prepare_database():
    """
    Initialise or upgrade the MLflow database schema.
    """

    backend_store_uri = get_backend_store_uri()

    print("Preparing MLflow database...")

    subprocess.run(
        [
            "mlflow",
            "db",
            "upgrade",
            backend_store_uri
        ],
        check=True
    )

    print("MLflow database preparation complete.")


def start_server():
    """
    Start the MLflow tracking server.
    """

    backend_store_uri = get_backend_store_uri()

    artifacts_destination = os.getenv("MLFLOW_ARTIFACTS_DESTINATION")

    if not artifacts_destination:
        raise ValueError("Missing environment variable: MLFLOW_ARTIFACTS_DESTINATION")

    allowed_hosts = os.getenv("MLFLOW_ALLOWED_HOSTS")

    if not allowed_hosts:
        raise ValueError("Missing environment variable: MLFLOW_ALLOWED_HOSTS")

    port = os.getenv("MLFLOW_PORT", "5000")

    print("Starting MLflow tracking server...")
    

    command = [
        "mlflow",
        "server",
        "--workers",
        "1",
        "--backend-store-uri",
        backend_store_uri,
        "--artifacts-destination",
        artifacts_destination,
        "--host",
        "0.0.0.0",
        "--port",
        port,
        "--allowed-hosts",
        allowed_hosts
    ]
    print(f"DEBUG allowed_hosts: {allowed_hosts}", flush=True)

    print(f"DEBUG MLflow command: {command}", flush=True)

    os.execvp(command[0], command)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "mode",
        choices=["prepare", "server"],
        help="Choose whether to prepare the database or start the MLflow server"
    )

    args = parser.parse_args()

    if args.mode == "prepare":
        prepare_database()

    elif args.mode == "server":
        start_server()


if __name__ == "__main__":
    main()