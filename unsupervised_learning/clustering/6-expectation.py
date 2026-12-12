#!/usr/bin/env python3
"""Perform the expectation step of EM."""

import numpy as np

pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """Calculate posterior probabilities and total log likelihood."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None, None
    if type(pi) is not np.ndarray or pi.ndim != 1:
        return None, None
    if type(m) is not np.ndarray or m.ndim != 2:
        return None, None
    if type(S) is not np.ndarray or S.ndim != 3:
        return None, None

    n, d = X.shape
    k = pi.shape[0]
    if n == 0 or d == 0 or k == 0:
        return None, None
    if m.shape != (k, d) or S.shape != (k, d, d):
        return None, None
    if not np.all(np.isfinite(X)) or not np.all(np.isfinite(pi)) or \
            not np.all(np.isfinite(m)) or not np.all(np.isfinite(S)):
        return None, None
    if np.any(pi < 0) or not np.isclose(np.sum(pi), 1):
        return None, None

    weighted_pdfs = np.empty((k, n))
    for i in range(k):
        cluster_pdf = pdf(X, m[i], S[i])
        if cluster_pdf is None:
            return None, None
        weighted_pdfs[i] = pi[i] * cluster_pdf

    mixture_density = np.sum(weighted_pdfs, axis=0)
    g = weighted_pdfs / mixture_density
    log_likelihood = np.sum(np.log(mixture_density))
    return g, log_likelihood
