#!/usr/bin/env python3
"""Run K-means with Scikit-Learn."""

import sklearn.cluster


def kmeans(X, k):
    """Cluster data with Scikit-Learn."""
    model = sklearn.cluster.KMeans(n_clusters=k)
    model.fit(X)
    return model.cluster_centers_, model.labels_
