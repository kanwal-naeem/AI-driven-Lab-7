
import argparse
import joblib
import pandas as pd

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]

model = joblib.load("ml/model.joblib")


def predict_risk(files_changed, lines_changed, deps_updated,
                 test_duration_trend, author_recent_commits):

    data = pd.DataFrame([{
        "files_changed": files_changed,
        "lines_changed": lines_changed,
        "deps_updated": deps_updated,
        "test_duration_trend": test_duration_trend,
        "author_recent_commits": author_recent_commits,
    }], columns=FEATURES)

    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0][
        list(model.classes_).index(1)
    ]

    risk = "HIGH" if prediction == 1 else "LOW"

    print(f"Failure Probability: {probability:.4f}")
    print(f"Predicted Risk: {risk}")

    return risk


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--files", type=int, required=True)
    parser.add_argument("--lines", type=int, required=True)
    parser.add_argument("--deps", type=int, required=True)
    parser.add_argument("--duration", type=float, required=True)
    parser.add_argument("--author", type=int, required=True)

    args = parser.parse_args()

    predict_risk(
        args.files,
        args.lines,
        args.deps,
        args.duration,
        args.author,
    )
