import numpy as np
import pandas as pd
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler

def classify_stellar_populations(df: pd.DataFrame) -> pd.DataFrame:
    """
    Tags stars by evolutionary stage using astrophysical cuts + GMM refinement.
    """
    data = df.copy()
    
    # Baseline astrophysical evolutionary regions in (BP-RP, M_G) space
    conditions = [
        # White Dwarfs: hot/blue-to-neutral color, very faint absolute magnitude
        (data["abs_mag_g"] > (3.2 * data["bp_rp"] + 7.5)),
        # Red Giants & Supergiants: cool/red color, bright absolute magnitude
        (data["bp_rp"] > 0.85) & (data["abs_mag_g"] < 3.8),
        # Hot / Upper Main Sequence (O, B, A, F stars)
        (data["bp_rp"] <= 0.85) & (data["abs_mag_g"] <= 5.5),
    ]
    choices = ["White Dwarf", "Red Giant / Supergiant", "Upper Main Sequence"]
    data["stage"] = np.select(conditions, choices, default="Lower Main Sequence")
    
    # Fit a 4-component GMM on color-magnitude space to compute posterior confidence
    if len(data) >= 100:
        features = StandardScaler().fit_transform(data[["bp_rp", "abs_mag_g"]])
        gmm = GaussianMixture(n_components=4, covariance_type="full", random_state=42)
        gmm.fit(features)
        data["cluster_prob"] = gmm.predict_proba(features).max(axis=1)
    else:
        data["cluster_prob"] = 1.0
        
    return data
