import os
import argparse
import subprocess


def get_backend_store_uri():
    """
    Retrieve the MLflow backend database URI.
    """

    backend_store_uri = os.getenv("MLFLOW_BACKEND_STORE_URI")

    if not backend_store_uri:
        raise ValueError(
            "Missing environment variable: MLFLOW_BACKEND_STORE_URI"
        )

    return backend_store_uri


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