#!/usr/bin/env python3
"""Run K-means clustering."""

import numpy as np


def kmeans(X, k, iterations=1000):
    """Cluster data with K-means."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None, None
    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None
    if type(k) is not int or k <= 0:
        return None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None

    minimum = np.min(X, axis=0)
    maximum = np.max(X, axis=0)
    C = np.random.uniform(minimum, maximum, size=(k, X.shape[1]))

    for _ in range(iterations):
        distances = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
        clss = np.argmin(distances, axis=1)
        membership = clss[:, np.newaxis] == np.arange(k)
        counts = np.sum(membership, axis=0)[:, np.newaxis]
        sums = membership.T @ X
        C_new = np.zeros((k, X.shape[1]))
        np.divide(sums, counts, out=C_new, where=counts != 0)

        empty = counts[:, 0] == 0
        if np.any(empty):
            C_new[empty] = np.random.uniform(
                minimum, maximum,
                size=(np.sum(empty), X.shape[1]))

        if np.array_equal(C, C_new):
            return C_new, clss
        C = C_new

    distances = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
    clss = np.argmin(distances, axis=1)
    return C, clss
