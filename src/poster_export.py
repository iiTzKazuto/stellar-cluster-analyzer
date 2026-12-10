import io
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

STAGE_PALETTE = {
    "Upper Main Sequence": "#38BDF8",
    "Lower Main Sequence": "#FBBF24",
    "Red Giant / Supergiant": "#F43F5E",
    "White Dwarf": "#A78BFA",
}

def render_hr_poster_png(
    df: pd.DataFrame,
    title: str = "Hertzsprung-Russell Diagram",
    subtitle: str = "",
    color_mode: str = "Evolutionary Stage (ML)",
    borderless_art: bool = False,
    borderless: bool | None = None,
    dpi: int = 600,
    **kwargs,
) -> bytes:
    """
    Renders a 600 DPI dual-panel observatory poster (H-R Diagram + Galactic X-Y Map)
    using Matplotlib and returns raw PNG bytes for instant download.
    """
    is_borderless = bool(borderless) if borderless is not None else bool(borderless_art)
    has_spatial = all(c in df.columns for c in ["x_pc", "y_pc"])

    plt.style.use("dark_background")
    if has_spatial:
        fig, (ax_hr, ax_map) = plt.subplots(
            1, 2, figsize=(16, 9.5), dpi=dpi, gridspec_kw={"width_ratios": [1.15, 1.0]}
        )
    else:
        fig, ax_hr = plt.subplots(figsize=(10, 12), dpi=dpi)
        ax_map = None

    fig.patch.set_facecolor("#040710")
    ax_hr.set_facecolor("#040710")
    if ax_map is not None:
        ax_map.set_facecolor("#040710")

    n_stars = len(df)
    pt_size = np.clip(18000.0 / max(n_stars, 500), 0.35, 6.0)

    # --- Panel 1: Hertzsprung-Russell Diagram ---
    if color_mode == "Realistic Star Temperature":
        sc = ax_hr.scatter(
            df["bp_rp"],
            df["abs_mag_g"],
            c=df["bp_rp"],
            cmap="RdYlBu_r",
            vmin=-0.3,
            vmax=3.0,
            s=pt_size,
            alpha=0.82,
            edgecolors="none",
            rasterized=True,
        )
        if not is_borderless:
            cbar = plt.colorbar(sc, ax=ax_hr, pad=0.02, shrink=0.72)
            cbar.set_label("Gaia Color Index (BP - RP)", color="#CBD5E1", fontsize=9)
            cbar.ax.yaxis.set_tick_params(color="#94A3B8", labelsize=8)
    else:
        for stage, color in STAGE_PALETTE.items():
            sub = df[df["stage"] == stage]
            if not sub.empty:
                ax_hr.scatter(
                    sub["bp_rp"],
                    sub["abs_mag_g"],
                    c=color,
                    s=pt_size,
                    alpha=0.82,
                    edgecolors="none",
                    label=f"{stage} ({len(sub):,})",
                    rasterized=True,
                )
        if not is_borderless:
            leg = ax_hr.legend(
                loc="lower left",
                frameon=True,
                facecolor="#0B1224",
                edgecolor="#1E293B",
                fontsize=8.5,
                markerscale=2.5,
            )
            for text in leg.get_texts():
                text.set_color("#E2E8F0")

    ax_hr.invert_yaxis()
    ax_hr.set_xlim(-0.5, 3.6)
    ax_hr.set_ylim(17.5, -8.5)

    # --- Panel 2: Galactic X-Y Spatial Projection ---
    if ax_map is not None:
        if color_mode == "Realistic Star Temperature":
            ax_map.scatter(
                df["x_pc"],
                df["y_pc"],
                c=df["bp_rp"],
                cmap="RdYlBu_r",
                vmin=-0.3,
                vmax=3.0,
                s=pt_size * 0.9,
                alpha=0.78,
                edgecolors="none",
                rasterized=True,
            )
        else:
            for stage, color in STAGE_PALETTE.items():
                sub = df[df["stage"] == stage]
                if not sub.empty:
                    ax_map.scatter(
                        sub["x_pc"],
                        sub["y_pc"],
                        c=color,
                        s=pt_size * 0.9,
                        alpha=0.78,
                        edgecolors="none",
                        rasterized=True,
                    )

        # Solar System origin marker + concentric parsec rings
        ax_map.scatter([0], [0], color="#FBBF24", s=45, marker="*", zorder=10, label="Sol (Origin)")
        if "distance_pc" in df.columns and not df.empty:
            max_r = float(np.percentile(df["distance_pc"], 90))
            theta = np.linspace(0, 2 * np.pi, 180)
            for frac in [0.5, 1.0]:
                r = max_r * frac
                ax_map.plot(
                    r * np.cos(theta),
                    r * np.sin(theta),
                    linestyle="--",
                    linewidth=0.6,
                    color="#38BDF8",
                    alpha=0.22,
                )
        ax_map.set_aspect("equal", adjustable="datalim")

    # --- Styling & Layout ---
    if is_borderless:
        ax_hr.axis("off")
        if ax_map is not None:
            ax_map.axis("off")
        fig.text(
            0.5,
            0.042,
            title.upper(),
            ha="center",
            va="center",
            color="#F8FAFC",
            fontsize=14,
            fontweight="bold",
            family="monospace",
        )
        if subtitle:
            fig.text(
                0.5,
                0.020,
                subtitle,
                ha="center",
                va="center",
                color="#64748B",
                fontsize=9,
                family="monospace",
            )
        plt.subplots_adjust(left=0.02, right=0.98, top=0.97, bottom=0.07, wspace=0.04)
    else:
        fig.suptitle(title, fontsize=15, fontweight="bold", color="#F8FAFC", y=0.96)
        ax_hr.set_title("Hertzsprung-Russell Diagnostic", fontsize=11, color="#94A3B8", pad=10)
        ax_hr.set_xlabel(
            "Color Index (BP - RP)  [Hot Blue  ← →  Cool Red]",
            fontsize=9.5,
            color="#CBD5E1",
            labelpad=8,
        )
        ax_hr.set_ylabel(
            "Absolute Magnitude M_G  [Brighter ↑]",
            fontsize=9.5,
            color="#CBD5E1",
            labelpad=8,
        )
        ax_hr.tick_params(colors="#94A3B8", labelsize=8.5)
        ax_hr.grid(True, linestyle="--", linewidth=0.4, color="#38BDF8", alpha=0.14)
        for spine in ax_hr.spines.values():
            spine.set_edgecolor("#1E293B")

        if ax_map is not None:
            ax_map.set_title("Galactic Plane Spatial Projection (X-Y)", fontsize=11, color="#94A3B8", pad=10)
            ax_map.set_xlabel("Galactic X (Parsecs from Sol)", fontsize=9.5, color="#CBD5E1", labelpad=8)
            ax_map.set_ylabel("Galactic Y (Parsecs from Sol)", fontsize=9.5, color="#CBD5E1", labelpad=8)
            ax_map.tick_params(colors="#94A3B8", labelsize=8.5)
            ax_map.grid(True, linestyle="--", linewidth=0.4, color="#38BDF8", alpha=0.14)
            for spine in ax_map.spines.values():
                spine.set_edgecolor("#1E293B")

        if subtitle:
            fig.text(
                0.985,
                0.012,
                subtitle,
                ha="right",
                va="bottom",
                color="#64748B",
                fontsize=8,
                family="monospace",
            )
        plt.tight_layout(rect=[0, 0.03, 1, 0.93])

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, facecolor=fig.get_facecolor())
    plt.close(fig)
    buf.seek(0)
    return buf.getvalue()
