#!/usr/bin/env python3
"""Fit a Gaussian Mixture Model with Scikit-learn."""

import sklearn.mixture


def gmm(X, k):
    """Fit a GMM to X and return its parameters, labels, and BIC.

    Args:
        X (numpy.ndarray): Dataset of shape (n, d).
        k (int): Number of mixture components.

    Returns:
        tuple: Priors, means, covariance matrices, predicted labels, and
            the model BIC; returns five None values if the arguments fail
            basic validation.
    """
    if getattr(X, 'ndim', None) != 2:
        return None, None, None, None, None
    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None, None, None, None
    if type(k) is not int or k <= 0 or k > X.shape[0]:
        return None, None, None, None, None

    model = sklearn.mixture.GaussianMixture(n_components=k)
    model.fit(X)
    clss = model.predict(X)
    bic = model.bic(X)
    return model.weights_, model.means_, model.covariances_, clss, bic
