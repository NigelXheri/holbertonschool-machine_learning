#!/usr/bin/env python3
"""Initialize K-means centroids."""

import numpy as np


def initialize(X, k):
    """Initialize centroids uniformly within the data range."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None
    if X.shape[0] == 0 or X.shape[1] == 0:
        return None
    if type(k) is not int or k <= 0:
        return None

    minimum = np.min(X, axis=0)
    maximum = np.max(X, axis=0)
    return np.random.uniform(minimum, maximum, size=(k, X.shape[1]))
