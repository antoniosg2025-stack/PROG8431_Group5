"""Shared evaluation helper (owner: Antonio).

Both classifiers (Logistic Regression and Naive Bayes) are measured with this same function,
so their confusion matrices and metrics are directly comparable in the comparison table.
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def evaluate_classifier(model, X, y, model_name, data_split, threshold=0.5, show_plot=True):
    """Print the confusion matrix and return the metrics of a fitted classifier on one data split.

    model       fitted scikit-learn model or Pipeline with predict_proba
    X, y        features and true 0/1 labels (train or test)
    model_name  e.g. "Logistic Regression" or "Naive Bayes"
    data_split  "Train" or "Test"
    threshold   probability cut-off for class 1 (0.5, as in the class demonstration)

    Returns a one-row dict with accuracy, balanced accuracy, precision, recall, F1 and ROC-AUC.
    """
    probability = model.predict_proba(X)[:, 1]
    predicted = (probability > threshold).astype(int)
    matrix = confusion_matrix(y, predicted, labels=[0, 1])

    print(f"{model_name} - {data_split} confusion matrix (rows = actual, columns = predicted)")
    print(pd.DataFrame(matrix, index=["Actual 0", "Actual 1"], columns=["Predicted 0", "Predicted 1"]))
    if show_plot:
        ConfusionMatrixDisplay(matrix, display_labels=[0, 1]).plot(cmap="Blues", colorbar=False)
        plt.title(f"{model_name} - {data_split}")
        plt.show()

    return {
        "model": model_name,
        "split": data_split,
        "accuracy": accuracy_score(y, predicted),
        "balanced_accuracy": balanced_accuracy_score(y, predicted),
        "precision": precision_score(y, predicted, zero_division=0),
        "recall": recall_score(y, predicted, zero_division=0),
        "f1": f1_score(y, predicted, zero_division=0),
        "roc_auc": roc_auc_score(y, probability),
        "true_negative": int(matrix[0, 0]),
        "false_positive": int(matrix[0, 1]),
        "false_negative": int(matrix[1, 0]),
        "true_positive": int(matrix[1, 1]),
    }


def results_table(results):
    """Turn a list of evaluate_classifier() dicts into a tidy comparison table."""
    return pd.DataFrame(results).set_index(["model", "split"]).round(4)
