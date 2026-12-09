import mlflow
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split

URL = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(URL)
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
df["Embarked"] = df["Embarked"].map({"S": 0, "C": 1, "Q": 2})

col_list = ["Pclass", "Sex", "Age", "Fare", "Embarked"]
X = df[col_list]
y = df["Survived"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

mlflow.set_tracking_uri("http://127.0.0.1:5000")  # localhost: 127.0.0.01

mlflow.set_experiment("titanic-survival")

params = {"n_estimators": 150, "max_depth": 4}

with mlflow.start_run(run_name="rf-baseline"):
    model = RandomForestClassifier(**params, random_state=42).fit(X_train, y_train)

    pred = model.predict(X_test)
    proba = model.predict_proba(X_test)[:, 1]
    metrics = {
        "accuracy": accuracy_score(y_test, pred),
        "f1": f1_score(y_test, pred),
        "roc_auc": roc_auc_score(y_test, proba),
    }

    mlflow.log_params(params)
    mlflow.log_param("model_name", type(model).__name__)
    mlflow.log_param("features", " | ".join(col_list))
    mlflow.log_metrics(metrics)
    mlflow.sklearn.log_model(
        model,
        name="model",
        input_example=X_train.head(3),
        skops_trusted_types=["sklearn.tree._tree.Tree"],  # we trained this model ourselves
    )
    print(params, {k: round(v, 3) for k, v in metrics.items()})
