#!/usr/bin/env python3
"""Perform the maximization step of EM."""

import numpy as np


def maximization(X, g):
    """Update the GMM parameters from responsibilities."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None, None, None
    if type(g) is not np.ndarray or g.ndim != 2:
        return None, None, None
    n, d = X.shape
    k, g_n = g.shape
    if n == 0 or d == 0 or k == 0 or g_n != n:
        return None, None, None
    if not np.all(np.isfinite(X)) or not np.all(np.isfinite(g)):
        return None, None, None
    if np.any(g < 0) or np.any(g > 1) or \
            not np.allclose(np.sum(g, axis=0), 1):
        return None, None, None

    nk = np.sum(g, axis=1)
    if np.any(nk == 0):
        return None, None, None

    pi = nk / n
    m = g @ X / nk[:, np.newaxis]
    S = np.zeros((k, d, d))
    for cluster in range(k):
        centered = X - m[cluster]
        S[cluster] = (centered.T @ (centered * g[cluster, :, np.newaxis])
                      / nk[cluster])

    return pi, m, S
