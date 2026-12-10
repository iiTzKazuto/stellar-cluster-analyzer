# 🔭 Stellar Population & Cluster Analyzer

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Astropy](https://img.shields.io/badge/Astropy-E97627?style=for-the-badge&logo=astropy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)


An interactive **3D astrometric observatory** and **Hertzsprung-Russell (H-R) diagnostic dashboard** powered by live queries to **ESA Gaia Data Release 3 (DR3)** and **CDS SIMBAD**.

Designed to turn raw astronomical telemetry into clean, interpretable insights, this dashboard resolves celestial targets, filters astrometric noise, classifies stellar evolutionary stages using unsupervised machine learning, and estimates star cluster turn-off ages in real time.

---

## 🎯 Why This Project Matters (Data & Analytical Workflow)

Working with real space-telescope catalogs presents classic data-engineering and analytical challenges—high-dimensional noise, parallax measurement uncertainty, and unlabelled populations. This application implements an end-to-end analytical pipeline:

1. **Automated Target Resolution & ADQL Ingestion:** Queries **CDS SIMBAD** for celestial coordinates (RA/Dec) and executes cone-search ADQL queries against the **ESA Gaia DR3 Archive** via `astroquery`.
2. **Astrometric Quality Filtering & Cleaning:** Filters negative/missing parallaxes, applies signal-to-noise thresholds (\(\varpi / \sigma_\varpi\)), and handles missing photometric bands before computing physical quantities.
3. **Feature Engineering (Astrophysical Transformations):** Converts raw apparent magnitudes (\(G, G_{BP}, G_{RP}\)) and milliarcsecond parallaxes (\(\varpi\)) into intrinsic luminosity, absolute magnitude (\(M_G\)), effective temperature estimates, and 3D Cartesian galactic coordinates (X, Y, Z).
4. **Unsupervised Machine Learning Classification:** Fits a 4-component **Gaussian Mixture Model (`scikit-learn`)** combined with astrophysical color-magnitude boundaries to segment stars into distinct evolutionary classes.
5. **Local Parquet Caching:** Persists queried datasets in `data/*.parquet` via `pyarrow` for instant reloads and resilient offline exploration.

---

## ✨ Key Features

- **Interactive Hertzsprung-Russell (H-R) Diagram:** Real-time Color-Magnitude scatter plots (\(M_G\) vs. \(G_{BP} - G_{RP}\)) color-coded by stellar class, temperature, or cluster membership probability.
- **3D Galactic Spatial Projection:** Interactive Plotly 3D scatter visualization mapping stellar distributions in parsec space relative to the cluster centroid.
- **Cluster Turn-Off Age Estimator:** Identifies the Main-Sequence Turn-Off (MSTO) point to approximate cluster age using stellar mass-luminosity scaling laws.
- **Preset & Custom Target Explorer:** Inspect benchmark clusters (e.g., *Pleiades / M45*, *Hyades*, *Praesepe / M44*, *Omega Centauri*) or search any SIMBAD-indexed star cluster on demand.
- **Custom Observatory UI:** Styled with custom CSS3 and an HTML5 Canvas starfield background for an immersive dark-mode research workspace.

---

## 🧮 Astrophysical Equations & Methodology

| Metric | Formula | Description |
| :--- | :--- | :--- |
| **Distance (d)** | \(d = \frac{1000}{\varpi}\text{ pc}\) | Converts Gaia parallax \(\varpi\) (in mas) to distance in parsecs. |
| **Absolute Magnitude (\(M_G\))** | \(M_G = m_G + 5 \log_{10}(\varpi) - 10\) | Distance modulus correcting apparent G-band magnitude for distance. |
| **Solar Luminosity Ratio** | \(L / L_\odot = 10^{(4.67 - M_G) / 2.5}\) | Estimates stellar luminosity relative to the Sun (\(M_{G,\odot} \approx 4.67\)). |
| **Turn-Off Age (τ)** | \(\tau \approx 10^{10} \times \left(\frac{M_{\text{MSTO}}}{M_\odot}\right)^{-2.5}\text{ yr}\) | Approximates cluster age from the Main-Sequence Turn-Off mass. |

### Stellar Population Classes
- **Main Sequence (MS):** Core hydrogen-burning stars forming the primary diagonal band.
- **Red Giants (RG):** Cool, high-luminosity evolved stars in the upper-right H-R branch.
- **White Dwarfs (WD):** Hot, low-luminosity stellar remnants in the lower-left H-R region.
- **Blue Supergiants / Upper MS:** Massive, high-temperature luminous stars at the upper-left tip.

---

## 📂 Project Structure

```text
stellar-cluster-analyzer/
├── .streamlit/             # Streamlit server & dark-theme configuration
├── data/                   # Cached ESA Gaia DR3 Parquet catalogs
├── src/                    # Modular ingestion, physics, GMM & UI components
├── app.py                  # Main Streamlit observatory entry point
├── requirements.txt        # Python package dependencies
└── README.md               # Project documentation
```

---

## 🚀 Quickstart (Run Locally)

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd stellar-cluster-analyzer
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application:**
   ```bash
   streamlit run app.py
   ```

---

## 📚 Data Sources & Attribution

- **ESA Gaia DR3:** Gaia Collaboration et al. (2023), *Astronomy & Astrophysics*, 674, A1. Data accessed via the ESA Gaia Archive TAP+ service.
- **CDS SIMBAD:** Wenger et al. (2000), *Astronomy & Astrophysics Supplement Series*, 143, 9.

---

## 👤 Author

**Abraham Eusebio Boncocan**  
Data & Business Analytics | Python · SQL · Statistical Modeling  
- GitHub: [@iiTzKazuto](https://github.com)
- LinkedIn: [Abraham Boncocan](https://linkedin.com)
