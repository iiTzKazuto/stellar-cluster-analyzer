import os
from PIL import Image, ImageDraw
import streamlit as st
import pandas as pd

from src.gaia_client import fetch_solar_neighborhood, fetch_cluster_cone
from src.physics import (
    enrich_stellar_physics,
    filter_cluster_members,
    estimate_cluster_age,
)
from src.classifier import classify_stellar_populations
from src.visualizer import (
    build_hr_diagram,
    build_3d_star_map,
    build_population_breakdown,
    build_single_star_3d_model,
)
from src.poster_export import render_hr_poster_png
from src.styles import (
    apply_space_theme,
    render_hud_header,
    render_dedication_and_references,
    render_footer_privacy,
)


def create_satellite_favicon() -> Image.Image:
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([2, 2, 62, 62], radius=14, fill=(11, 14, 23, 255), outline=(56, 189, 248, 255), width=2)
    draw.polygon([(6, 25), (22, 29), (22, 39), (6, 35)], fill=(2, 132, 199, 255), outline=(125, 211, 252, 255))
    draw.polygon([(42, 29), (58, 25), (58, 35), (42, 39)], fill=(2, 132, 199, 255), outline=(125, 211, 252, 255))
    draw.rounded_rectangle([24, 21, 40, 41], radius=3, fill=(226, 232, 240, 255), outline=(148, 163, 184, 255))
    draw.rectangle([26, 27, 38, 35], fill=(245, 158, 11, 255))
    draw.line([(27, 21), (32, 13), (37, 21)], fill=(248, 250, 252, 255), width=2)
    draw.ellipse([29, 9, 35, 15], fill=(56, 189, 248, 255))
    draw.arc([35, 9, 47, 21], start=270, end=360, fill=(251, 191, 36, 255), width=2)
    return img


st.set_page_config(
    page_title="Gaia Stellar Observatory",
    page_icon=create_satellite_favicon(),
    layout="wide",
)
os.makedirs("data", exist_ok=True)
apply_space_theme()
render_hud_header()

if "selected_source_id" not in st.session_state:
    st.session_state["selected_source_id"] = None

# Sidebar Controls
st.sidebar.header("Telescope Telemetry")
mode = st.sidebar.radio("Observation Mode", ["Solar Neighborhood", "Star Cluster Cone Search"])

if mode == "Solar Neighborhood":
    radius_pc = st.sidebar.slider("Search Radius (Parsecs)", 25, 250, 100, step=25)
    max_stars = st.sidebar.slider("Max Stars", 5000, 100000, 40000, step=5000)
    cache_path = f"data/solar_{radius_pc}pc_{max_stars}.parquet"
    query_label = f"Solar Neighborhood (≤ {radius_pc} pc)"
else:
    target_name = st.sidebar.text_input("Target Name (SIMBAD)", value="Pleiades")
    cone_deg = st.sidebar.slider("Cone Radius (Degrees)", 0.5, 5.0, 2.0, step=0.5)
    isolate_members = st.sidebar.checkbox("Kinematic Member Filtering (PM + Parallax)", value=True)
    safe_name = target_name.lower().replace(" ", "_")
    cache_path = f"data/cluster_{safe_name}_{cone_deg}deg.parquet"
    query_label = f"Target Cluster: {target_name}"

st.sidebar.divider()
st.sidebar.header("Visualization & Simulation")
color_mode = st.sidebar.selectbox(
    "H-R Color Mapping",
    ["Evolutionary Stage (ML)", "Realistic Star Temperature"],
)
show_benchmarks = st.sidebar.checkbox("Overlay Famous Benchmark Stars", value=True)
animate_evolution = st.sidebar.checkbox("Enable Stellar Life-Cycle Simulation", value=True)
selected_mass_track = st.sidebar.selectbox(
    "Simulated Stellar Mass",
    ["0.5 M☉ (Red Dwarf)", "1.0 M☉ (Sun-Like Star)", "15.0 M☉ (Blue Supergiant)"],
    index=1,
)
compare_all_tracks = st.sidebar.checkbox("Overlay All 3 Mass Tracks", value=False)
show_velocity_vectors = st.sidebar.checkbox("Show 3D Proper-Motion Velocity Vectors", value=False)

run_query = st.sidebar.button("Fetch Live Gaia Data", type="primary", use_container_width=True)

# Data Execution & Caching
if run_query or os.path.exists(cache_path):
    if run_query or not os.path.exists(cache_path):
        with st.spinner("Querying ESA Gaia DR3 Archive via ADQL..."):
            if mode == "Solar Neighborhood":
                raw_df = fetch_solar_neighborhood(max_distance_pc=radius_pc, limit=max_stars)
            else:
                raw_df = fetch_cluster_cone(target_name=target_name, radius_deg=cone_deg)
            raw_df.to_parquet(cache_path, index=False)
    else:
        raw_df = pd.read_parquet(cache_path)

    df = enrich_stellar_physics(raw_df)
    msto_info = None
    if mode == "Star Cluster Cone Search":
        if isolate_members:
            df = filter_cluster_members(df, contamination=0.35)
        msto_info = estimate_cluster_age(df)
    df = classify_stellar_populations(df)

    # Top KPI Metrics
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Verified Stars", f"{len(df):,}")
    c2.metric("Median Distance", f"{df['distance_pc'].median():.1f} pc")
    if mode == "Star Cluster Cone Search" and msto_info is not None:
        age_val = msto_info["age_myr"]
        age_str = f"{age_val / 1000.0:.2f} Gyr" if age_val >= 1000 else f"{age_val:.0f} Myr"
        c3.metric("Estimated Cluster Age", age_str)
        c4.metric("Turn-Off Mass", f"{msto_info['turnoff_mass_solar']:.2f} M☉")
    else:
        c3.metric("White Dwarfs", f"{(df['stage'] == 'White Dwarf').sum():,}")
        c4.metric("Red Giants", f"{(df['stage'] == 'Red Giant / Supergiant').sum():,}")

    st.write("")

    # Navigation Tabs (including Dedication & References)
    tab_hr, tab_3d, tab_stats, tab_poster, tab_data, tab_about = st.tabs(
        [
            "H-R Diagram & Star Inspector",
            "3D Galactic Map",
            "Population Analytics",
            "600 DPI Print Studio",
            "Star Catalog",
            "Dedication & References",
        ]
    )

    with tab_hr:
        star_ids = df["source_id"].astype(int).tolist()
        if st.session_state["selected_source_id"] not in star_ids:
            st.session_state["selected_source_id"] = None

        col_sel, col_b1, col_b2, col_b3 = st.columns([3, 1, 1, 1])
        with col_sel:
            current_idx = (
                star_ids.index(st.session_state["selected_source_id"]) + 1
                if st.session_state["selected_source_id"] in star_ids
                else 0
            )
            chosen_label = st.selectbox(
                "Target Star Inspector (Click a dot on the chart OR select/type a Gaia ID here):",
                options=["— Select a star to launch 3D Model —"] + [str(sid) for sid in star_ids],
                index=current_idx,
            )
            if chosen_label != "— Select a star to launch 3D Model —":
                st.session_state["selected_source_id"] = int(chosen_label)

        with col_b1:
            st.write("")
            st.write("")
            if st.button("Brightest Star", use_container_width=True):
                st.session_state["selected_source_id"] = int(df.loc[df["abs_mag_g"].idxmin(), "source_id"])
                st.rerun()
        with col_b2:
            st.write("")
            st.write("")
            if st.button("Closest Star", use_container_width=True):
                st.session_state["selected_source_id"] = int(df.loc[df["distance_pc"].idxmin(), "source_id"])
                st.rerun()
        with col_b3:
            st.write("")
            st.write("")
            if st.button("Hottest Star", use_container_width=True):
                st.session_state["selected_source_id"] = int(df.loc[df["bp_rp"].idxmin(), "source_id"])
                st.rerun()

        fig_hr = build_hr_diagram(
            df,
            title=f"Hertzsprung-Russell Diagram — {query_label}",
            color_mode=color_mode,
            show_benchmarks=show_benchmarks,
            animate_evolution=animate_evolution,
            selected_mass_track=selected_mass_track,
            compare_all_tracks=compare_all_tracks,
            msto_info=msto_info,
            selected_source_id=st.session_state["selected_source_id"],
        )

        event = st.plotly_chart(
            fig_hr,
            use_container_width=True,
            on_select="rerun",
            selection_mode="points",
            key="hr_scatter_chart",
        )

        if event and getattr(event, "selection", None) and event.selection.get("points"):
            pt = event.selection["points"][0]
            clicked_id = None
            if pt.get("customdata"):
                clicked_id = int(pt["customdata"][0])
            elif "point_index" in pt and "curve_number" in pt:
                p_idx = pt["point_index"]
                c_num = pt["curve_number"]
                if color_mode == "Realistic Star Temperature":
                    if p_idx < len(df):
                        clicked_id = int(df.iloc[p_idx]["source_id"])
                else:
                    stages = list(df["stage"].unique())
                    if c_num < len(stages):
                        sub = df[df["stage"] == stages[c_num]]
                        if p_idx < len(sub):
                            clicked_id = int(sub.iloc[p_idx]["source_id"])
            if clicked_id is not None and clicked_id != st.session_state["selected_source_id"]:
                st.session_state["selected_source_id"] = clicked_id
                st.rerun()

        if st.session_state["selected_source_id"] is not None:
            sel_df = df[df["source_id"].astype(int) == int(st.session_state["selected_source_id"])]
            if not sel_df.empty:
                star_row = sel_df.iloc[0]
                st.divider()
                head_col, close_col = st.columns([6, 1])
                with head_col:
                    st.subheader(f"Target Star Telemetry · Gaia DR3 {int(star_row['source_id'])}")
                with close_col:
                    if st.button("Close", use_container_width=True):
                        st.session_state["selected_source_id"] = None
                        st.rerun()

                col_3d, col_info = st.columns([1.2, 1])
                with col_3d:
                    st.plotly_chart(build_single_star_3d_model(star_row), use_container_width=True)
                with col_info:
                    teff = star_row["teff_gspphot"]
                    teff_str = f"{teff:,.0f} K" if pd.notna(teff) else "N/A"
                    st.markdown(
                        f"""
                        * **Evolutionary Stage:** `{star_row['stage']}` ({star_row['cluster_prob'] * 100:.1f}% GMM confidence)
                        * **Distance from Earth:** `{star_row['distance_pc']:.2f} pc` (`{star_row['distance_pc'] * 3.26156:.1f} light-years`)
                        * **Luminosity:** `{star_row['luminosity_solar']:.3e} × Solar`
                        * **Effective Temperature:** `{teff_str}`
                        * **Absolute Magnitude (M_G):** `{star_row['abs_mag_g']:.2f} mag`
                        * **Color Index (BP - RP):** `{star_row['bp_rp']:.3f}`
                        * **Sky Coordinates (ICRS):** `RA {star_row['ra']:.4f}°`, `Dec {star_row['dec']:.4f}°`
                        * **3D Galactic Position:** `X={star_row['x_pc']:.1f}`, `Y={star_row['y_pc']:.1f}`, `Z={star_row['z_pc']:.1f} pc`
                        * **Tangential Velocity:** `{star_row['v_tan_kms']:.1f} km/s`
                        """
                    )

    with tab_3d:
        fig_3d = build_3d_star_map(
            df,
            show_velocity_vectors=show_velocity_vectors,
            selected_source_id=st.session_state["selected_source_id"],
        )
        st.plotly_chart(fig_3d, use_container_width=True)

    with tab_stats:
        col_left, col_right = st.columns([3, 2])
        with col_left:
            st.plotly_chart(build_population_breakdown(df), use_container_width=True)
        with col_right:
            st.subheader("Astrophysical Field Summary")
            brightest = df.loc[df["abs_mag_g"].idxmin()]
            closest = df.loc[df["distance_pc"].idxmin()]
            st.markdown(
                f"""
                * **Peak Luminosity Source:** Gaia `{int(brightest['source_id'])}` ({brightest['luminosity_solar']:.1f}× Solar)
                * **Nearest Source:** Gaia `{int(closest['source_id'])}` ({closest['distance_pc']:.2f} pc)
                * **Median Tangential Velocity:** `{df['v_tan_kms'].median():.1f} km/s`
                * **Mean GMM Posterior Confidence:** `{df['cluster_prob'].mean() * 100:.1f}%`
                """
            )

    with tab_poster:
        st.subheader("600 DPI Observatory Poster Generator")
        poster_style = st.radio(
            "Export Style",
            ["Scientific Poster (Axes, Title & Legend)", "Borderless Space Art Print"],
            horizontal=True,
        )
        if st.button("Render 600 DPI PNG Poster", type="primary"):
            with st.spinner("Rendering ultra-high-resolution 600 DPI figure..."):
                png_bytes = render_hr_poster_png(
                    df,
                    title=f"Hertzsprung-Russell Diagram — {query_label}",
                    subtitle=f"{len(df):,} verified Gaia DR3 stars · Median distance {df['distance_pc'].median():.1f} pc",
                    borderless=(poster_style == "Borderless Space Art Print"),
                )
                st.image(png_bytes, caption="600 DPI Preview", use_container_width=True)
                st.download_button(
                    "Download 600 DPI PNG",
                    data=png_bytes,
                    file_name="gaia_hr_poster_600dpi.png",
                    mime="image/png",
                )

    with tab_data:
        st.dataframe(df.head(250), use_container_width=True)
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download Full Enriched Catalog (CSV)",
            csv,
            "gaia_hr_catalog.csv",
            "text/csv",
        )

    with tab_about:
        render_dedication_and_references()
else:
    st.info("Configure your observation parameters in the sidebar and click **Fetch Live Gaia Data** to begin.")
    with st.expander("View Dedication & Scientific References"):
        render_dedication_and_references()

render_footer_privacy()
