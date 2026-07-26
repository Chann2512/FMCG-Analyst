import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

class CustomerSegmenter:
    def __init__(self, n_clusters=4, random_state=42):
        self.n_clusters = n_clusters
        self.random_state = random_state
        self.scaler = StandardScaler()
        self.kmeans = KMeans(n_clusters=self.n_clusters, random_state=self.random_state, n_init=10)
        self.pca = PCA(n_components=3, random_state=self.random_state)
        
    def fit_predict(self, df, features):
        df_scaled = self.scaler.fit_transform(df[features])
        df['Cluster'] = self.kmeans.fit_predict(df_scaled)
        
        # PCA for 3D visualization coordinates
        pca_coords = self.pca.fit_transform(df_scaled)
        df['PCA1'] = pca_coords[:, 0]
        df['PCA2'] = pca_coords[:, 1]
        df['PCA3'] = pca_coords[:, 2]
        return df, df_scaled
