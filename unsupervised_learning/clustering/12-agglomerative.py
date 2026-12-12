#!/usr/bin/env python3
"""Perform agglomerative clustering."""

import scipy.cluster.hierarchy
import matplotlib.pyplot as plt


def agglomerative(X, dist):
    """Cluster data and display the dendrogram."""
    linkage = scipy.cluster.hierarchy.linkage(X, method='ward')
    clusters = scipy.cluster.hierarchy.fcluster(
        linkage, t=dist, criterion='distance')

    plt.figure()
    scipy.cluster.hierarchy.dendrogram(linkage, color_threshold=dist)
    plt.show()

    return clusters
