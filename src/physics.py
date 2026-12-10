import numpy as np
import pandas as pd

def enrich_stellar_physics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Computes physical stellar parameters and 3D galactic velocity vectors
    from Gaia astrometry and photometry.
    """
    data = df.copy()
    
    # 1. Distance in parsecs (1000 / parallax in milliarcseconds)
    data["distance_pc"] = 1000.0 / data["parallax"]
    
    # 2. Absolute Magnitude M_G via Distance Modulus
    data["abs_mag_g"] = data["phot_g_mean_mag"] + 5.0 * np.log10(data["parallax"]) - 10.0
    
    # 3. Approximate Luminosity relative to the Sun (Solar M_G ~ 4.67)
    data["luminosity_solar"] = 10.0 ** ((4.67 - data["abs_mag_g"]) / 2.5)
    
    # 4. Total Proper Motion (mas/yr) & Tangential Velocity (km/s)
    data["total_pm"] = np.hypot(data["pmra"].fillna(0), data["pmdec"].fillna(0))
    data["v_tan_kms"] = 4.74 * data["total_pm"] * (data["distance_pc"] / 1000.0)
    
    # 5. 3D Cartesian Position (pc) & 3D Space Velocity Components (km/s)
    ra_rad = np.deg2rad(data["ra"])
    dec_rad = np.deg2rad(data["dec"])
    dist = data["distance_pc"]
    
    data["x_pc"] = dist * np.cos(dec_rad) * np.cos(ra_rad)
    data["y_pc"] = dist * np.cos(dec_rad) * np.sin(ra_rad)
    data["z_pc"] = dist * np.sin(dec_rad)
    
    # Tangential velocities in RA and Dec directions (km/s)
    v_ra = 4.74 * data["pmra"].fillna(0) * (dist / 1000.0)
    v_dec = 4.74 * data["pmdec"].fillna(0) * (dist / 1000.0)
    v_rad = data["radial_velocity"].fillna(0)
    
    # Project spherical velocities (v_rad, v_ra, v_dec) into Cartesian (vx, vy, vz)
    data["vx_kms"] = (
        v_rad * np.cos(dec_rad) * np.cos(ra_rad)
        - v_ra * np.sin(ra_rad)
        - v_dec * np.sin(dec_rad) * np.cos(ra_rad)
    )
    data["vy_kms"] = (
        v_rad * np.cos(dec_rad) * np.sin(ra_rad)
        + v_ra * np.cos(ra_rad)
        - v_dec * np.sin(dec_rad) * np.sin(ra_rad)
    )
    data["vz_kms"] = (
        v_rad * np.sin(dec_rad)
        + v_dec * np.cos(dec_rad)
    )
    
    return data

def filter_cluster_members(df: pd.DataFrame, contamination: float = 0.25) -> pd.DataFrame:
    """
    Isolates true cluster members from foreground/background field stars using
    median parallax and proper-motion clustering.
    """
    if len(df) < 50:
        return df
    
    med_plx = df["parallax"].median()
    med_pmra = df["pmra"].median()
    med_pmdec = df["pmdec"].median()
    
    plx_diff = np.abs(df["parallax"] - med_plx) / (df["parallax"].std() + 1e-5)
    pm_diff = np.hypot(df["pmra"] - med_pmra, df["pmdec"] - med_pmdec)
    pm_norm = pm_diff / (pm_diff.std() + 1e-5)
    
    score = plx_diff + pm_norm
    threshold = score.quantile(1.0 - contamination)
    return df[score <= threshold].copy()

def estimate_cluster_age(df: pd.DataFrame) -> dict:
    """
    Estimates a star cluster's age in Myr from its Main-Sequence Turn-Off (MSTO) point
    using the mass-luminosity relation (L ~ M^3.5) and main-sequence lifetime scaling.
    """
    # Focus on Main Sequence stars (exclude White Dwarfs and extreme outliers)
    ms = df[(df["abs_mag_g"] < (3.2 * df["bp_rp"] + 7.5)) & (df["bp_rp"] < 1.2)].copy()
    if len(ms) < 15:
        return {"age_myr": None, "msto_mass_solar": None, "msto_bp_rp": None, "msto_abs_mag": None}
    
    # Locate the upper Main-Sequence Turn-Off (97th percentile brightness on the blue edge)
    bright_cutoff = ms["abs_mag_g"].quantile(0.03)
    turnoff_candidates = ms[ms["abs_mag_g"] <= bright_cutoff + 0.4]
    
    msto_abs_mag = float(turnoff_candidates["abs_mag_g"].median())
    msto_bp_rp = float(turnoff_candidates["bp_rp"].median())
    msto_lum = 10.0 ** ((4.67 - msto_abs_mag) / 2.5)
    
    # Mass-Luminosity scaling: M / M_sun ~ (L / L_sun)^(1 / 3.5)
    msto_mass = float(np.clip(msto_lum ** (1.0 / 3.5), 0.7, 25.0))
    
    # Main-Sequence Lifetime: tau ~ 10,000 Myr * (M / M_sun)^(-2.5)
    age_myr = float(10000.0 * (msto_mass ** -2.5))
    
    return {
        "age_myr": age_myr,
        "msto_mass_solar": msto_mass,
        "msto_bp_rp": msto_bp_rp,
        "msto_abs_mag": msto_abs_mag,
    }
