
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]

df = pd.read_csv("ml/build_history.csv")

X = df[FEATURES]
y = df["failed"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    stratify=y,
    random_state=42
)

models = {
    "logreg": LogisticRegression(max_iter=5000),
    "forest": RandomForestClassifier(random_state=42)
}

results = {}

for name, model in models.items():
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    tn, fp, fn, tp = confusion_matrix(
        y_test, pred
    ).ravel()

    precision = precision_score(y_test, pred, zero_division=0)
    recall = recall_score(y_test, pred, zero_division=0)
    false_alarm = fp / (fp + tn)
    auc = roc_auc_score(y_test, probabilities)

    results[name] = {
        "precision": precision,
        "recall": recall,
        "false_alarm": false_alarm,
        "auc": auc,
    }

    print(f"\nModel: {name}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"False Alarm Rate: {false_alarm:.4f}")
    print(f"ROC-AUC Score: {auc:.4f}")

# Print Random Forest feature importances
forest = models["forest"]

importances = pd.Series(
    forest.feature_importances_,
    index=FEATURES
).sort_values(ascending=False)

print("\nRandom Forest Feature Importances:")

for feature, importance in importances.items():
    print(f"{feature}: {importance:.4f}")

# Select the model with the higher ROC-AUC
best_model_name = max(
    results,
    key=lambda name: results[name]["auc"]
)

best_model = models[best_model_name]

joblib.dump(best_model, "ml/model.joblib")

print(f"\nBest model: {best_model_name}")
print(f"Saved {best_model_name} as ml/model.joblib")
