"""Prediction utilities for trained models."""

from typing import Iterable, Tuple

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator


def generate_predictions(
    model: BaseEstimator, features: pd.DataFrame
) -> Tuple[np.ndarray, np.ndarray]:
    """Return both class predictions and probabilities when available."""

    preds = model.predict(features)
    proba = getattr(model, "predict_proba", lambda X: None)(features)
    return preds, proba if proba is not None else np.array([])


def batch_predict(models: Iterable[BaseEstimator], features: pd.DataFrame) -> pd.DataFrame:
    """Generate predictions from multiple models and combine into a single DataFrame."""

    outputs = {}
    for model in models:
        name = model.__class__.__name__
        preds, proba = generate_predictions(model, features)
        outputs[f"{name}_pred"] = preds
        if proba.size:
            outputs[f"{name}_proba"] = proba[:, 1]
    return pd.DataFrame(outputs)
