import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

STAGE_COLORS = {
    "Upper Main Sequence": "#38BDF8",
    "Lower Main Sequence": "#FBBF24",
    "Red Giant / Supergiant": "#F43F5E",
    "White Dwarf": "#A78BFA",
}

STAR_COLORSCALE = [
    [0.00, "#9BB0FF"],
    [0.18, "#CAD7FF"],
    [0.32, "#F8F7FF"],
    [0.45, "#FFF4EA"],
    [0.62, "#FFD2A1"],
    [1.00, "#FF6B4A"],
]

FAMOUS_STARS = [
    (-0.01, 1.42, "Sirius A", "bottom left"),
    (0.00, 0.58, "Vega", "top left"),
    (0.82, 4.67, "Sol (Sun)", "bottom right"),
    (1.23, -0.30, "Arcturus", "top right"),
    (2.14, -5.85, "Betelgeuse", "top center"),
    (2.80, 15.50, "Proxima Centauri", "top left"),
]

MASS_EVOLUTION_TRACKS = {
    "0.5 M☉ (Red Dwarf)": {
        "color": "#FB7185",
        "points": [
            (2.40, 9.80, "0.05 Gyr — Pre-Main Sequence Collapse"),
            (2.15, 10.60, "5.00 Gyr — Core Hydrogen Burning"),
            (2.10, 10.45, "40.0 Gyr — Mid Main Sequence"),
            (2.02, 10.10, "80.0 Gyr — Late Main Sequence"),
            (1.85, 9.40, "100+ Gyr — Blue Dwarf Transition"),
        ],
    },
    "1.0 M☉ (Sun-Like Star)": {
        "color": "#38BDF8",
        "points": [
            (1.45, 3.20, "0.01 Gyr — Protostar Contraction"),
            (0.82, 4.67, "4.60 Gyr — Main Sequence (Current Sun)"),
            (0.88, 3.80, "10.0 Gyr — Core Hydrogen Exhaustion"),
            (1.05, 2.20, "11.2 Gyr — Subgiant Expansion"),
            (1.55, -0.80, "11.8 Gyr — Red Giant Tip"),
            (1.15, 0.45, "12.0 Gyr — Horizontal Branch"),
            (1.65, -2.10, "12.2 Gyr — Asymptotic Giant Branch"),
            (-0.15, 9.80, "12.4 Gyr — Hot White Dwarf Core"),
            (0.35, 13.50, "15.0 Gyr — Cooling White Dwarf"),
        ],
    },
    "15.0 M☉ (Blue Supergiant)": {
        "color": "#A78BFA",
        "points": [
            (-0.30, -4.80, "0.001 Gyr — O-Type Main Sequence"),
            (-0.22, -5.40, "8.0 Myr — Core Hydrogen Depletion"),
            (0.15, -5.80, "10.5 Myr — Blue Supergiant Crossing"),
            (0.95, -6.10, "11.2 Myr — Yellow Hypergiant Phase"),
            (1.95, -6.40, "12.0 Myr — Red Supergiant Core Collapse"),
        ],
    },
}


def bp_rp_to_hex(bp_rp: float) -> str:
    if pd.isna(bp_rp):
        return "#FFF4EA"
    if bp_rp < 0.0:
        return "#9BB0FF"
    if bp_rp < 0.35:
        return "#CAD7FF"
    if bp_rp < 0.65:
        return "#F8F7FF"
    if bp_rp < 1.00:
        return "#FFF4EA"
    if bp_rp < 1.50:
        return "#FFD2A1"
    return "#FF6B4A"


def build_hr_diagram(
    df: pd.DataFrame,
    title: str = "Hertzsprung-Russell Diagram",
    color_mode: str = "Evolutionary Stage (ML)",
    show_benchmarks: bool = True,
    animate_evolution: bool = True,
    selected_mass: str | None = None,
    selected_mass_track: str | None = None,
    compare_all_masses: bool = False,
    compare_all_tracks: bool = False,
    turnoff_point: dict | None = None,
    msto_info: dict | None = None,
    selected_source_id: int | None = None,
    **kwargs,
) -> go.Figure:
    active_mass_key = selected_mass_track or selected_mass or "1.0 M☉ (Sun-Like Star)"
    is_compare_all = bool(compare_all_tracks or compare_all_masses)
    active_msto = msto_info if msto_info is not None else turnoff_point

    n_stars = len(df)
    core_size = float(np.clip(26.0 / np.sqrt(max(n_stars, 100)) * 6.0, 2.8, 5.5))
    halo_size = core_size * 3.4
    core_opacity = 0.85 if n_stars <= 8000 else 0.72
    halo_opacity = 0.14 if n_stars <= 8000 else 0.065

    fig = go.Figure()

    if color_mode == "Realistic Star Temperature":
        fig.add_trace(
            go.Scattergl(
                x=df["bp_rp"],
                y=df["abs_mag_g"],
                mode="markers",
                marker=dict(
                    size=halo_size,
                    color=df["bp_rp"],
                    colorscale=STAR_COLORSCALE,
                    cmin=-0.3,
                    cmax=3.2,
                    opacity=halo_opacity,
                    line=dict(width=0),
                ),
                hoverinfo="skip",
                showlegend=False,
            )
        )
        fig.add_trace(
            go.Scattergl(
                x=df["bp_rp"],
                y=df["abs_mag_g"],
                mode="markers",
                customdata=df[["source_id", "stage", "distance_pc", "luminosity_solar", "teff_gspphot"]].to_numpy(),
                marker=dict(
                    size=core_size,
                    color=df["bp_rp"],
                    colorscale=STAR_COLORSCALE,
                    cmin=-0.3,
                    cmax=3.2,
                    opacity=core_opacity,
                    line=dict(width=0.4, color="rgba(255, 255, 255, 0.35)"),
                    colorbar=dict(
                        title=dict(text="BP - RP", font=dict(size=12, color="#CBD5E1")),
                        tickfont=dict(size=11, color="#94A3B8"),
                        len=0.75,
                    ),
                ),
                hovertemplate=(
                    "<b>Gaia %{customdata[0]}</b><br>"
                    "Stage: %{customdata[1]}<br>"
                    "BP - RP: %{x:.3f} | M_G: %{y:.2f}<br>"
                    "Dist: %{customdata[2]:.1f} pc | Lum: %{customdata[3]:.2e} L☉<br>"
                    "Teff: %{customdata[4]:.0f} K<extra></extra>"
                ),
                name="Stars",
                showlegend=False,
            )
        )
    else:
        for stage, color in STAGE_COLORS.items():
            sub = df[df["stage"] == stage]
            if sub.empty:
                continue

            fig.add_trace(
                go.Scattergl(
                    x=sub["bp_rp"],
                    y=sub["abs_mag_g"],
                    mode="markers",
                    marker=dict(
                        size=halo_size,
                        color=color,
                        opacity=halo_opacity,
                        line=dict(width=0),
                    ),
                    hoverinfo="skip",
                    showlegend=False,
                )
            )
            fig.add_trace(
                go.Scattergl(
                    x=sub["bp_rp"],
                    y=sub["abs_mag_g"],
                    mode="markers",
                    name=stage,
                    customdata=sub[["source_id", "distance_pc", "luminosity_solar", "teff_gspphot"]].to_numpy(),
                    marker=dict(
                        size=core_size,
                        color=color,
                        opacity=core_opacity,
                        line=dict(width=0.45, color="rgba(255, 255, 255, 0.40)"),
                    ),
                    hovertemplate=(
                        f"<b>{stage}</b><br>"
                        "Gaia ID: %{customdata[0]}<br>"
                        "BP - RP: %{x:.3f} | M_G: %{y:.2f}<br>"
                        "Dist: %{customdata[1]:.1f} pc | Lum: %{customdata[2]:.2e} L☉<br>"
                        "Teff: %{customdata[3]:.0f} K<extra></extra>"
                    ),
                )
            )

    fig.update_yaxes(
        autorange="reversed",
        title_text="Absolute Magnitude M_G  [Brighter ↑]",
        gridcolor="rgba(148, 163, 184, 0.07)",
        zeroline=False,
        title_font=dict(size=13, color="#CBD5E1"),
        tickfont=dict(size=11, color="#94A3B8"),
    )
    fig.update_xaxes(
        title_text="Color Index (BP - RP)  [Hot Blue ← → Cool Red]",
        gridcolor="rgba(148, 163, 184, 0.07)",
        zeroline=False,
        title_font=dict(size=13, color="#CBD5E1"),
        tickfont=dict(size=11, color="#94A3B8"),
    )

    if show_benchmarks:
        fig.add_trace(
            go.Scatter(
                x=[s[0] for s in FAMOUS_STARS],
                y=[s[1] for s in FAMOUS_STARS],
                mode="markers",
                marker=dict(
                    size=9,
                    symbol="diamond",
                    color="#FBBF24",
                    line=dict(width=1.5, color="#090A0F"),
                ),
                name="Reference Stars",
                text=[s[2] for s in FAMOUS_STARS],
                hoverinfo="text",
            )
        )
        for bx, by, bname, bpos in FAMOUS_STARS:
            fig.add_annotation(
                x=bx,
                y=by,
                text=bname,
                showarrow=False,
                xanchor="right" if "left" in bpos else ("left" if "right" in bpos else "center"),
                yanchor="bottom" if "top" in bpos else "top",
                xshift=-7 if "left" in bpos else (7 if "right" in bpos else 0),
                yshift=7 if "top" in bpos else -7,
                font=dict(size=10.5, color="#F8FAFC", family="Outfit, sans-serif"),
                bgcolor="rgba(9, 12, 20, 0.78)",
                bordercolor="rgba(148, 163, 184, 0.25)",
                borderwidth=1,
                borderpad=3,
            )

    if active_msto is not None:
        msto_x = active_msto.get("msto_bp_rp", active_msto.get("turnoff_bp_rp"))
        msto_y = active_msto.get("msto_abs_mag", active_msto.get("turnoff_abs_mag"))
        age_text = active_msto.get("age_label")
        if not age_text and "age_myr" in active_msto:
            age_myr = float(active_msto["age_myr"])
            age_text = f"{age_myr / 1000.0:.2f} Gyr" if age_myr >= 1000 else f"{age_myr:.0f} Myr"

        if msto_x is not None and msto_y is not None:
            fig.add_trace(
                go.Scatter(
                    x=[msto_x],
                    y=[msto_y],
                    mode="markers+text",
                    text=[f"MSTO ({age_text})"],
                    textposition="top left",
                    textfont=dict(size=11.5, color="#34D399", family="JetBrains Mono, monospace"),
                    marker=dict(
                        size=15,
                        symbol="star",
                        color="#34D399",
                        line=dict(width=1.5, color="#090A0F"),
                    ),
                    name="Cluster Turn-Off (MSTO)",
                )
            )

    if selected_source_id is not None:
        sel = df[df["source_id"].astype(int) == int(selected_source_id)]
        if not sel.empty:
            row = sel.iloc[0]
            fig.add_trace(
                go.Scatter(
                    x=[row["bp_rp"]],
                    y=[row["abs_mag_g"]],
                    mode="markers+text",
                    text=[f"Selected: {int(row['source_id'])}"],
                    textposition="bottom center",
                    textfont=dict(size=11.5, color="#38BDF8", family="JetBrains Mono, monospace"),
                    marker=dict(
                        size=18,
                        symbol="circle-open",
                        color="#38BDF8",
                        line=dict(width=3, color="#38BDF8"),
                    ),
                    name="Selected Star",
                )
            )

    if is_compare_all:
        for mass_label, track_data in MASS_EVOLUTION_TRACKS.items():
            pts = track_data["points"]
            fig.add_trace(
                go.Scatter(
                    x=[p[0] for p in pts],
                    y=[p[1] for p in pts],
                    mode="lines+markers",
                    line=dict(color=track_data["color"], width=2.2, dash="dot"),
                    marker=dict(size=6, color=track_data["color"]),
                    name=f"Track: {mass_label}",
                    text=[p[2] for p in pts],
                    hoverinfo="text+name",
                )
            )

    if animate_evolution:
        active_track = MASS_EVOLUTION_TRACKS.get(
            active_mass_key, MASS_EVOLUTION_TRACKS["1.0 M☉ (Sun-Like Star)"]
        )
        pts = active_track["points"]
        track_color = active_track["color"]
        track_x = [p[0] for p in pts]
        track_y = [p[1] for p in pts]
        track_labels = [p[2] for p in pts]

        if not is_compare_all:
            fig.add_trace(
                go.Scatter(
                    x=track_x,
                    y=track_y,
                    mode="lines",
                    line=dict(color=track_color, width=2, dash="dot"),
                    name=f"Track: {active_mass_key}",
                    hoverinfo="skip",
                )
            )

        fig.add_trace(
            go.Scatter(
                x=[track_x[0]],
                y=[track_y[0]],
                mode="markers+text",
                text=[track_labels[0]],
                textposition="bottom right",
                textfont=dict(size=11.5, color=track_color, family="JetBrains Mono, monospace"),
                marker=dict(size=15, color=track_color, line=dict(width=2, color="#FFFFFF")),
                name="Simulated Star",
            )
        )

        moving_trace_idx = len(fig.data) - 1
        frames = [
            go.Frame(
                data=[
                    go.Scatter(
                        x=[track_x[i]],
                        y=[track_y[i]],
                        text=[track_labels[i]],
                    )
                ],
                traces=[moving_trace_idx],
                name=f"step_{i}",
            )
            for i in range(len(pts))
        ]
        fig.frames = frames

        fig.update_layout(
            updatemenus=[
                dict(
                    type="buttons",
                    showactive=False,
                    x=0.01,
                    y=0.98,
                    xanchor="left",
                    yanchor="top",
                    bgcolor="#111622",
                    bordercolor="#2A354D",
                    font=dict(color="#F8FAFC", size=12),
                    buttons=[
                        dict(
                            label=f"▶ Simulate {active_mass_key.split(' ')[0]} Life Cycle",
                            method="animate",
                            args=[
                                None,
                                dict(
                                    frame=dict(duration=950, redraw=True),
                                    fromcurrent=True,
                                    transition=dict(duration=450),
                                ),
                            ],
                        ),
                        dict(
                            label="❚❚ Pause",
                            method="animate",
                            args=[
                                [None],
                                dict(frame=dict(duration=0, redraw=False), mode="immediate"),
                            ],
                        ),
                    ],
                )
            ]
        )

    fig.update_layout(
        title=dict(text=title, font=dict(size=17, color="#F8FAFC", family="Chakra Petch, sans-serif")),
        template="plotly_dark",
        paper_bgcolor="#070910",
        plot_bgcolor="#05070D",
        height=720,
        margin=dict(l=20, r=20, t=55, b=85),
        clickmode="event+select",
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.12,
            xanchor="left",
            x=0,
            font=dict(size=11.5, color="#CBD5E1"),
            bgcolor="rgba(0,0,0,0)",
            itemsizing="constant",
        ),
    )
    return fig


def build_3d_star_map(
    df: pd.DataFrame,
    show_vectors: bool = False,
    show_velocity_vectors: bool = False,
    selected_source_id: int | None = None,
    **kwargs,
) -> go.Figure:
    render_vectors = bool(show_velocity_vectors or show_vectors)

    sample = df.sample(min(len(df), 15000), random_state=42)
    x = sample["x_pc"]
    y = sample["y_pc"]
    z = sample["z_pc"]

    fig = go.Figure()

    for stage, color in STAGE_COLORS.items():
        mask = sample["stage"] == stage
        fig.add_trace(
            go.Scatter3d(
                x=x[mask],
                y=y[mask],
                z=z[mask],
                mode="markers",
                name=stage,
                marker=dict(size=2.4, color=color, opacity=0.82),
                hovertemplate=(
                    f"<b>{stage}</b><br>"
                    "X: %{x:.1f} pc | Y: %{y:.1f} pc | Z: %{z:.1f} pc<extra></extra>"
                ),
            )
        )

    max_r = float(np.percentile(sample["distance_pc"], 92))
    theta = np.linspace(0, 2 * np.pi, 90)
    for ring_frac, opacity in [(0.5, 0.16), (1.0, 0.24)]:
        r = max_r * ring_frac
        fig.add_trace(
            go.Scatter3d(
                x=r * np.cos(theta),
                y=r * np.sin(theta),
                z=np.zeros_like(theta),
                mode="lines",
                line=dict(color=f"rgba(152, 161, 178, {opacity})", width=1.5),
                showlegend=False,
                hoverinfo="skip",
            )
        )

    if render_vectors and all(c in sample.columns for c in ["vx_kms", "vy_kms", "vz_kms"]):
        vec_sample = sample.sample(min(len(sample), 400), random_state=7)
        fig.add_trace(
            go.Cone(
                x=vec_sample["x_pc"],
                y=vec_sample["y_pc"],
                z=vec_sample["z_pc"],
                u=vec_sample["vx_kms"],
                v=vec_sample["vy_kms"],
                w=vec_sample["vz_kms"],
                sizemode="scaled",
                sizeref=1.8,
                colorscale=[[0, "#38BDF8"], [1, "#FBBF24"]],
                showscale=False,
                name="Velocity Vectors (km/s)",
            )
        )

    fig.add_trace(
        go.Scatter3d(
            x=[0],
            y=[0],
            z=[0],
            mode="markers+text",
            text=["Solar System"],
            textposition="top center",
            textfont=dict(color="#FBBF24", size=11, family="JetBrains Mono, monospace"),
            marker=dict(size=6, color="#FBBF24", line=dict(width=1.5, color="#090A0F")),
            name="Origin (Sol)",
        )
    )

    if selected_source_id is not None:
        sel = df[df["source_id"].astype(int) == int(selected_source_id)]
        if not sel.empty:
            row = sel.iloc[0]
            fig.add_trace(
                go.Scatter3d(
                    x=[row["x_pc"]],
                    y=[row["y_pc"]],
                    z=[row["z_pc"]],
                    mode="markers+text",
                    text=[f"Gaia {int(row['source_id'])}"],
                    textposition="top center",
                    textfont=dict(color="#38BDF8", size=12, family="JetBrains Mono, monospace"),
                    marker=dict(
                        size=9,
                        symbol="diamond",
                        color="#38BDF8",
                        line=dict(width=2, color="#FFFFFF"),
                    ),
                    name="Selected Star",
                )
            )

    angles = np.linspace(0, 2 * np.pi, 36, endpoint=False)
    frames = [
        go.Frame(
            layout=dict(
                scene_camera=dict(
                    eye=dict(x=1.65 * np.cos(a), y=1.65 * np.sin(a), z=0.65)
                )
            )
        )
        for a in angles
    ]
    fig.frames = frames

    fig.update_layout(
        title=dict(
            text="3D Galactic Neighborhood Projection (Parsecs from Sol)",
            font=dict(size=17, color="#F8FAFC", family="Chakra Petch, sans-serif"),
        ),
        template="plotly_dark",
        paper_bgcolor="#0B0E17",
        height=700,
        margin=dict(l=0, r=0, t=55, b=70),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.05,
            xanchor="left",
            x=0,
            font=dict(size=11.5, color="#CBD5E1"),
        ),
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                x=0.01,
                y=0.96,
                bgcolor="#111622",
                bordercolor="#2A354D",
                font=dict(color="#F8FAFC", size=12),
                buttons=[
                    dict(
                        label="▶ Auto-Orbit Camera",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(duration=80, redraw=False),
                                fromcurrent=True,
                                transition=dict(duration=0),
                            ),
                        ],
                    ),
                    dict(
                        label="❚❚ Stop",
                        method="animate",
                        args=[
                            [None],
                            dict(frame=dict(duration=0, redraw=False), mode="immediate"),
                        ],
                    ),
                ],
            )
        ],
        scene=dict(
            xaxis=dict(title="X (pc)", backgroundcolor="#090C14", gridcolor="rgba(148, 163, 184, 0.10)"),
            yaxis=dict(title="Y (pc)", backgroundcolor="#0B0E17", gridcolor="rgba(148, 163, 184, 0.10)"),
            zaxis=dict(title="Z (pc)", backgroundcolor="#090C14", gridcolor="rgba(148, 163, 184, 0.10)"),
        ),
    )
    return fig


def build_single_star_3d_model(star_row: pd.Series) -> go.Figure:
    star_color = bp_rp_to_hex(star_row.get("bp_rp", 0.82))
    lum = float(star_row.get("luminosity_solar", 1.0))
    radius_scale = float(np.clip(1.0 + 0.22 * np.log10(max(lum, 1e-4)), 0.65, 2.2))

    u = np.linspace(0, 2 * np.pi, 44)
    v = np.linspace(0, np.pi, 32)
    x = radius_scale * np.outer(np.cos(u), np.sin(v))
    y = radius_scale * np.outer(np.sin(u), np.sin(v))
    z = radius_scale * np.outer(np.ones(np.size(u)), np.cos(v))

    granulation = (
        0.85
        + 0.08 * np.sin(6 * u[:, None]) * np.cos(6 * v[None, :])
        + 0.07 * np.cos(11 * u[:, None] + 4 * v[None, :])
    )

    fig = go.Figure()

    fig.add_trace(
        go.Surface(
            x=x,
            y=y,
            z=z,
            surfacecolor=granulation,
            colorscale=[[0.0, "#1E293B"], [0.45, star_color], [1.0, "#FFFFFF"]],
            cmin=0.65,
            cmax=1.05,
            showscale=False,
            hoverinfo="skip",
        )
    )

    fig.add_trace(
        go.Surface(
            x=x * 1.24,
            y=y * 1.24,
            z=z * 1.24,
            surfacecolor=np.ones_like(z),
            colorscale=[[0.0, star_color], [1.0, star_color]],
            opacity=0.18,
            showscale=False,
            hoverinfo="skip",
        )
    )

    t = np.linspace(0, 2 * np.pi, 100)
    r1 = radius_scale * 1.75
    fig.add_trace(
        go.Scatter3d(
            x=r1 * np.cos(t),
            y=r1 * np.sin(t) * np.cos(np.deg2rad(22)),
            z=r1 * np.sin(t) * np.sin(np.deg2rad(22)),
            mode="lines",
            line=dict(color="rgba(251, 191, 36, 0.35)", width=2),
            showlegend=False,
            hoverinfo="skip",
        )
    )

    angles = np.linspace(0, 2 * np.pi, 36, endpoint=False)
    frames = [
        go.Frame(
            layout=dict(
                scene_camera=dict(
                    eye=dict(x=2.4 * np.cos(a), y=2.4 * np.sin(a), z=0.65)
                )
            )
        )
        for a in angles
    ]
    fig.frames = frames

    fig.update_layout(
        title=dict(
            text=f"3D Photosphere Model (Relative Scale: {radius_scale:.2f}×)",
            font=dict(size=14, color="#CBD5E1", family="Chakra Petch, sans-serif"),
        ),
        template="plotly_dark",
        paper_bgcolor="#0B0E17",
        height=390,
        margin=dict(l=0, r=0, t=40, b=0),
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                x=0.02,
                y=0.04,
                xanchor="left",
                yanchor="bottom",
                bgcolor="#111622",
                bordercolor="#2A354D",
                font=dict(color="#F8FAFC", size=11),
                buttons=[
                    dict(
                        label="▶ Rotate 3D Star",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(duration=70, redraw=False),
                                fromcurrent=True,
                                transition=dict(duration=0),
                            ),
                        ],
                    ),
                    dict(
                        label="❚❚ Stop",
                        method="animate",
                        args=[
                            [None],
                            dict(frame=dict(duration=0, redraw=False), mode="immediate"),
                        ],
                    ),
                ],
            )
        ],
        scene=dict(
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
            bgcolor="#090C14",
        ),
    )
    return fig


def build_population_breakdown(df: pd.DataFrame) -> go.Figure:
    counts = df["stage"].value_counts().reset_index()
    counts.columns = ["Stage", "Count"]

    fig = px.bar(
        counts,
        x="Count",
        y="Stage",
        orientation="h",
        color="Stage",
        color_discrete_map=STAGE_COLORS,
        text="Count",
    )
    fig.update_traces(texttemplate="%{text:,}", textposition="outside")
    fig.update_layout(
        title=dict(
            text="Stellar Population Distribution",
            font=dict(size=17, color="#F8FAFC", family="Chakra Petch, sans-serif"),
        ),
        template="plotly_dark",
        paper_bgcolor="#0B0E17",
        plot_bgcolor="#090C14",
        showlegend=False,
        height=400,
        margin=dict(l=20, r=50, t=55, b=20),
        xaxis=dict(gridcolor="rgba(148, 163, 184, 0.08)"),
        yaxis=dict(title=""),
    )
    return fig
