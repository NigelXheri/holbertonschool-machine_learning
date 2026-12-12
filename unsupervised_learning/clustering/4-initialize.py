#!/usr/bin/env python3
"""Initialize a Gaussian mixture model."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """Initialize priors, means, and covariances."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None, None, None
    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None, None
    if type(k) is not int or k <= 0:
        return None, None, None

    means, _ = kmeans(X, k)
    if means is None:
        return None, None, None

    priors = np.full(k, 1 / k)
    covariances = np.tile(np.identity(X.shape[1]), (k, 1, 1))
    return priors, means, covariances
