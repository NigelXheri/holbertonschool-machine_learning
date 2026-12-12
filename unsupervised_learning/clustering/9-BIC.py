#!/usr/bin/env python3
"""Select a Gaussian mixture model with BIC."""

import numpy as np

expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """Compare GMMs with different cluster counts using BIC."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None, None, None, None
    n, d = X.shape
    if n == 0 or d == 0:
        return None, None, None, None
    if type(kmin) is not int or kmin <= 0:
        return None, None, None, None
    if kmax is None:
        kmax = n
    if type(kmax) is not int or kmax <= kmin or kmax > n:
        return None, None, None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None, None, None
    if type(tol) is not float or not np.isfinite(tol) or tol < 0:
        return None, None, None, None
    if type(verbose) is not bool:
        return None, None, None, None

    cluster_counts = kmax - kmin + 1
    likelihoods = np.zeros(cluster_counts)
    bics = np.zeros(cluster_counts)
    best_k = None
    best_result = None
    best_bic = np.inf
    covariance_parameters = d * (d + 1) // 2

    for index, k in enumerate(range(kmin, kmax + 1)):
        result = expectation_maximization(
            X, k, iterations=iterations, tol=tol, verbose=verbose)
        if type(result) is not tuple or len(result) != 5:
            return None, None, None, None
        pi, m, S, _, likelihood = result
        if pi is None or m is None or S is None or likelihood is None:
            return None, None, None, None
        likelihoods[index] = likelihood
        parameter_count = (k - 1) + k * d + k * covariance_parameters
        bic = parameter_count * np.log(n) - 2 * likelihood
        bics[index] = bic
        if bic < best_bic:
            best_k = k
            best_result = (pi, m, S)
            best_bic = bic

    return best_k, best_result, likelihoods, bics
