#!/usr/bin/env python3
"""Find an optimal number of clusters."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans
variance = __import__('2-variance').variance


def optimum_k(X, kmin=1, kmax=None, iterations=1000):
    """Compare K-means results across cluster counts."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None, None
    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None
    if type(kmin) is not int or kmin <= 0:
        return None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None
    if kmax is None:
        kmax = X.shape[0]
    if type(kmax) is not int or kmax <= 0 or kmax < kmin + 1:
        return None, None

    results = []
    variances = []
    for k in range(kmin, kmax + 1):
        result = kmeans(X, k, iterations)
        if result[0] is None or result[1] is None:
            return None, None
        current_variance = variance(X, result[0])
        if current_variance is None:
            return None, None
        results.append(result)
        variances.append(current_variance)

    base_variance = variances[0]
    d_vars = [base_variance - current for current in variances]
    return results, d_vars
