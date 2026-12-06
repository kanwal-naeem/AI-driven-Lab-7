
# ML Model Performance Comparison

## Before and After Feature Engineering

| Model | Metric | Before | After |
|---|---|---:|---:|
| Logistic Regression | Precision | 0.6038 | 0.6528 |
| Logistic Regression | Recall | 0.4923 | 0.6528 |
| Logistic Regression | False Alarm Rate | 0.2471 | 0.3205 |
| Logistic Regression | ROC-AUC | 0.7046 | 0.7144 |
| Random Forest | Precision | 0.5636 | 0.6197 |
| Random Forest | Recall | 0.4769 | 0.6111 |
| Random Forest | False Alarm Rate | 0.2824 | 0.3462 |
| Random Forest | ROC-AUC | 0.6753 | 0.6937 |

## New Features

- `test_duration_trend`: Simulated change in test duration.
- `author_recent_commits`: Simulated number of recent commits by an author.

## Model Selection

Logistic Regression was selected because it achieved the highest ROC-AUC score of 0.7144 after feature engineering.

The new features improved precision, recall, and ROC-AUC for both models, although false alarm rates also increased.
