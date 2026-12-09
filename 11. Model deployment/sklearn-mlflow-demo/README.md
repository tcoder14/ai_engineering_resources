# Titanic MLflow

Trains a Random Forest on the Titanic dataset and logs the params and metrics (accuracy, f1, roc_auc) to MLflow.

## Setup

Needs Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

## 1. Start the MLflow server

Open a terminal and leave it running:

```bash
uv run mlflow server --host 127.0.0.1 --port 5000
```

The UI is at http://127.0.0.1:5000.

## 2. Run the training

Open a second terminal:

```bash
uv run python titanic_mlflow.py
```

The script downloads the dataset from the internet, so you need a connection. It logs a run named `rf-baseline` in the `titanic-survival` experiment.

## 3. See the results

Refresh http://127.0.0.1:5000 and open the `titanic-survival` experiment.

## Notes

- The tracking address (`http://127.0.0.1:5000`) is set in `titanic_mlflow.py`. If you change the server port, change it there too.
- The server must be running before you start training, or the script fails to connect.
