"""Run the verified cleaned analysis and write portfolio artifacts."""

from __future__ import annotations

import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.metrics import PrecisionRecallDisplay, RocCurveDisplay

from .modeling import load_dataset, metadata, missingness_by_target, train_and_evaluate, write_metadata


def save_target_distribution(frame: pd.DataFrame, output: Path) -> None:
    counts = frame["status"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.barplot(x=["No default (0)", "Default (1)"], y=counts.values, ax=ax, color="#2878B5")
    ax.set(title="Loan status distribution", xlabel="Outcome", ylabel="Records")
    for index, value in enumerate(counts.values):
        ax.text(index, value, f"{value:,}", ha="center", va="bottom")
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    plt.close(fig)


def save_missingness_plot(frame: pd.DataFrame, output: Path) -> None:
    audit = missingness_by_target(frame).head(10).sort_values("absolute_gap")
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ax.barh(audit["feature"], audit["absolute_gap"], color="#D95F02")
    ax.set(
        title="Largest missingness-rate gaps between outcome classes",
        xlabel="Absolute difference in missing rate",
        ylabel="Feature",
        xlim=(0, 1.05),
    )
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    plt.close(fig)


def save_model_comparison(metrics: pd.DataFrame, output: Path) -> None:
    plot_data = metrics.melt(
        id_vars="model",
        value_vars=["precision", "recall", "f1", "roc_auc", "pr_auc"],
        var_name="metric",
        value_name="score",
    )
    fig, ax = plt.subplots(figsize=(10, 5.4))
    sns.barplot(data=plot_data, x="metric", y="score", hue="model", ax=ax)
    ax.set(title="Cleaned test-set model comparison", xlabel="Metric", ylabel="Score", ylim=(0, 1))
    ax.legend(title="Model", loc="lower right")
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    plt.close(fig)


def save_curves(results, x_test, y_test, roc_output: Path, pr_output: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 5.5))
    for result in results.values():
        RocCurveDisplay.from_predictions(y_test, result.probabilities, name=result.name, ax=ax)
    ax.plot([0, 1], [0, 1], linestyle="--", color="gray", label="Chance")
    ax.set_title("ROC curves on untouched test data")
    fig.tight_layout()
    fig.savefig(roc_output, dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5.5))
    for result in results.values():
        PrecisionRecallDisplay.from_predictions(y_test, result.probabilities, name=result.name, ax=ax)
    ax.axhline(float(np.mean(y_test)), linestyle="--", color="gray", label="Default prevalence")
    ax.set_title("Precision-recall curves on untouched test data")
    fig.tight_layout()
    fig.savefig(pr_output, dpi=180)
    plt.close(fig)


def save_confusion(result, output: Path) -> None:
    fig, ax = plt.subplots(figsize=(5.5, 4.7))
    sns.heatmap(
        result.confusion,
        annot=True,
        fmt=",d",
        cmap="Blues",
        cbar=False,
        xticklabels=["No default", "Default"],
        yticklabels=["No default", "Default"],
        ax=ax,
    )
    ax.set(title=f"Confusion matrix: {result.name}", xlabel="Predicted", ylabel="Actual")
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    plt.close(fig)


def save_feature_importance(result, output: Path, limit: int = 15) -> None:
    preprocess = result.pipeline.named_steps["preprocess"]
    model = result.pipeline.named_steps["model"]
    names = preprocess.get_feature_names_out()
    importance = pd.DataFrame(
        {"feature": names, "importance": model.feature_importances_}
    ).nlargest(limit, "importance").sort_values("importance")
    importance["feature"] = (
        importance["feature"]
        .str.replace("numeric__", "", regex=False)
        .str.replace("categorical__", "", regex=False)
    )
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(importance["feature"], importance["importance"], color="#3B7A57")
    ax.set(
        title=f"Top {limit} feature importances: {result.name}",
        xlabel="Impurity-based importance",
        ylabel="Feature",
    )
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    plt.close(fig)


def main(repo_root: Path | None = None) -> pd.DataFrame:
    root = repo_root or Path(__file__).resolve().parents[2]
    dataset_path = root / "data" / "raw" / "Loan_Default.csv"
    figures = root / "figures"
    results_dir = root / "results"
    figures.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid", context="notebook")
    frame = load_dataset(dataset_path)
    metrics, model_results, x_test, y_test = train_and_evaluate(frame)

    metrics.to_csv(results_dir / "model_metrics.csv", index=False, float_format="%.6f")
    missingness_by_target(frame).to_csv(results_dir / "missingness_by_target.csv", index=False)
    write_metadata(metadata(frame, dataset_path), results_dir / "run_metadata.json")

    save_target_distribution(frame, figures / "target_distribution.png")
    save_missingness_plot(frame, figures / "missingness_by_target.png")
    save_model_comparison(metrics, figures / "model_comparison.png")
    save_curves(
        model_results,
        x_test,
        y_test,
        figures / "roc_curves.png",
        figures / "precision_recall_curves.png",
    )
    best_name = metrics.iloc[0]["model"]
    save_confusion(model_results[best_name], figures / "best_model_confusion_matrix.png")
    if best_name == "Random Forest":
        save_feature_importance(
            model_results[best_name],
            figures / "random_forest_feature_importance.png",
        )

    print(metrics.to_string(index=False, float_format=lambda value: f"{value:.4f}"))
    return metrics


if __name__ == "__main__":
    main()
