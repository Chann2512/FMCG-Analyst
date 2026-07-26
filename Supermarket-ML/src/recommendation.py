import pandas as pd
import numpy as np
from scipy.sparse import csr_matrix
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD

class CollaborativeFilteringRecommender:
    def __init__(self, n_latent_factors=10):
        self.n_factors = n_latent_factors
        
    def build_interaction_matrix(self, sales_df):
        interaction_df = sales_df.groupby(['CustomerID', 'ProductName']).size().unstack(fill_value=0)
        return interaction_df

    def fit_svd(self, interaction_df):
        svd = TruncatedSVD(n_components=self.n_factors, random_state=42)
        latent_matrix = svd.fit_transform(interaction_df)
        predicted_ratings = np.dot(latent_matrix, svd.components_)
        predicted_df = pd.DataFrame(predicted_ratings, index=interaction_df.index, columns=interaction_df.columns)
        return predicted_df
