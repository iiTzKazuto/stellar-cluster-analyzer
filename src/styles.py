import streamlit as st
import streamlit.components.v1 as components


def apply_space_theme() -> None:
    """
    Injects a full-screen, hardware-accelerated HTML5 Canvas deep-sky planetarium
    background behind transparent Streamlit containers, animated sidebar telemetry,
    full-banner observatory animations, and space-themed interactive button hover & click animations.
    """
    st.markdown(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet">

        <style>
        /* Apply custom stellar fonts globally without touching Material Symbol icon spans */
        .stApp,
        .stApp p,
        .stApp span:not([data-testid="stIconMaterial"]):not(.material-symbols-rounded):not(.material-icons),
        .stApp div,
        .stApp label,
        .stApp li,
        .stApp td,
        .stApp th {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        /* Preserve Streamlit's native Material Symbols icon font */
        [data-testid="stIconMaterial"],
        .material-symbols-rounded,
        .material-icons {
            font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important;
            font-weight: normal !important;
            font-style: normal !important;
            letter-spacing: normal !important;
            text-transform: none !important;
        }

        /* Make Streamlit root containers transparent so the live planetarium canvas shines through */
        html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background: transparent !important;
            color: #F1F5F9;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        #MainMenu, footer {
            visibility: hidden;
        }

        /* Animated Frosted Cosmic Sidebar */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(7, 12, 26, 0.68) 0%, rgba(4, 8, 18, 0.78) 100%) !important;
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-right: 1px solid rgba(56, 189, 248, 0.22);
            box-shadow: 6px 0 28px rgba(0, 0, 0, 0.55);
            overflow: hidden;
        }

        [data-testid="stSidebar"]::before {
            content: "";
            position: absolute;
            top: 0; left: 0;
            width: 200%; height: 200%;
            background-image:
                radial-gradient(1.2px 1.2px at 28px 42px, rgba(255, 255, 255, 0.65), transparent),
                radial-gradient(1.5px 1.5px at 88px 130px, rgba(56, 189, 248, 0.75), transparent),
                radial-gradient(1px 1px at 145px 75px, rgba(253, 224, 71, 0.65), transparent),
                radial-gradient(1.3px 1.3px at 195px 210px, rgba(255, 255, 255, 0.55), transparent),
                radial-gradient(1px 1px at 60px 260px, rgba(186, 230, 253, 0.65), transparent);
            background-size: 240px 300px;
            animation: sidebarStarDrift 55s linear infinite;
            pointer-events: none;
            z-index: 0;
        }

        [data-testid="stSidebar"]::after {
            content: "";
            position: absolute;
            top: -40%; right: 0;
            width: 2px; height: 35%;
            background: linear-gradient(180deg, transparent, #38BDF8, #FBBF24, transparent);
            box-shadow: 0 0 10px rgba(56, 189, 248, 0.65);
            animation: sidebarBorderPulse 7s ease-in-out infinite;
            pointer-events: none;
            z-index: 2;
        }

        @keyframes sidebarStarDrift {
            from { transform: translate3d(0, 0, 0); }
            to { transform: translate3d(-120px, -300px, 0); }
        }

        @keyframes sidebarBorderPulse {
            0% { top: -35%; opacity: 0; }
            25% { opacity: 1; }
            75% { opacity: 1; }
            100% { top: 115%; opacity: 0; }
        }

        [data-testid="stSidebar"] > div:first-child {
            background: transparent !important;
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 700 !important;
            font-size: 13px !important;
            letter-spacing: 1.6px !important;
            text-transform: uppercase;
            color: #FBBF24 !important;
            margin-top: 8px;
            padding-bottom: 4px;
            border-bottom: 1px solid rgba(251, 191, 36, 0.22);
            text-shadow: 0 0 12px rgba(251, 191, 36, 0.28);
        }

        [data-testid="stSidebar"] label p,
        [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            font-size: 14px !important;
            letter-spacing: 0.2px;
            color: #F8FAFC !important;
            transition: color 0.2s ease, transform 0.2s ease;
        }

        [data-testid="stSidebar"] label:hover p {
            color: #7DD3FC !important;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-weight: 500 !important;
            font-size: 13.5px !important;
            color: #CBD5E1;
        }

        [data-testid="stSidebar"] [data-baseweb="radio"],
        [data-testid="stSidebar"] [data-baseweb="checkbox"] {
            transition: transform 0.18s ease;
        }

        [data-testid="stSidebar"] [data-baseweb="radio"]:hover,
        [data-testid="stSidebar"] [data-baseweb="checkbox"]:hover {
            transform: translateX(3px);
        }

        [data-testid="stSidebar"] [data-baseweb="select"] > div,
        [data-testid="stSidebar"] [data-baseweb="input"] > div {
            background-color: rgba(12, 18, 34, 0.78) !important;
            border-color: rgba(148, 163, 184, 0.22) !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }

        [data-testid="stSidebar"] [data-baseweb="select"] > div:hover,
        [data-testid="stSidebar"] [data-baseweb="input"] > div:hover {
            border-color: #38BDF8 !important;
            box-shadow: 0 0 12px rgba(56, 189, 248, 0.22);
        }

        [data-testid="stSidebar"] [data-baseweb="select"] div,
        [data-testid="stSidebar"] [data-baseweb="select"] span {
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 13.5px !important;
            font-weight: 500 !important;
        }

        [data-testid="stSidebar"] [data-testid="stThumbValue"],
        [data-testid="stSidebar"] [data-testid="stTickBarMin"],
        [data-testid="stSidebar"] [data-testid="stTickBarMax"],
        [data-testid="stSidebar"] input {
            font-family: 'JetBrains Mono', monospace !important;
            font-size: 12px !important;
            font-weight: 500 !important;
            font-variant-numeric: tabular-nums;
        }

        /* Translucent 3D Beveled KPI Metric Cards */
        [data-testid="stMetric"] {
            background: linear-gradient(180deg, rgba(14, 20, 36, 0.74) 0%, rgba(8, 12, 22, 0.82) 100%);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-top: 1px solid rgba(255, 255, 255, 0.16);
            border-radius: 10px;
            padding: 16px 20px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
            animation: cardEntrance 0.45s ease-out both;
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        [data-testid="stMetric"]:hover {
            transform: translateY(-2px);
            border-color: #38BDF8;
        }

        @keyframes cardEntrance {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }

        [data-testid="stMetricLabel"] p {
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 13px !important;
            font-weight: 600 !important;
            letter-spacing: 0.3px;
            color: #94A3B8 !important;
        }

        [data-testid="stMetricValue"],
        [data-testid="stMetricValue"] div {
            font-family: 'JetBrains Mono', monospace !important;
            font-weight: 600 !important;
            font-size: 24px !important;
            color: #F8FAFC !important;
            text-shadow: 0 0 14px rgba(56, 189, 248, 0.3);
        }

        /* =====================================================================
         * SPACE-THEMED INTERACTIVE BUTTON ANIMATIONS (HOVER + CLICK IGNITION)
         * ===================================================================== */

        /* 1. Primary Action Button (Solar Thruster Ignition + Warp Sweep + Shockwave Click) */
        div.stButton > button[kind="primary"] p {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 700 !important;
            font-size: 14px !important;
            letter-spacing: 0.6px;
            color: #07090F !important;
            position: relative;
            z-index: 2;
            transition: letter-spacing 0.25s ease, transform 0.2s ease;
        }

        div.stButton > button[kind="primary"] {
            position: relative;
            overflow: hidden;
            background: linear-gradient(135deg, #FDE047 0%, #F59E0B 55%, #D97706 100%);
            border: 1px solid #FEF08A;
            border-radius: 9px;
            box-shadow:
                0 4px 16px rgba(245, 158, 11, 0.38),
                inset 0 1px 0 rgba(255, 255, 255, 0.65);
            transition:
                transform 0.22s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.25s ease,
                filter 0.25s ease;
        }

        /* Hyperdrive light streak sweeping across primary button */
        div.stButton > button[kind="primary"]::before {
            content: "";
            position: absolute;
            top: 0; left: -130%;
            width: 60%; height: 100%;
            background: linear-gradient(
                90deg,
                transparent 0%,
                rgba(255, 255, 255, 0.72) 50%,
                transparent 100%
            );
            transform: skewX(-24deg);
            animation: btnSheen 4.8s ease-in-out infinite;
            z-index: 1;
            pointer-events: none;
        }

        /* Radial supernova shockwave ring triggered on click */
        div.stButton > button[kind="primary"]::after {
            content: "";
            position: absolute;
            top: 50%; left: 50%;
            width: 14px; height: 14px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(255, 255, 255, 0.95) 0%, rgba(56, 189, 248, 0.6) 50%, transparent 75%);
            transform: translate(-50%, -50%) scale(0);
            opacity: 0;
            pointer-events: none;
            z-index: 1;
        }

        @keyframes btnSheen {
            0%, 58% { left: -130%; }
            100% { left: 165%; }
        }

        /* Primary Hover: Thruster lift, corona glow & fast warp sweep */
        div.stButton > button[kind="primary"]:hover {
            transform: translateY(-2.5px) scale(1.015);
            filter: brightness(1.06);
            box-shadow:
                0 8px 26px rgba(245, 158, 11, 0.62),
                0 0 18px rgba(56, 189, 248, 0.42),
                inset 0 1px 0 rgba(255, 255, 255, 0.85);
        }

        div.stButton > button[kind="primary"]:hover p {
            letter-spacing: 0.9px;
        }

        div.stButton > button[kind="primary"]:hover::before {
            animation: btnWarpHover 0.75s cubic-bezier(0.22, 1, 0.36, 1) forwards;
        }

        @keyframes btnWarpHover {
            0% { left: -120%; }
            100% { left: 160%; }
        }

        /* Primary Click (:active): Recoil compression + shockwave burst */
        div.stButton > button[kind="primary"]:active {
            transform: translateY(1px) scale(0.965);
            box-shadow:
                0 2px 10px rgba(245, 158, 11, 0.5),
                0 0 28px rgba(56, 189, 248, 0.85);
            transition: transform 0.06s ease;
        }

        div.stButton > button[kind="primary"]:active::after {
            animation: cosmicShockwave 0.55s ease-out forwards;
        }

        @keyframes cosmicShockwave {
            0% {
                transform: translate(-50%, -50%) scale(0.2);
                opacity: 0.95;
            }
            100% {
                transform: translate(-50%, -50%) scale(18);
                opacity: 0;
            }
        }

        /* 2. Secondary & Download Buttons (Orbital Targeting Lock + Starlight Sweep + Click Pulse) */
        div.stButton > button[kind="secondary"] p,
        div.stDownloadButton > button p {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            font-size: 13px !important;
            letter-spacing: 0.3px;
            color: #E2E8F0 !important;
            position: relative;
            z-index: 2;
            transition: color 0.2s ease, transform 0.2s ease;
        }

        div.stButton > button[kind="secondary"],
        div.stDownloadButton > button {
            position: relative;
            overflow: hidden;
            background: linear-gradient(180deg, rgba(16, 23, 40, 0.85) 0%, rgba(9, 13, 24, 0.92) 100%);
            backdrop-filter: blur(8px);
            border: 1px solid rgba(56, 189, 248, 0.26);
            border-radius: 8px;
            box-shadow:
                0 3px 12px rgba(0, 0, 0, 0.45),
                inset 0 1px 0 rgba(255, 255, 255, 0.08);
            transition:
                transform 0.22s cubic-bezier(0.22, 1, 0.36, 1),
                border-color 0.22s ease,
                box-shadow 0.25s ease,
                background 0.25s ease;
        }

        /* Starlight scanner beam across secondary buttons on hover */
        div.stButton > button[kind="secondary"]::before,
        div.stDownloadButton > button::before {
            content: "";
            position: absolute;
            top: 0; left: -120%;
            width: 55%; height: 100%;
            background: linear-gradient(
                90deg,
                transparent 0%,
                rgba(56, 189, 248, 0.28) 50%,
                transparent 100%
            );
            transform: skewX(-22deg);
            transition: none;
            pointer-events: none;
            z-index: 1;
        }

        /* Cyan-gold orbital flash on secondary button click */
        div.stButton > button[kind="secondary"]::after,
        div.stDownloadButton > button::after {
            content: "";
            position: absolute;
            top: 50%; left: 50%;
            width: 12px; height: 12px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(125, 211, 252, 0.9) 0%, rgba(251, 191, 36, 0.45) 55%, transparent 75%);
            transform: translate(-50%, -50%) scale(0);
            opacity: 0;
            pointer-events: none;
            z-index: 1;
        }

        /* Secondary Hover: Zero-gravity lift + cyan telemetry rim glow + scanner sweep */
        div.stButton > button[kind="secondary"]:hover,
        div.stDownloadButton > button:hover {
            transform: translateY(-2px);
            border-color: #38BDF8;
            background: linear-gradient(180deg, rgba(22, 34, 58, 0.92) 0%, rgba(11, 18, 34, 0.96) 100%);
            box-shadow:
                0 6px 18px rgba(56, 189, 248, 0.28),
                0 0 12px rgba(56, 189, 248, 0.22),
                inset 0 1px 0 rgba(125, 211, 252, 0.35);
        }

        div.stButton > button[kind="secondary"]:hover p,
        div.stDownloadButton > button:hover p {
            color: #7DD3FC !important;
        }

        div.stButton > button[kind="secondary"]:hover::before,
        div.stDownloadButton > button:hover::before {
            animation: btnWarpHover 0.65s cubic-bezier(0.22, 1, 0.36, 1) forwards;
        }

        /* Secondary Click (:active): Tactile detent + starlight pulse */
        div.stButton > button[kind="secondary"]:active,
        div.stDownloadButton > button:active {
            transform: translateY(1px) scale(0.96);
            border-color: #FBBF24;
            box-shadow:
                0 0 20px rgba(251, 191, 36, 0.55),
                inset 0 0 10px rgba(56, 189, 248, 0.35);
            transition: transform 0.06s ease;
        }

        div.stButton > button[kind="secondary"]:active::after,
        div.stDownloadButton > button:active::after {
            animation: cosmicShockwave 0.5s ease-out forwards;
        }

        /* Navigation Tabs with smooth hover lift & glowing underline */
        button[data-baseweb="tab"] {
            transition: transform 0.2s ease, background-color 0.2s ease;
            border-radius: 6px 6px 0 0;
        }

        button[data-baseweb="tab"]:hover {
            transform: translateY(-1px);
            background-color: rgba(56, 189, 248, 0.07) !important;
        }

        button[data-baseweb="tab"] p {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            font-size: 14px !important;
            letter-spacing: 0.3px;
            transition: color 0.2s ease;
        }

        button[data-baseweb="tab"]:hover p {
            color: #7DD3FC !important;
        }

        button[data-baseweb="tab"][aria-selected="true"] p {
            color: #FBBF24 !important;
            text-shadow: 0 0 10px rgba(251, 191, 36, 0.35);
        }

        button[data-baseweb="tab"][aria-selected="true"] {
            border-bottom-color: #FBBF24 !important;
        }

        /* =====================================================================
         * ANIMATED FROSTED COSMIC HEADER HUD (FULL BANNER MOTION)
         * ===================================================================== */
        .obs-hud {
            position: relative;
            overflow: hidden;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
            background:
                radial-gradient(circle at 18% 35%, rgba(56, 189, 248, 0.16) 0%, transparent 50%),
                radial-gradient(circle at 82% 65%, rgba(251, 191, 36, 0.10) 0%, transparent 48%),
                linear-gradient(135deg, rgba(12, 18, 32, 0.80) 0%, rgba(15, 25, 46, 0.84) 50%, rgba(7, 10, 20, 0.88) 100%);
            background-size: 170% 170%;
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(56, 189, 248, 0.28);
            border-top: 1px solid rgba(186, 230, 253, 0.26);
            border-radius: 12px;
            padding: 18px 24px;
            margin-bottom: 20px;
            box-shadow:
                0 12px 32px rgba(0, 0, 0, 0.65),
                inset 0 0 26px rgba(56, 189, 248, 0.08);
            animation:
                bannerNebulaDrift 16s ease-in-out infinite alternate,
                bannerBorderPulse 6s ease-in-out infinite;
            transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.35s ease;
        }

        .obs-hud:hover {
            transform: translateY(-2px);
            box-shadow:
                0 16px 38px rgba(0, 0, 0, 0.78),
                0 0 26px rgba(56, 189, 248, 0.24),
                inset 0 0 34px rgba(56, 189, 248, 0.14);
        }

        /* Full-banner twinkling micro-starfield & sweeping telemetry scan beam */
        .obs-hud::before {
            content: "";
            position: absolute;
            inset: 0;
            background-image:
                radial-gradient(1.5px 1.5px at 12% 26%, rgba(255, 255, 255, 0.8) 50%, transparent 100%),
                radial-gradient(1.1px 1.1px at 27% 76%, rgba(186, 230, 253, 0.75) 50%, transparent 100%),
                radial-gradient(2px 2px at 46% 20%, rgba(253, 224, 71, 0.7) 50%, transparent 100%),
                radial-gradient(1.3px 1.3px at 64% 80%, rgba(255, 255, 255, 0.75) 50%, transparent 100%),
                radial-gradient(1.6px 1.6px at 82% 28%, rgba(125, 211, 252, 0.85) 50%, transparent 100%),
                radial-gradient(1.1px 1.1px at 94% 70%, rgba(255, 255, 255, 0.7) 50%, transparent 100%);
            animation: bannerStarTwinkle 5s ease-in-out infinite alternate;
            pointer-events: none;
            z-index: 1;
        }

        .obs-hud::after {
            content: "";
            position: absolute;
            top: 0; left: -60%;
            width: 45%; height: 100%;
            background: linear-gradient(
                105deg,
                transparent 0%,
                rgba(56, 189, 248, 0.04) 38%,
                rgba(186, 230, 253, 0.14) 50%,
                rgba(251, 191, 36, 0.06) 62%,
                transparent 100%
            );
            transform: skewX(-20deg);
            animation: bannerTelemetrySweep 8.5s cubic-bezier(0.4, 0, 0.2, 1) infinite;
            pointer-events: none;
            z-index: 2;
        }

        @keyframes bannerNebulaDrift {
            0% { background-position: 0% 30%; }
            50% { background-position: 100% 70%; }
            100% { background-position: 20% 40%; }
        }

        @keyframes bannerBorderPulse {
            0%, 100% {
                border-color: rgba(56, 189, 248, 0.26);
                box-shadow: 0 12px 32px rgba(0, 0, 0, 0.65), inset 0 0 24px rgba(56, 189, 248, 0.07);
            }
            50% {
                border-color: rgba(125, 211, 252, 0.62);
                box-shadow: 0 12px 38px rgba(14, 165, 233, 0.22), inset 0 0 34px rgba(56, 189, 248, 0.15);
            }
        }

        @keyframes bannerStarTwinkle {
            0% { opacity: 0.35; transform: scale(1); }
            100% { opacity: 0.95; transform: scale(1.015); }
        }

        @keyframes bannerTelemetrySweep {
            0% { left: -60%; }
            45%, 100% { left: 135%; }
        }

        .hud-left {
            position: relative;
            display: flex;
            align-items: center;
            gap: 16px;
            z-index: 3;
        }

        /* Borderless, box-free interactive 3D Telescope Logo */
        .scope-emblem {
            position: relative;
            width: 58px;
            height: 58px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            perspective: 500px;
            transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), filter 0.35s ease;
            filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.65));
        }

        .scope-emblem:hover {
            transform: scale(1.16) rotateY(-14deg) rotateX(10deg);
            filter: drop-shadow(0 0 16px rgba(56, 189, 248, 0.65)) drop-shadow(0 0 6px rgba(251, 191, 36, 0.45));
        }

        .scope-tube {
            transform-origin: 28px 31px;
            animation: scopeScan 7s ease-in-out infinite;
            transition: transform 0.4s cubic-bezier(0.22, 1, 0.36, 1);
        }

        .scope-emblem:hover .scope-tube {
            animation-play-state: paused;
            transform: rotate(-16deg) scale(1.04);
        }

        .scope-beam {
            opacity: 0;
            transform-origin: 42px 18px;
            transform: scaleX(0.4);
            transition: opacity 0.3s ease, transform 0.4s cubic-bezier(0.22, 1, 0.36, 1);
        }

        .scope-emblem:hover .scope-beam {
            opacity: 0.9;
            transform: scaleX(1);
        }

        .scope-lens {
            transition: fill 0.3s ease, filter 0.3s ease;
        }

        .scope-emblem:hover .scope-lens {
            fill: #7DD3FC;
        }

        .scope-star-spark {
            opacity: 0;
            transform-origin: 51px 11px;
            transform: scale(0.3) rotate(0deg);
            transition: opacity 0.3s ease 0.08s, transform 0.45s cubic-bezier(0.22, 1, 0.36, 1) 0.08s;
        }

        .scope-emblem:hover .scope-star-spark {
            opacity: 1;
            transform: scale(1) rotate(45deg);
        }

        @keyframes scopeScan {
            0%, 100% { transform: rotate(-6deg); }
            50% { transform: rotate(7deg); }
        }

        .hud-eyebrow {
            font-family: 'JetBrains Mono', monospace !important;
            font-size: 11px;
            color: #FBBF24;
            letter-spacing: 0.8px;
            margin-bottom: 3px;
        }

        .hud-title {
            font-family: 'Syne', 'Space Grotesk', sans-serif !important;
            font-weight: 800;
            font-size: 26px;
            margin: 0;
            line-height: 1.2;
            letter-spacing: -0.02em;
            background: linear-gradient(90deg, #FFFFFF 0%, #FDE68A 45%, #38BDF8 80%, #FFFFFF 100%);
            background-size: 220% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: titleShimmer 7s linear infinite;
        }

        @keyframes titleShimmer {
            to { background-position: 220% center; }
        }

        .hud-sub {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-size: 13.5px;
            color: #94A3B8;
            margin: 4px 0 0 0;
        }

        /* Invisible-path, slow, wandering free-flight satellite across the title banner */
        .orbit-stage {
            position: absolute;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
        }

        .orbiting-satellite {
            position: absolute;
            top: 48%;
            left: 15%;
            width: 64px;
            height: 64px;
            margin-top: -32px;
            margin-left: -32px;
            pointer-events: none;
            animation: satelliteWanderDrift 42s ease-in-out infinite;
        }

        @keyframes satelliteWanderDrift {
            0% {
                left: 14%;
                top: 56%;
                transform: scale(0.76) rotate(-10deg);
                opacity: 0.92;
                z-index: 4;
            }
            14% {
                left: 36%;
                top: 22%;
                transform: scale(0.46) rotate(8deg);
                opacity: 0.58;
                z-index: 1;
            }
            29% {
                left: 62%;
                top: 76%;
                transform: scale(1.06) rotate(-6deg);
                opacity: 1;
                z-index: 4;
            }
            44% {
                left: 81%;
                top: 28%;
                transform: scale(0.62) rotate(16deg);
                opacity: 0.78;
                z-index: 1;
            }
            58% {
                left: 69%;
                top: 68%;
                transform: scale(0.94) rotate(-14deg);
                opacity: 0.96;
                z-index: 4;
            }
            73% {
                left: 44%;
                top: 18%;
                transform: scale(0.42) rotate(5deg);
                opacity: 0.52;
                z-index: 1;
            }
            87% {
                left: 24%;
                top: 78%;
                transform: scale(1.02) rotate(11deg);
                opacity: 0.98;
                z-index: 4;
            }
            100% {
                left: 14%;
                top: 56%;
                transform: scale(0.76) rotate(-10deg);
                opacity: 0.92;
                z-index: 4;
            }
        }

        .sat-signal {
            transform-origin: 34px 12px;
            animation: radarRing 2.8s ease-out infinite;
        }

        @keyframes radarRing {
            0% { opacity: 0.85; transform: scale(0.85); }
            100% { opacity: 0; transform: scale(1.35); }
        }

        .status-pill {
            position: relative;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            font-family: 'JetBrains Mono', monospace !important;
            font-size: 11.5px;
            color: #E2E8F0;
            background: rgba(17, 23, 38, 0.88);
            border: 1px solid #263147;
            padding: 6px 12px;
            border-radius: 999px;
            z-index: 4;
            animation: statusPillGlow 4.5s ease-in-out infinite;
        }

        @keyframes statusPillGlow {
            0%, 100% { box-shadow: 0 0 0 rgba(52, 211, 153, 0); border-color: #263147; }
            50% { box-shadow: 0 0 14px rgba(52, 211, 153, 0.25); border-color: rgba(52, 211, 153, 0.45); }
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #34D399;
            box-shadow: 0 0 8px #34D399;
            animation: statusDotPulse 2.2s ease-in-out infinite;
        }

        @keyframes statusDotPulse {
            0%, 100% { transform: scale(1); opacity: 1; }
            50% { transform: scale(1.35); opacity: 0.65; }
        }

        /* Editorial Reference & Dedication Cards */
        .info-panel {
            background: linear-gradient(180deg, rgba(14, 20, 36, 0.78) 0%, rgba(8, 12, 22, 0.86) 100%);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-top: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 12px;
            padding: 22px 26px;
            margin-bottom: 16px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
        }

        .info-panel h3 {
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 17px !important;
            font-weight: 700 !important;
            color: #FBBF24 !important;
            margin: 0 0 10px 0 !important;
        }

        .info-panel p, .info-panel li {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-size: 14px !important;
            line-height: 1.65;
            color: #CBD5E1;
        }

        .info-panel a {
            color: #38BDF8 !important;
            text-decoration: none;
            border-bottom: 1px dashed rgba(56, 189, 248, 0.45);
        }

        .info-panel a:hover {
            color: #7DD3FC !important;
            border-bottom-style: solid;
        }

        /* Persistent Bottom Footer & Privacy Notice */
        .obs-footer {
            margin-top: 36px;
            padding: 18px 24px;
            background: rgba(8, 12, 22, 0.80);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(148, 163, 184, 0.15);
            border-radius: 10px;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            font-size: 12.5px;
            color: #94A3B8;
        }

        .obs-footer strong {
            color: #E2E8F0;
        }

        @media (max-width: 900px) {
            .orbit-stage { display: none; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    components.html(
        """
        <script>
        (function() {
            const parentDoc = window.parent.document;
            if (parentDoc.getElementById('stellarium-bg-canvas')) return;

            const canvas = parentDoc.createElement('canvas');
            canvas.id = 'stellarium-bg-canvas';
            Object.assign(canvas.style, {
                position: 'fixed',
                top: '0',
                left: '0',
                width: '100vw',
                height: '100vh',
                zIndex: '-1',
                pointerEvents: 'none',
                background: 'radial-gradient(ellipse at 30% 25%, #0c172e 0%, #060b18 55%, #03060e 100%)'
            });
            parentDoc.body.prepend(canvas);

            const ctx = canvas.getContext('2d');
            let width = canvas.width = window.parent.innerWidth;
            let height = canvas.height = window.parent.innerHeight;

            window.parent.addEventListener('resize', () => {
                width = canvas.width = window.parent.innerWidth;
                height = canvas.height = window.parent.innerHeight;
                initScene();
            });

            const starPalette = ['#CFE4FF', '#E8F1FF', '#FFFFFF', '#FFF5E0', '#FFD8A8', '#9CC4FF'];
            let stars = [];
            let milkyWayClouds = [];
            let shootingStars = [];

            function initScene() {
                stars = [];
                const totalStars = Math.floor((width * height) / 2600);

                for (let i = 0; i < totalStars; i++) {
                    const isBright = Math.random() < 0.08;
                    stars.push({
                        x: Math.random() * width,
                        y: Math.random() * height,
                        r: isBright ? (1.3 + Math.random() * 1.3) : (0.35 + Math.random() * 0.9),
                        color: starPalette[Math.floor(Math.random() * starPalette.length)],
                        alpha: 0.3 + Math.random() * 0.7,
                        twinkleSpeed: 0.008 + Math.random() * 0.022,
                        phase: Math.random() * Math.PI * 2,
                        vx: (Math.random() - 0.5) * 0.035,
                        vy: -0.015 - Math.random() * 0.03,
                        bright: isBright
                    });
                }

                const bandStars = Math.floor(totalStars * 0.85);
                for (let i = 0; i < bandStars; i++) {
                    const t = Math.random();
                    const bandCenterX = width * (0.16 + t * 0.24);
                    const bandCenterY = height * t;
                    const spread = ((Math.random() + Math.random() + Math.random()) / 3 - 0.5) * (width * 0.24);
                    stars.push({
                        x: bandCenterX + spread,
                        y: bandCenterY + spread * 0.35,
                        r: 0.3 + Math.random() * 0.85,
                        color: Math.random() < 0.65 ? '#DCEBFF' : '#FFF4DC',
                        alpha: 0.25 + Math.random() * 0.65,
                        twinkleSpeed: 0.01 + Math.random() * 0.02,
                        phase: Math.random() * Math.PI * 2,
                        vx: -0.01,
                        vy: -0.02,
                        bright: Math.random() < 0.04
                    });
                }

                milkyWayClouds = [];
                for (let i = 0; i < 18; i++) {
                    const t = i / 17;
                    milkyWayClouds.push({
                        x: width * (0.16 + t * 0.24) + (Math.random() - 0.5) * 90,
                        y: height * t,
                        rx: 90 + Math.random() * 110,
                        ry: 55 + Math.random() * 75,
                        angle: -0.35 + (Math.random() - 0.5) * 0.2,
                        color: i % 3 === 0 ? 'rgba(56, 120, 210, 0.055)' : 'rgba(130, 165, 225, 0.045)',
                        driftPhase: Math.random() * Math.PI * 2
                    });
                }
            }

            initScene();

            let tick = 0;
            function render() {
                tick += 1;
                ctx.clearRect(0, 0, width, height);

                for (const cloud of milkyWayClouds) {
                    const pulse = 1 + 0.06 * Math.sin(tick * 0.008 + cloud.driftPhase);
                    ctx.save();
                    ctx.translate(cloud.x, cloud.y);
                    ctx.rotate(cloud.angle);
                    const grad = ctx.createRadialGradient(0, 0, 5, 0, 0, cloud.rx * pulse);
                    grad.addColorStop(0, cloud.color);
                    grad.addColorStop(1, 'rgba(6, 11, 24, 0)');
                    ctx.fillStyle = grad;
                    ctx.beginPath();
                    ctx.ellipse(0, 0, cloud.rx * pulse, cloud.ry * pulse, 0, 0, Math.PI * 2);
                    ctx.fill();
                    ctx.restore();
                }

                for (const s of stars) {
                    s.x += s.vx;
                    s.y += s.vy;
                    if (s.y < -5) s.y = height + 5;
                    if (s.x < -5) s.x = width + 5;
                    if (s.x > width + 5) s.x = -5;

                    const twinkle = 0.65 + 0.35 * Math.sin(tick * s.twinkleSpeed + s.phase);
                    const finalAlpha = s.alpha * twinkle;

                    ctx.globalAlpha = finalAlpha;
                    ctx.fillStyle = s.color;
                    ctx.beginPath();
                    ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
                    ctx.fill();

                    if (s.bright) {
                        const glow = ctx.createRadialGradient(s.x, s.y, 0, s.x, s.y, s.r * 4.5);
                        glow.addColorStop(0, s.color);
                        glow.addColorStop(1, 'rgba(255,255,255,0)');
                        ctx.globalAlpha = finalAlpha * 0.35;
                        ctx.fillStyle = glow;
                        ctx.beginPath();
                        ctx.arc(s.x, s.y, s.r * 4.5, 0, Math.PI * 2);
                        ctx.fill();
                    }
                }

                if (Math.random() < 0.004 && shootingStars.length < 1) {
                    shootingStars.push({
                        x: Math.random() * width * 0.8 + width * 0.1,
                        y: Math.random() * height * 0.35,
                        vx: -6 - Math.random() * 4,
                        vy: 3 + Math.random() * 2.5,
                        life: 1.0
                    });
                }

                for (let i = shootingStars.length - 1; i >= 0; i--) {
                    const m = shootingStars[i];
                    m.x += m.vx;
                    m.y += m.vy;
                    m.life -= 0.025;
                    if (m.life <= 0) {
                        shootingStars.splice(i, 1);
                        continue;
                    }
                    const grad = ctx.createLinearGradient(m.x, m.y, m.x - m.vx * 12, m.y - m.vy * 12);
                    grad.addColorStop(0, `rgba(255, 255, 255, ${m.life * 0.85})`);
                    grad.addColorStop(1, 'rgba(56, 189, 248, 0)');
                    ctx.globalAlpha = 1;
                    ctx.strokeStyle = grad;
                    ctx.lineWidth = 1.5;
                    ctx.beginPath();
                    ctx.moveTo(m.x, m.y);
                    ctx.lineTo(m.x - m.vx * 12, m.y - m.vy * 12);
                    ctx.stroke();
                }

                ctx.globalAlpha = 1;
                requestAnimationFrame(render);
            }

            render();
        })();
        </script>
        """,
        height=0,
        width=0,
    )


def render_hud_header() -> None:
    """
    Renders the space-themed header with a borderless, hover-interactive 3D telescope
    logo, animated full-banner nebula/starfield/sweep effects, and a slow,
    free-wandering satellite without a visible trajectory line.
    """
    parts = [
        '<div class="obs-hud">',
        '<div class="hud-left">',
        '<div class="scope-emblem" title="Gaia Astrometric Optics">',
        '<svg width="56" height="56" viewBox="0 0 60 56" fill="none">',
        '<defs>',
        '<linearGradient id="beamGrad" x1="42" y1="18" x2="58" y2="6" gradientUnits="userSpaceOnUse">',
        '<stop offset="0%" stop-color="#38BDF8" stop-opacity="0.75"/>',
        '<stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>',
        '</linearGradient>',
        '</defs>',
        '<path d="M28 33L18 49M28 33L38 49M28 33V50" stroke="#94A3B8" stroke-width="2.4" stroke-linecap="round"/>',
        '<g class="scope-tube">',
        '<polygon class="scope-beam" points="42,14 58,4 58,20 43,22" fill="url(#beamGrad)"/>',
        '<polygon points="11,24 40,14 43,23 14,31" fill="#E2E8F0" stroke="#475569" stroke-width="1.2"/>',
        '<rect x="35" y="13" width="5" height="11" rx="1.5" transform="rotate(-19 35 13)" fill="#F59E0B"/>',
        '<ellipse class="scope-lens" cx="42.5" cy="18.5" rx="2.6" ry="5.5" transform="rotate(-19 42.5 18.5)" fill="#38BDF8" stroke="#E0F2FE" stroke-width="1.1"/>',
        '<rect x="9" y="25" width="5" height="6" rx="1" transform="rotate(-19 9 25)" fill="#64748B"/>',
        '</g>',
        '<circle cx="28" cy="31" r="3.2" fill="#FBBF24"/>',
        '<path class="scope-star-spark" d="M51 6L52.2 9.8L56 11L52.2 12.2L51 16L49.8 12.2L46 11L49.8 9.8Z" fill="#FDE047"/>',
        '</svg>',
        '</div>',
        '<div>',
        '<div class="hud-eyebrow">ESA / NASA Gaia DR3 · 3D Astrometric Observatory</div>',
        '<h1 class="hud-title">Stellar Population &amp; Cluster Analyzer</h1>',
        '<p class="hud-sub">Interactive Hertzsprung-Russell diagnostics, 3D galactic projections, and stellar evolution modeling.</p>',
        '</div>',
        '</div>',
        '<div class="orbit-stage">',
        '<div class="orbiting-satellite">',
        '<svg width="64" height="64" viewBox="0 0 68 68" fill="none">',
        '<polygon points="4,26 23,30 23,41 4,37" fill="#0284C7" stroke="#7DD3FC" stroke-width="1.2"/>',
        '<line x1="10" y1="27" x2="10" y2="38" stroke="#BAE6FD" stroke-width="0.8"/>',
        '<line x1="16" y1="28" x2="16" y2="39" stroke="#BAE6FD" stroke-width="0.8"/>',
        '<polygon points="45,30 64,26 64,37 45,41" fill="#0284C7" stroke="#7DD3FC" stroke-width="1.2"/>',
        '<line x1="51" y1="28" x2="51" y2="39" stroke="#BAE6FD" stroke-width="0.8"/>',
        '<line x1="57" y1="27" x2="57" y2="38" stroke="#BAE6FD" stroke-width="0.8"/>',
        '<rect x="25" y="22" width="18" height="20" rx="3" fill="#E2E8F0" stroke="#64748B" stroke-width="1.2"/>',
        '<rect x="27" y="27" width="14" height="9" rx="1.5" fill="#F59E0B"/>',
        '<path d="M28 22L34 13L40 22" stroke="#F8FAFC" stroke-width="1.8" stroke-linecap="round"/>',
        '<circle cx="34" cy="11" r="2.5" fill="#38BDF8"/>',
        '<path class="sat-signal" d="M40 11C45 11 49 15 49 20" stroke="#38BDF8" stroke-width="1.6" stroke-linecap="round"/>',
        '</svg>',
        '</div>',
        '</div>',
        '<div class="status-pill"><span class="status-dot"></span>Archive Online</div>',
        '</div>',
    ]
    st.markdown("".join(parts), unsafe_allow_html=True)


def render_dedication_and_references() -> None:
    """
    Renders the Dedication & Scientific References tab content.
    """
    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown(
            """
            <div class="info-panel">
                <h3>Dedication</h3>
                <p>
                    Dedicated to the astronomers, optical engineers, mission operators, and open-science
                    data teams behind the <strong>European Space Agency (ESA) Gaia Mission</strong> and
                    <strong>NASA astrophysics archives</strong>—whose commitment to public astronomical
                    catalogs allows students, researchers, and curious minds anywhere on Earth to explore
                    the structure and evolution of our galaxy.
                </p>
                <p>
                    Built for open astronomical education, reproducible data science, and visual exploration
                    of stellar life cycles.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="info-panel">
                <h3>Astrophysical Equations &amp; Methods</h3>
                <ul>
                    <li><strong>Distance Modulus:</strong> M<sub>G</sub> = m<sub>G</sub> + 5 log<sub>10</sub>(&varpi;) &minus; 10, where &varpi; is parallax in milliarcseconds.</li>
                    <li><strong>Solar Luminosity Ratio:</strong> L / L<sub>&odot;</sub> = 10<sup>(4.67 &minus; M<sub>G</sub>) / 2.5</sup>.</li>
                    <li><strong>Cluster Turn-Off Age Scaling:</strong> &tau; &approx; 10<sup>10</sup> &times; (M<sub>MSTO</sub> / M<sub>&odot;</sub>)<sup>&minus;2.5</sup> yr.</li>
                    <li><strong>Population Classification:</strong> Color-magnitude boundary cuts refined via 4-component Gaussian Mixture Models (scikit-learn).</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="info-panel">
                <h3>Scientific Data &amp; Software References</h3>
                <ul>
                    <li>
                        <strong>ESA Gaia Data Release 3 (DR3):</strong> Gaia Collaboration et al. (2023),
                        <em>Astronomy &amp; Astrophysics</em>, 674, A1.
                        <a href="https://gea.esac.esa.int/archive/" target="_blank">ESA Gaia Archive</a>
                    </li>
                    <li>
                        <strong>SIMBAD Astronomical Database:</strong> Wenger et al. (2000), CDS Strasbourg,
                        used for celestial target coordinate resolution.
                        <a href="https://simbad.cds.unistra.fr/simbad/" target="_blank">CDS SIMBAD</a>
                    </li>
                    <li>
                        <strong>Astropy &amp; Astroquery:</strong> Astropy Collaboration (2022), <em>The Astrophysical Journal</em>,
                        935, 167. <a href="https://www.astropy.org/" target="_blank">astropy.org</a>
                    </li>
                    <li>
                        <strong>Hertzsprung-Russell Diagram Foundations:</strong> E. Hertzsprung (1911) &amp;
                        H. N. Russell (1914), stellar luminosity-temperature classification.
                    </li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_footer_privacy() -> None:
    """
    Renders the persistent bottom footer bar and expandable Privacy Policy section.
    """
    st.markdown(
        """
        <div class="obs-footer">
            <div>
                <strong>Stellar Population &amp; Cluster Analyzer</strong> · Data sourced from ESA Gaia DR3 &amp; CDS SIMBAD
            </div>
            <div>
                No personal data collected · Queries run directly against public astronomical archives
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Privacy Policy & Data Usage"):
        st.markdown(
            """
            **1. No Personal Data Collection**  
            This application does not require user accounts, logins, cookies, or tracking analytics. No personally identifiable information (PII) is collected, stored, or shared with third parties.

            **2. External Astronomical Archive Queries**  
            When you run a query, your selected search parameters (such as search radius, star limit, or celestial object name) are sent directly to public scientific APIs operated by the **European Space Agency (ESA Gaia Archive)** and **CDS Strasbourg (SIMBAD)** to retrieve publicly available star catalog records.

            **3. Local Session & File Caching**  
            Queried astronomical tables are cached locally as `.parquet` files inside your local `data/` directory solely to speed up repeated visualizations on your machine. You may delete the `data/` folder at any time to clear all cached catalog files.

            **4. Scientific & Educational Disclaimer**  
            Cluster age estimates and evolutionary tracks are simplified analytical models intended for educational and exploratory visualization rather than peer-reviewed astrometric publication.
            """
        )
