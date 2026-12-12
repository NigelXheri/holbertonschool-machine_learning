#!/usr/bin/env python3
"""Fit a Gaussian mixture model with EM."""

import numpy as np

initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5,
                             verbose=False):
    """Fit a GMM with the EM algorithm."""
    if type(X) is not np.ndarray or X.ndim != 2:
        return None, None, None, None, None
    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None, None, None, None
    if type(k) is not int or k <= 0:
        return None, None, None, None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None, None, None, None
    if type(tol) is not float or not np.isfinite(tol) or tol < 0:
        return None, None, None, None, None
    if type(verbose) is not bool:
        return None, None, None, None, None

    pi, m, S = initialize(X, k)
    if pi is None or m is None or S is None:
        return None, None, None, None, None
    g, l = expectation(X, pi, m, S)
    if g is None or l is None:
        return None, None, None, None, None

    if verbose:
        print("Log Likelihood after 0 iterations: {:.5f}".format(l))

    for i in range(1, iterations + 1):
        pi_new, m_new, S_new = maximization(X, g)
        if pi_new is None or m_new is None or S_new is None:
            return None, None, None, None, None
        g_new, l_new = expectation(X, pi_new, m_new, S_new)
        if g_new is None or l_new is None:
            return None, None, None, None, None

        converged = abs(l_new - l) <= tol
        pi, m, S, g, l = pi_new, m_new, S_new, g_new, l_new
        if verbose and (i % 10 == 0 or converged or i == iterations):
            print("Log Likelihood after {} iterations: {:.5f}".format(i, l))
        if converged:
            break

    return pi, m, S, g, l
