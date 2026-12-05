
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

FEATURES = ["files_changed", "lines_changed", "deps_updated"]

df = pd.read_csv("ml/build_history.csv")

X = df[FEATURES]
y = df["failed"]

# TODO 1: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    stratify=y,
    random_state=42
)

# TODO 2: Create two models
models = {
    "logreg": LogisticRegression(max_iter=5000),
    "forest": RandomForestClassifier(random_state=42)
}

for name, model in models.items():

    # TODO 3: Train and evaluate models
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

    print(f"\nModel: {name}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"False Alarm Rate: {false_alarm:.4f}")
    print(f"ROC-AUC Score: {auc:.4f}")

# TODO 4: Print top 3 Random Forest feature importances
forest = models["forest"]

importances = pd.Series(
    forest.feature_importances_,
    index=FEATURES
).sort_values(ascending=False)

print("\nTop 3 Random Forest Feature Importances:")

for feature, importance in importances.head(3).items():
    print(f"{feature}: {importance:.4f}")

# TODO 5: Save Logistic Regression model
joblib.dump(models["logreg"], "ml/model.joblib")

print("\nLogistic Regression model saved successfully.")
