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
    Renders a 600 DPI publication-grade Hertzsprung-Russell diagram poster
    using Matplotlib and returns raw PNG bytes for instant download.
    """
    is_borderless = bool(borderless) if borderless is not None else bool(borderless_art)

    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(10, 12), dpi=dpi)
    fig.patch.set_facecolor("#040710")
    ax.set_facecolor("#040710")

    # Scale point size dynamically based on star count so dense fields look crisp
    n_stars = len(df)
    pt_size = np.clip(18000.0 / max(n_stars, 500), 0.35, 6.0)

    if color_mode == "Realistic Star Temperature":
        sc = ax.scatter(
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
            cbar = plt.colorbar(sc, ax=ax, pad=0.02, shrink=0.72)
            cbar.set_label("Gaia Color Index (BP - RP)", color="#CBD5E1", fontsize=9)
            cbar.ax.yaxis.set_tick_params(color="#94A3B8", labelsize=8)
    else:
        for stage, color in STAGE_PALETTE.items():
            sub = df[df["stage"] == stage]
            if not sub.empty:
                ax.scatter(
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
            leg = ax.legend(
                loc="lower left",
                frameon=True,
                facecolor="#0B1224",
                edgecolor="#1E293B",
                fontsize=8.5,
                markerscale=2.5,
            )
            for text in leg.get_texts():
                text.set_color("#E2E8F0")

    # Astronomical magnitude convention: brighter stars at top
    ax.invert_yaxis()
    ax.set_xlim(-0.5, 3.6)
    ax.set_ylim(17.5, -8.5)

    if is_borderless:
        ax.axis("off")
        fig.text(
            0.5,
            0.035,
            title.upper(),
            ha="center",
            va="center",
            color="#F8FAFC",
            fontsize=13,
            fontweight="bold",
            family="monospace",
        )
        if subtitle:
            fig.text(
                0.5,
                0.018,
                subtitle,
                ha="center",
                va="center",
                color="#64748B",
                fontsize=8.5,
                family="monospace",
            )
        plt.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.06)
    else:
        ax.set_title(title, fontsize=14, fontweight="bold", color="#F8FAFC", pad=16)
        ax.set_xlabel(
            "Color Index (BP - RP)  [Hot Blue  ← →  Cool Red]",
            fontsize=10,
            color="#CBD5E1",
            labelpad=10,
        )
        ax.set_ylabel(
            "Absolute Magnitude M_G  [Brighter ↑]",
            fontsize=10,
            color="#CBD5E1",
            labelpad=10,
        )
        ax.tick_params(colors="#94A3B8", labelsize=8.5)
        ax.grid(True, linestyle="--", linewidth=0.4, color="#38BDF8", alpha=0.14)
        for spine in ax.spines.values():
            spine.set_edgecolor("#1E293B")
        if subtitle:
            fig.text(
                0.98,
                0.012,
                subtitle,
                ha="right",
                va="bottom",
                color="#64748B",
                fontsize=7.5,
                family="monospace",
            )
        plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, facecolor=fig.get_facecolor())
    plt.close(fig)
    buf.seek(0)
    return buf.getvalue()
