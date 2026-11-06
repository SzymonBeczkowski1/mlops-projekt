import mlflow
import mlflow.sklearn
from mlflow.models import infer_signature
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

MODEL_NAME = "klasyfikator-nowotworu"

mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("lab3-rejestr-modeli")

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

params = {"C": 1.0, "max_iter": 1000}

with mlflow.start_run(run_name="model-logreg"):
    mlflow.log_param("algorithm", "LogisticRegression + StandardScaler")
    mlflow.log_params(params)

    model = make_pipeline(StandardScaler(), LogisticRegression(**params))
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mlflow.log_metric("accuracy", accuracy_score(y_test, y_pred))
    mlflow.log_metric("f1_macro", f1_score(y_test, y_pred, average="macro"))

    signature = infer_signature(X_train, model.predict(X_train))

    mlflow.sklearn.log_model(
        sk_model=model,
        name="model",
        signature=signature,
        input_example=X_train[:5],
        registered_model_name=MODEL_NAME,
    )
