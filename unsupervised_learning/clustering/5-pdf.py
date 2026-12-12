#!/usr/bin/env python3
"""Calculate a Gaussian probability density."""

import numpy as np


def pdf(X, m, S):
    """Evaluate the Gaussian PDF for each data point."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None
    if type(m) is not np.ndarray or m.ndim != 1:
        return None
    if type(S) is not np.ndarray or S.ndim != 2:
        return None
    if X.shape[0] == 0 or X.shape[1] == 0:
        return None
    d = X.shape[1]
    if m.shape[0] != d or S.shape != (d, d):
        return None
    if not np.all(np.isfinite(X)) or not np.all(np.isfinite(m)) or \
            not np.all(np.isfinite(S)):
        return None
    if not np.allclose(S, S.T):
        return None

    try:
        sign, logdet = np.linalg.slogdet(S)
        if sign <= 0:
            return None
        np.linalg.cholesky(S)
        inverse = np.linalg.inv(S)
    except np.linalg.LinAlgError:
        return None

    centered = X - m
    exponent = np.sum((centered @ inverse) * centered, axis=1)
    log_pdf = -0.5 * (d * np.log(2 * np.pi) + logdet + exponent)
    return np.maximum(np.exp(log_pdf), 1e-300)
