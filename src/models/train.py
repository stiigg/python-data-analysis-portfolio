"""Model training utilities."""

from typing import Tuple

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


DEFAULT_TEST_SIZE = 0.2
RANDOM_STATE = 42


def build_logistic_regression_pipeline() -> Pipeline:
    """Create a logistic regression pipeline with scaling."""

    return Pipeline(
        steps=[
            ("scaler", StandardScaler(with_mean=False)),
            ("model", LogisticRegression(max_iter=1000)),
        ]
    )


def build_random_forest_classifier() -> RandomForestClassifier:
    """Create a basic random forest classifier."""

    return RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        n_jobs=-1,
        random_state=RANDOM_STATE,
        class_weight="balanced_subsample",
    )


def train_baseline_models(
    features: pd.DataFrame, target: pd.Series, test_size: float = DEFAULT_TEST_SIZE
) -> Tuple[Pipeline, RandomForestClassifier]:
    """Split the data and fit both baseline models."""

    X_train, X_test, y_train, y_test = train_test_split(
        features, target, test_size=test_size, random_state=RANDOM_STATE, stratify=target
    )

    logistic_pipeline = build_logistic_regression_pipeline()
    logistic_pipeline.fit(X_train, y_train)

    forest_model = build_random_forest_classifier()
    forest_model.fit(X_train, y_train)

    return logistic_pipeline, forest_model
