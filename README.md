# 🔭 Stellar Population & Cluster Analyzer

An interactive 3D astrometric observatory and Hertzsprung-Russell (H-R) diagnostic dashboard powered by **ESA Gaia Data Release 3 (DR3)** and **CDS SIMBAD**.

Built with **Python**, **Streamlit**, **Astropy**, **scikit-learn**, and **Plotly**, this application queries live astronomical catalogs to classify stellar populations, visualize 3D galactic projections, and estimate star cluster turn-off ages.

---

## ✨ Key Features

- **Live Astronomical Archive Queries:** Resolves celestial targets via **CDS SIMBAD** and fetches astrometric and photometric records directly from the **ESA Gaia DR3 Archive** using ADQL via `astroquery`.
- **Unsupervised Population Classification:** Uses 4-component **Gaussian Mixture Models (`scikit-learn`)** paired with astrophysical color-magnitude boundaries to classify stars into Main Sequence, Red Giants, White Dwarfs, and Blue Supergiants.
- **Interactive Hertzsprung-Russell & 3D Galactic Projections:** Explore color-magnitude diagrams (\(M_G\) vs. \(G_{BP} - G_{RP}\)) and 3D spatial distributions in real time.
- **Astrophysical Modeling:**
  - **Distance Modulus:** \(M_G = m_G + 5 \log_{10}(\varpi) - 10\)
  - **Solar Luminosity Ratio:** \(L / L_\odot = 10^{(4.67 - M_G) / 2.5}\)
  - **Cluster Turn-Off Age Scaling:** \(\tau \approx 10^{10} \times (M_{\text{MSTO}} / M_\odot)^{-2.5}\text{ yr}\)
- **Local Parquet Caching:** Automatically caches queried catalogs locally in `data/*.parquet` for fast reloads and offline reliability.

---

## 📂 Project Structure

```text
stellar-cluster-analyzer/
├── .streamlit/             # Streamlit theme and configuration
├── data/                   # Cached Gaia DR3 Parquet datasets
├── src/                    # Modular data fetching, physics, clustering & UI code
├── app.py                  # Main Streamlit dashboard entry point
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## 🛠️ Tech Stack

- **Frontend & UI:** Streamlit, Custom CSS3 / HTML5 Canvas Planetarium Background
- **Data Processing & ML:** Pandas, NumPy, scikit-learn (Gaussian Mixture Models), PyArrow
- **Astrophysics & Astronomy:** Astropy, Astroquery (Gaia TAP+, SIMBAD)
- **Visualization:** Plotly

---

## 🚀 Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd stellar-cluster-analyzer
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Streamlit observatory:**
   ```bash
   streamlit run app.py
   ```

---

## 📚 Data Sources & Attribution

- **ESA Gaia DR3:** Gaia Collaboration et al. (2023), *Astronomy & Astrophysics*, 674, A1.
- **CDS SIMBAD:** Wenger et al. (2000), *Astronomy & Astrophysics Supplement Series*, 143, 9.
