from astropy.coordinates import SkyCoord
from astroquery.gaia import Gaia
import astropy.units as u
import pandas as pd

# Increase row limit for serious astronomical queries
Gaia.ROW_LIMIT = 150000

def fetch_solar_neighborhood(max_distance_pc: float = 100.0, limit: int = 50000) -> pd.DataFrame:
    """
    Queries Gaia DR3 for high-precision stars within a given parsec radius of the Sun.
    """
    min_parallax = 1000.0 / max_distance_pc
    adql = f"""
    SELECT TOP {limit}
        source_id, ra, dec, parallax, parallax_over_error,
        pmra, pmdec, radial_velocity,
        phot_g_mean_mag, bp_rp, teff_gspphot
    FROM gaiadr3.gaia_source
    WHERE parallax >= {min_parallax}
      AND parallax_over_error > 10.0
      AND phot_g_mean_flux_over_error > 50.0
      AND bp_rp IS NOT NULL
    """
    job = Gaia.launch_job_async(adql)
    return job.get_results().to_pandas()

def fetch_cluster_cone(target_name: str, radius_deg: float = 2.0, limit: int = 25000) -> pd.DataFrame:
    """
    Resolves a star cluster or celestial target by name and performs a cone search.
    """
    coord = SkyCoord.from_name(target_name)
    adql = f"""
    SELECT TOP {limit}
        source_id, ra, dec, parallax, parallax_over_error,
        pmra, pmdec, radial_velocity,
        phot_g_mean_mag, bp_rp, teff_gspphot
    FROM gaiadr3.gaia_source
    WHERE 1 = CONTAINS(
        POINT('ICRS', ra, dec),
        CIRCLE('ICRS', {coord.ra.deg}, {coord.dec.deg}, {radius_deg})
    )
      AND parallax > 0.5
      AND parallax_over_error > 8.0
      AND bp_rp IS NOT NULL
    """
    job = Gaia.launch_job_async(adql)
    return job.get_results().to_pandas()
    