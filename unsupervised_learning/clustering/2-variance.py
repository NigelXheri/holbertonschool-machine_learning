#!/usr/bin/env python3
"""Calculate K-means variance."""

import numpy as np


def variance(X, C):
    """Sum squared distances to the nearest centroids."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None
    if type(C) is not np.ndarray or C.ndim != 2:
        return None
    if X.shape[0] == 0 or X.shape[1] == 0 or C.shape[0] == 0:
        return None
    if X.shape[1] != C.shape[1]:
        return None

    distances = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
    nearest = np.argmin(distances, axis=1)
    return np.sum((X - C[nearest]) ** 2)
