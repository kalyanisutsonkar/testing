import os
from components.helpers import render_html, get_base64_image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "Logo.png")
LOGO_B64 = get_base64_image(LOGO_PATH)

BG1_PATH = os.path.join(BASE_DIR, "Introduction_bg1.png") if os.path.exists(os.path.join(BASE_DIR, "Introduction_bg1.png")) else os.path.join(BASE_DIR, "Introduction_bg1")
BG1_B64 = get_base64_image(BG1_PATH)

BG2_PATH = os.path.join(BASE_DIR, "Introduction_bg2.png") if os.path.exists(os.path.join(BASE_DIR, "Introduction_bg2.png")) else os.path.join(BASE_DIR, "Introduction_bg2")
BG2_B64 = get_base64_image(BG2_PATH)

NAV_ITEMS = [
    "CRISP Overview",
    "Intended Users\n& Applications",
    "Scientific Framework\n& Methodology",
    "Risk Assessment Model",
    "Scientific Interpretation\n& Limitations",
    "An Evolving Initiative",
    "Developers & Acknowledgements"
]

def load_base_css():
    render_html("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Global Reset & Base Typography */
    html, body, [class*="css"], .stApp {
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Inter", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
        background-color: #F5F5F7 !important;
        color: #1D1D1F !important;
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }

    /* Paragraph Typography - Preferred Style */
    p {
        font-family: 'Verdana', Geneva, sans-serif !important;
        font-size: 0.75rem !important;
        line-height: 1.45 !important;
        color: #1D1D1F !important;
        text-align: justify !important;
        text-justify: inter-word;
        margin-top: 0 !important;
        margin-bottom: 16px !important;
    }

    /* Route changes rebuild these page roots. Avoid restarting entrance fades
       and blur animations on every navigation; keep hover transitions intact. */
    .intended-page *, .framework-page *, .developers-page *,
    .limitations-hero *, .evolving-hero *, .module2-priority-row,
    .module2-tie-conclusion {
        animation: none !important;
    }

    /* Main Headings */
    h1, .card-title {
        color: #064E3B !important;
        font-family: 'Verdana', Geneva, sans-serif !important;
        font-size: 1.2rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
        line-height: 1.3 !important;
        margin: 0 0 16px 0 !important;
    }

    h2, .card-subtitle-bold, .apple-section-title {
        font-size: 1.05rem !important;
        font-weight: 750 !important;
        color: #064E3B !important;
        letter-spacing: -0.01em !important;
        line-height: 1.35 !important;
        margin: 14px 0 8px 0 !important;
    }

    .card-subtitle {
        font-size: 0.95rem !important;
        color: #374151 !important;
        line-height: 1.65 !important;
        margin-bottom: 14px !important;
    }

    .card-divider {
        height: 1px;
        background: rgba(0, 0, 0, 0.08);
        margin: 14px 0 16px 0;
    }

    /* Remove Left and Right Padding (Edge-to-Edge Full Width) & Bottom Gaps */
    footer, header, [data-testid="stFooter"], [data-testid="stHeader"] {
        display: none !important;
        height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    [data-testid="stSidebar"],
    section[data-testid="stSidebar"],
    [data-testid="collapsedControl"],
    header [data-testid="stToolbarActions"],
    [data-testid="stSidebarNav"] {
        display: none !important;
    }
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    .main {
        padding-left: 0 !important;
        padding-right: 0 !important;
        padding-bottom: 0 !important;
        margin-left: 0 !important;
        margin-right: 0 !important;
        margin-bottom: 0 !important;
        min-height: auto !important;
    }
    .main .block-container,
    [data-testid="stMainBlockContainer"],
    div[data-testid="stAppViewBlockContainer"] {
        max-width: none !important;
        width: 100% !important;
        padding-top: 0.2rem !important;
        padding-bottom: 0.5rem !important;
        padding-left: 0 !important;
        padding-right: 0 !important;
        margin-left: 0 !important;
        margin-right: 0 !important;
        min-height: unset !important;
    }
    /* Keep the shared navbar and hero edge-to-edge. Add gutters only to
       Streamlit elements that follow the calculation engine marker. */
    [data-testid="stMainBlockContainer"]:has(.crisp-engine-page-marker)
    div[data-testid="stElementContainer"]:has(.crisp-engine-page-marker)
    ~ div[data-testid="stElementContainer"] {
        width: calc(100% - clamp(32px, 3.2vw, 60px)) !important;
        max-width: none !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }
    .st-emotion-cache-lhe5w4 {
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
    .st-emotion-cache-1a7fwqm {
        gap: 0 !important;
    }
    div[data-testid="stVerticalBlock"]:last-child,
    div[data-testid="stVerticalBlock"] > div:last-child {
        margin-bottom: 0 !important;
        padding-bottom: 0 !important;
    }

    /* Style and center the Launch CRISP Software button */
    div[data-testid="stVerticalBlock"]:has(.crisp-launch-hero-wrap) div[data-testid="stButton"],
    div[data-testid="stVerticalBlock"]:has(.crisp-launch-hero-wrap) div.stButton {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        width: 100% !important;
        text-align: center !important;
        margin: 2px auto 8px auto !important;
    }

    div[data-testid="stVerticalBlock"]:has(.crisp-launch-hero-wrap) button {
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        width: 100% !important;
        min-width: 320px !important;
        max-width: 440px !important;
        height: 52px !important;
        margin: 0 auto !important;
        padding: 0 36px !important;
        font-size: 1.08rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.03em !important;
        border-radius: 9999px !important;
        background: linear-gradient(135deg, #064E3B 0%, #047857 55%, #059669 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        box-shadow: 0 6px 20px -2px rgba(6, 78, 59, 0.38), 0 2px 6px rgba(0, 0, 0, 0.08), inset 0 1px 0 rgba(255, 255, 255, 0.35) !important;
        transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
        cursor: pointer !important;
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3) !important;
    }
    div[data-testid="stVerticalBlock"]:has(.crisp-launch-hero-wrap) button p {
        font-size: 1.08rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.03em !important;
        color: #FFFFFF !important;
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1.2 !important;
        text-align: center !important;
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3) !important;
    }

    /* Unified Glassmorphic Top Navbar Row */
    div[data-testid="stHorizontalBlock"]:has(.crisp-nav-logo) {
        background: #FFFFFF !important;
        border: 1px solid rgba(0, 0, 0, 0.08) !important;
        border-radius: 18px !important;
        padding: 10px 16px !important;
        margin-bottom: 8px !important;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.04), 0 2px 6px -1px rgba(0, 0, 0, 0.02) !important;
        align-items: center !important;
    }

    /* Segmented Navigation Radio Pills */
    div[data-testid="stRadio"] {
        margin: 0 !important;
        padding: 0 !important;
        width: 100% !important;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"],
    div[data-testid="stRadio"] div[role="radiogroup"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        align-items: center !important;
        justify-content: space-between !important;
        gap: 12px !important;
        background: #F1F5F9 !important;
        padding: 5px !important;
        border-radius: 9999px !important;
        border: 1px solid #E2E8F0 !important;
        margin: 0 !important;
        width: 100% !important;
        box-sizing: border-box !important;
    }
    div[data-testid="stRadio"] label[data-baseweb="radio"],
    div[data-testid="stRadio"] div[role="radiogroup"] > label {
        background: transparent !important;
        padding: 7px 12px !important;
        border-radius: 9999px !important;
        cursor: pointer !important;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
        border: 1px solid transparent !important;
        margin: 0 !important;
        flex: 1 1 0 !important;
        min-width: 0 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        text-align: center !important;
        box-sizing: border-box !important;
    }
    div[data-testid="stRadio"] label[data-baseweb="radio"]:hover,
    div[data-testid="stRadio"] div[role="radiogroup"] > label:hover {
        color: #064E3B !important;
        background: rgba(255, 255, 255, 0.75) !important;
    }
    div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked),
    div[data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked) {
        background: #FFFFFF !important;
        color: #064E3B !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08), 0 1px 2px rgba(0, 0, 0, 0.04) !important;
        border: 1px solid rgba(0, 0, 0, 0.05) !important;
    }
    div[data-testid="stRadio"] label:has(input:checked) p,
    div[data-testid="stRadio"] label:has(input:checked) span,
    div[data-testid="stRadio"] label:has(input:checked) * {
        color: #064E3B !important;
        font-weight: 700 !important;
    }
    div[data-testid="stRadio"] input[type="radio"],
    div[data-testid="stRadio"] input,
    div[data-testid="stRadio"] svg,
    div[data-testid="stRadio"] [data-testid="stWidgetSelectionFilter"],
    div[data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
        display: none !important;
        width: 0 !important;
        height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] label > div:last-child,
    div[data-testid="stRadio"] div[data-testid="stMarkdownContainer"] {
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        width: 100% !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    div[data-testid="stRadio"] div[data-testid="stMarkdownContainer"] p {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
        margin: 0 !important;
        padding: 0 !important;
        white-space: pre-line !important;
        word-break: break-word !important;
        font-size: 0.85rem !important;
        line-height: 1.25 !important;
        color: #475569 !important;
        font-weight: 550 !important;
        text-align: center !important;
        visibility: visible !important;
        opacity: 1 !important;
    }

    /* Minimalist Floating Apple Cards */
    .apple-card {
        background: #FFFFFF;
        border: 1px solid rgba(0, 0, 0, 0.06);
        border-radius: 16px;
        padding: 22px 26px;
        margin-bottom: 14px;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.04), 0 1px 4px -1px rgba(0, 0, 0, 0.02);
        transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
    }
    .apple-card:hover {
        border-color: rgba(0, 0, 0, 0.1);
        box-shadow: 0 6px 24px -4px rgba(0, 0, 0, 0.06);
    }

    /* Streamlit Native Bordered Container Styling */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF !important;
        border: 1px solid rgba(0, 0, 0, 0.08) !important;
        border-radius: 14px !important;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.03) !important;
        padding: 16px 18px !important;
        margin-bottom: 10px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(6, 78, 59, 0.25) !important;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05) !important;
    }

    /* =========================================================
       CRISP V1.0 — CRISP MODULES PAGE STYLING (Restored)
       ========================================================= */
    .crisp-modules-section {
        margin-top: 14px;
        margin-bottom: 8px;
    }
    .crisp-modules-grid {
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 22px !important;
        align-items: start !important;
    }
    .crisp-module-card {
        background: #FFFFFF !important;
        border: 1px solid rgba(0, 0, 0, 0.08) !important;
        border-radius: 16px !important;
        padding: 24px 26px !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: flex-start !important;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.04), 0 2px 6px -1px rgba(0, 0, 0, 0.02) !important;
        transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.25s ease, border-color 0.25s ease !important;
        position: relative !important;
    }
    .crisp-module-card:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 10px 28px -4px rgba(6, 78, 59, 0.09), 0 4px 12px -2px rgba(0, 0, 0, 0.04) !important;
        border-color: rgba(6, 78, 59, 0.25) !important;
    }
    .crisp-module-top {
        display: flex !important;
        align-items: center !important;
        justify-content: space-between !important;
        margin-bottom: 16px !important;
    }
    .crisp-module-icon {
        display: flex !important;
        flex: 0 0 68px !important;
        align-items: center !important;
        justify-content: center !important;
        width: 68px !important;
        height: 68px !important;
        border: 1px solid rgba(15, 23, 42, 0.08) !important;
        border-radius: 20px !important;
        box-shadow: 0 5px 14px rgba(15, 23, 42, 0.08) !important;
    }
    .crisp-module-icon-risk {
        background: linear-gradient(145deg, #ECFDF5 0%, #D1FAE5 100%) !important;
    }
    .crisp-module-icon-prioritisation {
        background: linear-gradient(145deg, #EFF6FF 0%, #DBEAFE 100%) !important;
    }
    .crisp-module-tag {
        font-size: 0.72rem !important;
        font-weight: 700 !important;
        padding: 4px 10px !important;
        border-radius: 9999px !important;
        text-transform: uppercase !important;
        letter-spacing: 0.04em !important;
    }
    .crisp-module-heading {
        font-size: 1.15rem !important;
        font-weight: 750 !important;
        color: #0F172A !important;
        letter-spacing: -0.015em !important;
        margin: 0 0 12px 0 !important;
    }
    .crisp-module-desc {
        font-size: 0.78rem !important;
        color: #475569 !important;
        line-height: 1.5 !important;
        margin-bottom: 9px !important;
        text-align: justify !important;
    }
    .crisp-module-desc-prioritisation {
        font-size: 0.74rem !important;
        line-height: 1.4 !important;
        margin-bottom: 7px !important;
    }
    .crisp-module-visual {
        display: flex !important;
        flex-wrap: wrap !important;
        gap: 8px !important;
        margin-top: 14px !important;
        margin-bottom: 16px !important;
        padding-top: 14px !important;
        border-top: 1px dashed rgba(0, 0, 0, 0.08) !important;
    }
    .crisp-visual-chip {
        font-size: 0.76rem !important;
        font-weight: 600 !important;
        color: #334155 !important;
        background: #F1F5F9 !important;
        border: 1px solid #E2E8F0 !important;
        padding: 4px 10px !important;
        border-radius: 6px !important;
        letter-spacing: 0.01em !important;
    }
    .crisp-clarification-panel {
        background: linear-gradient(135deg, #064E3B 0%, #047857 100%) !important;
        border: 1px solid #065F46 !important;
        border-left: 4px solid #10B981 !important;
        border-radius: 10px !important;
        padding: 9px 12px !important;
        margin-top: 12px !important;
        display: flex !important;
        align-items: flex-start !important;
        gap: 12px !important;
    }
    .crisp-clarification-text {
        font-size: 0.76rem !important;
        color: #FFFFFF !important;
        line-height: 1.45 !important;
        margin: 0 !important;
        text-align: justify !important;
    }

    /* =========================================================
       INTENDED USERS INTERACTIVE CARD ANIMATION
       ========================================================= */
    .user-card {
        background: #FFFFFF !important;
        border: 1px solid rgba(0, 0, 0, 0.08) !important;
        border-radius: 14px !important;
        padding: 16px 18px !important;
        display: flex !important;
        flex-direction: column !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03) !important;
        transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.25s ease, border-color 0.25s ease !important;
        cursor: pointer !important;
    }
    .user-card:hover {
        transform: translateY(-4px) !important;
        box-shadow: 0 10px 28px -4px rgba(6, 78, 59, 0.12), 0 4px 12px -2px rgba(0, 0, 0, 0.05) !important;
        border-color: rgba(6, 78, 59, 0.35) !important;
    }

    /* =========================================================
       COMPLETE BUTTON TYPOGRAPHY & DISABLED / SECONDARY STYLING
       ========================================================= */
    .stButton > button,
    .stDownloadButton > button,
    button[data-testid="stBaseButton-primary"],
    button[data-testid="stBaseButton-secondary"] {
        display: inline-flex !important;
        justify-content: center !important;
        align-items: center !important;
        padding: 10px 22px !important;
        font-size: 0.95rem !important;
        font-weight: 650 !important;
        border-radius: 9999px !important;
        letter-spacing: -0.01em !important;
        line-height: 1.3 !important;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }

    .stButton > button p,
    .stDownloadButton > button p,
    button[data-testid="stBaseButton-primary"] p,
    button[data-testid="stBaseButton-secondary"] p {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
        font-size: 0.95rem !important;
        font-weight: 650 !important;
        line-height: 1.3 !important;
        margin: 0 !important;
        padding: 0 !important;
        text-align: center !important;
    }

    /* Primary Active Buttons */
    button[data-testid="stBaseButton-primary"],
    button[kind="primary"] {
        background: linear-gradient(135deg, #064E3B 0%, #047857 55%, #059669 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        box-shadow: 0 4px 14px rgba(6, 78, 59, 0.28) !important;
        cursor: pointer !important;
    }
    button[data-testid="stBaseButton-primary"] p,
    button[kind="primary"] p {
        color: #FFFFFF !important;
    }
    button[data-testid="stBaseButton-primary"]:hover,
    button[kind="primary"]:hover {
        background: linear-gradient(135deg, #047857 0%, #059669 55%, #10B981 100%) !important;
        box-shadow: 0 6px 18px rgba(6, 78, 59, 0.38) !important;
        transform: translateY(-1px) !important;
        color: #FFFFFF !important;
    }

    /* Secondary Inactive Buttons */
    button[data-testid="stBaseButton-secondary"],
    button[kind="secondary"] {
        background: #FFFFFF !important;
        color: #064E3B !important;
        border: 1.5px solid #064E3B !important;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04) !important;
        cursor: pointer !important;
    }
    button[data-testid="stBaseButton-secondary"] p,
    button[kind="secondary"] p {
        color: #064E3B !important;
        font-size: 0.95rem !important;
        font-weight: 650 !important;
    }
    button[data-testid="stBaseButton-secondary"]:hover,
    button[kind="secondary"]:hover {
        background: #F0FDF4 !important;
        border-color: #059669 !important;
        color: #047857 !important;
        transform: translateY(-1px) !important;
    }

    /* Disabled Button Styling */
    .stButton > button:disabled,
    .stDownloadButton > button:disabled,
    button:disabled,
    button[disabled],
    button[aria-disabled="true"],
    button[data-testid="stBaseButton-primary"]:disabled,
    button[data-testid="stBaseButton-secondary"]:disabled {
        background: #E2E8F0 !important;
        background-color: #E2E8F0 !important;
        border: 1.5px solid #CBD5E1 !important;
        color: #64748B !important;
        box-shadow: none !important;
        cursor: not-allowed !important;
        opacity: 0.85 !important;
        transform: none !important;
    }
    .stButton > button:disabled p,
    .stDownloadButton > button:disabled p,
    button:disabled p,
    button[disabled] p,
    button[aria-disabled="true"] p,
    button[data-testid="stBaseButton-primary"]:disabled p,
    button[data-testid="stBaseButton-secondary"]:disabled p {
        font-size: 0.95rem !important;
        font-weight: 650 !important;
        color: #64748B !important;
        margin: 0 !important;
        line-height: 1.3 !important;
    }

    /* Badges & Pills */
    .pill-safe {
        background: rgba(52, 199, 89, 0.12);
        color: #1E824C;
        border: 1px solid rgba(52, 199, 89, 0.25);
        padding: 3px 10px;
        border-radius: 9999px;
        font-size: 0.74rem;
        font-weight: 700;
        display: inline-block;
    }
    .pill-danger {
        background: rgba(255, 59, 48, 0.10);
        color: #D32F2F;
        border: 1px solid rgba(255, 59, 48, 0.25);
        padding: 3px 10px;
        border-radius: 9999px;
        font-size: 0.74rem;
        font-weight: 700;
        display: inline-block;
    }
    .pill-warning {
        background: rgba(245, 158, 11, 0.12);
        color: #B45309;
        border: 1px solid rgba(245, 158, 11, 0.25);
        padding: 3px 10px;
        border-radius: 9999px;
        font-size: 0.74rem;
        font-weight: 700;
        display: inline-block;
    }
    .pill-neutral {
        background: rgba(142, 142, 147, 0.12);
        color: #515154;
        border: 1px solid rgba(142, 142, 147, 0.2);
        padding: 3px 10px;
        border-radius: 9999px;
        font-size: 0.74rem;
        font-weight: 600;
        display: inline-block;
    }

    /* Data Tables */
    .apple-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        margin-top: 10px;
        margin-bottom: 14px;
        border: 1px solid rgba(0, 0, 0, 0.06);
        border-radius: 12px;
        overflow: hidden;
        background: #FFFFFF;
    }
    .apple-table th {
        background: #FBFBFD;
        color: #6E6E73;
        font-weight: 700;
        font-size: 0.78rem;
        text-align: left;
        padding: 12px 14px;
        border-bottom: 1px solid rgba(0, 0, 0, 0.06);
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .apple-table td {
        padding: 12px 14px;
        font-size: 0.88rem;
        color: #1D1D1F;
        border-bottom: 1px solid rgba(0, 0, 0, 0.04);
        vertical-align: middle;
        line-height: 1.5;
    }
    .apple-table tr:last-child td {
        border-bottom: none;
    }
    .apple-table tr:hover td {
        background: #F8FAFC;
    }

    /* Form Inputs */
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input,
    div[data-testid="stSelectbox"] select {
        background-color: #FFFFFF !important;
        border: 1px solid rgba(0, 0, 0, 0.12) !important;
        border-radius: 10px !important;
        color: #1D1D1F !important;
        font-size: 0.92rem !important;
        padding: 9px 12px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }
    div[data-testid="stTextInput"] input:focus,
    div[data-testid="stNumberInput"] input:focus {
        border-color: #064E3B !important;
        box-shadow: 0 0 0 3px rgba(6, 78, 59, 0.12) !important;
    }

    /* Risk summary tiles */
    .apple-kpi-grid {
        display: grid !important;
        grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)) !important;
        gap: 14px !important;
        align-items: stretch !important;
        margin-top: 14px !important;
    }
    .apple-kpi-tile {
        min-width: 0 !important;
        padding: 18px 16px !important;
        border: 1px solid #DCE5E1 !important;
        border-radius: 14px !important;
        background: linear-gradient(180deg, #FFFFFF 0%, #F8FBF9 100%) !important;
        box-shadow: 0 3px 12px rgba(15, 53, 42, 0.06) !important;
        text-align: center !important;
    }
    .kpi-label {
        color: #52635C !important;
        font-size: 0.74rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.045em !important;
        line-height: 1.45 !important;
        text-transform: uppercase !important;
    }
    .kpi-value {
        margin: 9px 0 7px !important;
        font-size: 1.7rem !important;
        font-weight: 800 !important;
        line-height: 1.2 !important;
    }
    .kpi-subtext {
        color: #64748B !important;
        font-size: 0.78rem !important;
        line-height: 1.55 !important;
    }
    .required-selection-card {
        margin: 14px 0 18px !important;
        padding: 18px 20px !important;
        border: 1px solid #F3C66B !important;
        border-left: 5px solid #D97706 !important;
        border-radius: 12px !important;
        background: linear-gradient(110deg, #FFFBEB 0%, #FFF7E6 100%) !important;
        box-shadow: 0 5px 16px rgba(146, 82, 11, 0.09) !important;
    }
    .required-selection-heading {
        display: flex !important;
        align-items: center !important;
        flex-wrap: wrap !important;
        gap: 10px !important;
        color: #713F12 !important;
        font-size: 0.98rem !important;
        font-weight: 750 !important;
        line-height: 1.5 !important;
    }
    .required-selection-badge {
        display: inline-block !important;
        padding: 4px 9px !important;
        border-radius: 999px !important;
        background: #FDE68A !important;
        color: #78350F !important;
        font-size: 0.68rem !important;
        font-weight: 800 !important;
        letter-spacing: 0.045em !important;
    }
    .required-selection-copy {
        margin-top: 7px !important;
        color: #854D0E !important;
        font-size: 0.84rem !important;
        line-height: 1.6 !important;
    }
    .required-inline-note {
        margin: 4px 0 12px !important;
        padding: 9px 12px !important;
        border: 1px solid #F3C66B !important;
        border-radius: 8px !important;
        background: #FFFBEB !important;
        color: #854D0E !important;
        font-size: 0.8rem !important;
        line-height: 1.5 !important;
    }
    @media (max-width: 640px) {
        .apple-kpi-grid { grid-template-columns: 1fr !important; }
        .crisp-module-top { gap: 12px !important; }
    }
</style>
""")

def load_nav_css():
    pass


def load_theme_css(dark_mode=False):
    """Apply the selected app-wide theme; hero artwork is intentionally preserved."""
    if not dark_mode:
        render_html('<div class="crisp-theme-light" aria-hidden="true"></div>')
        return

    render_html("""
    <div class="crisp-theme-dark" aria-hidden="true"></div>
    <style>
      .stApp:has(.crisp-theme-dark),
      .stApp:has(.crisp-theme-dark) [data-testid="stAppViewContainer"],
      .stApp:has(.crisp-theme-dark) [data-testid="stMain"] {
        background:#101a18 !important; color:#e5efeb !important;
      }
      .stApp:has(.crisp-theme-dark) [data-testid="stMarkdownContainer"] p,
      .stApp:has(.crisp-theme-dark) [data-testid="stWidgetLabel"] p,
      .stApp:has(.crisp-theme-dark) label,
      .stApp:has(.crisp-theme-dark) .stCaption,
      .stApp:has(.crisp-theme-dark) [data-testid="stMarkdownContainer"] li {
        color:#d7e5df !important;
      }
      .stApp:has(.crisp-theme-dark) h1,
      .stApp:has(.crisp-theme-dark) h2,
      .stApp:has(.crisp-theme-dark) h3,
      .stApp:has(.crisp-theme-dark) h4,
      .stApp:has(.crisp-theme-dark) .apple-section-title,
      .stApp:has(.crisp-theme-dark) .card-title,
      .stApp:has(.crisp-theme-dark) .card-subtitle-bold { color:#d7e5df !important; }
      .stApp:has(.crisp-theme-dark) .crisp-v2 { background:#101a18 !important; color:#e5efeb !important; }
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-wordmark,
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-brand-copy h1,
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-brand-copy p,
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-tagline,
      .stApp:has(.crisp-theme-dark) .intended-wordmark,
      .stApp:has(.crisp-theme-dark) .intended-brand-copy h1,
      .stApp:has(.crisp-theme-dark) .intended-brand-copy p,
      .stApp:has(.crisp-theme-dark) .intended-tagline,
      .stApp:has(.crisp-theme-dark) .limitations-hero-wordmark,
      .stApp:has(.crisp-theme-dark) .limitations-hero-copy h1,
      .stApp:has(.crisp-theme-dark) .limitations-hero-copy p,
      .stApp:has(.crisp-theme-dark) .limitations-hero-tagline,
      .stApp:has(.crisp-theme-dark) .evolving-hero-wordmark,
      .stApp:has(.crisp-theme-dark) .evolving-hero-copy h1,
      .stApp:has(.crisp-theme-dark) .evolving-hero-copy p,
      .stApp:has(.crisp-theme-dark) .evolving-hero-tagline { color:#073f35 !important; }
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-section-title { color:#d7e5df !important; }
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-feature strong { color:#e5efeb !important; }
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-feature span { color:#c4d6ce !important; }
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-feature img { filter:none !important; mix-blend-mode:normal !important; }
      .stApp:has(.crisp-theme-dark) .crisp-card,
      .stApp:has(.crisp-theme-dark) .apple-card,
      .stApp:has(.crisp-theme-dark) .crisp-feature,
      .stApp:has(.crisp-theme-dark) .crisp-objective,
      .stApp:has(.crisp-theme-dark) [data-testid="stVerticalBlockBorderWrapper"],
      .stApp:has(.crisp-theme-dark) div[style*="background:#FFFFFF"],
      .stApp:has(.crisp-theme-dark) div[style*="background: #FFFFFF"],
      .stApp:has(.crisp-theme-dark) div[style*="background:#FBFBFD"],
      .stApp:has(.crisp-theme-dark) div[style*="background: #FBFBFD"],
      .stApp:has(.crisp-theme-dark) div[style*="background:#fff"],
      .stApp:has(.crisp-theme-dark) div[style*="background: #fff"],
      .stApp:has(.crisp-theme-dark) div[style*="background:rgba(255,255,255"] {
        background:#192622 !important; color:#e5efeb !important; border-color:#315148 !important;
      }
      .stApp:has(.crisp-theme-dark) [data-testid="stDataFrame"],
      .stApp:has(.crisp-theme-dark) [data-testid="stTable"] { filter:brightness(.84) saturate(.85); }
      .stApp:has(.crisp-theme-dark) input,
      .stApp:has(.crisp-theme-dark) textarea,
      .stApp:has(.crisp-theme-dark) [data-baseweb="select"] > div,
      .stApp:has(.crisp-theme-dark) [data-baseweb="input"] > div {
        background:#172521 !important; color:#edf7f2 !important; border-color:#49645b !important;
      }
      .stApp:has(.crisp-theme-dark) [data-baseweb="popover"] > div,
      .stApp:has(.crisp-theme-dark) [role="listbox"] { background:#192622 !important; color:#edf7f2 !important; }
      .stApp:has(.crisp-theme-dark) .card-subtitle,
      .stApp:has(.crisp-theme-dark) .crisp-card p,
      .stApp:has(.crisp-theme-dark) .apple-card p { color:#d7e5df !important; }
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-overview h2,
      .stApp:has(.crisp-theme-dark) .crisp-v2 .crisp-objective h3 { color:#d7e5df !important; }
      .stApp:has(.crisp-theme-dark) .intended-page { background:#101a18 !important; color:#e5efeb !important; }
      .stApp:has(.crisp-theme-dark) .intended-content {
        background:#192622 !important; border-color:#315148 !important; box-shadow:0 5px 18px rgba(0,0,0,.22) !important;
      }
      .stApp:has(.crisp-theme-dark) .intended-audience-card {
        background:#22332e !important; border-color:#3a554b !important; box-shadow:0 3px 10px rgba(0,0,0,.16) !important;
      }
      .stApp:has(.crisp-theme-dark) .intended-heading,
      .stApp:has(.crisp-theme-dark) .intended-card-title h3 { color:#e5efeb !important; }
      .stApp:has(.crisp-theme-dark) .intended-label { color:#9bd7b8 !important; }
      .stApp:has(.crisp-theme-dark) .intended-intro,
      .stApp:has(.crisp-theme-dark) .intended-audience-card p,
      .stApp:has(.crisp-theme-dark) .intended-info { color:#c8d8d1 !important; }
      .stApp:has(.crisp-theme-dark) .intended-divider { border-top-color:#3a554b !important; }
      .stApp:has(.crisp-theme-dark) .intended-icon { background:#2b3d36 !important; border-color:#49645a !important; }
      .stApp:has(.crisp-theme-dark) .card-divider { background:#355148 !important; }
      .stApp:has(.crisp-theme-dark) [data-testid="stAlert"] {
        filter:none !important; background:#eaf2f5 !important; border:1px solid #b8cbd2 !important; color:#20363d !important;
      }
      .stApp:has(.crisp-theme-dark) [data-testid="stAlert"] p,
      .stApp:has(.crisp-theme-dark) [data-testid="stAlert"] span,
      .stApp:has(.crisp-theme-dark) [data-testid="stAlert"] [data-testid="stMarkdownContainer"],
      .stApp:has(.crisp-theme-dark) [data-testid="stAlertContent"] { color:#20363d !important; }
      .stApp:has(.crisp-theme-dark) [data-testid="stButton"] button,
      .stApp:has(.crisp-theme-dark) [data-testid="stDownloadButton"] button { color:#f6fffb !important; }
      /* Keep text and controls readable on pages that use inline light-theme colors. */
      .stApp:has(.crisp-theme-dark) .developers-page .developers-title,
      .stApp:has(.crisp-theme-dark) .developers-page .developers-section-title,
      .stApp:has(.crisp-theme-dark) .developers-page .developers-summary,
      .stApp:has(.crisp-theme-dark) .developers-page .developers-institution-copy,
      .stApp:has(.crisp-theme-dark) .developers-page .developers-intro,
      .stApp:has(.crisp-theme-dark) .developers-page [style*="color:#1D1D1F"],
      .stApp:has(.crisp-theme-dark) .developers-page [style*="color:#1E3A8A"] { color:#e5efeb !important; }
      .stApp:has(.crisp-theme-dark) .developers-page [style*="color:#064E3B"] { color:#9bd7b8 !important; }
      .stApp:has(.crisp-theme-dark) .developers-page [style*="color:#4B5563"],
      .stApp:has(.crisp-theme-dark) .developers-page [style*="color:#6B7280"] { color:#bdcec6 !important; }
      .stApp:has(.crisp-theme-dark) .developers-page .developers-team-card,
      .stApp:has(.crisp-theme-dark) .developers-page .developers-institution,
      .stApp:has(.crisp-theme-dark) .developers-page div[style*="background:#F9FAFB"],
      .stApp:has(.crisp-theme-dark) .developers-page div[style*="background:#F3F4F6"] {
        background:#1b2a25 !important; border-color:#36564a !important;
      }
      .stApp:has(.crisp-theme-dark) .developers-page .developers-gallery img { filter:brightness(.92); }
      /* Disclaimer and evolving-initiative copy is rendered with inline colors. */
      .stApp:has(.crisp-theme-dark) main [style*="color:#1D1D1F"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#374151"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#334155"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#111827"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#1E293B"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#12372D"] { color:#d7e5df !important; }
      .stApp:has(.crisp-theme-dark) main [style*="color:#4B5563"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#6B7280"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#64748B"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#475569"] { color:#bdcec6 !important; }
      .stApp:has(.crisp-theme-dark) main [style*="color:#064E3B"] { color:#a7dfbd !important; }
      .stApp:has(.crisp-theme-dark) main [style*="color:#166534"] { color:#a7e7bd !important; }
      .stApp:has(.crisp-theme-dark) main [style*="color:#854D0E"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#78350F"] { color:#f4c879 !important; }
      .stApp:has(.crisp-theme-dark) main [style*="color:#1D4ED8"],
      .stApp:has(.crisp-theme-dark) main [style*="color:#1E3A8A"] { color:#a9c8ff !important; }
      /* Re-tone Module II's inline status and guidance panels for the dark canvas. */
      .stApp:has(.crisp-theme-dark) main div[style*="background:#F8FAFC"] { background:#1b2a25 !important; border-color:#3d554b !important; }
      .stApp:has(.crisp-theme-dark) main div[style*="background:#F0FDF4"] { background:#19352a !important; border-color:#32684b !important; }
      .stApp:has(.crisp-theme-dark) main div[style*="background:#EFF6FF"] { background:#1d2b3c !important; border-color:#405a77 !important; }
      .stApp:has(.crisp-theme-dark) main div[style*="background:#FFFBEB"] { background:#382e1d !important; border-color:#715626 !important; }
      /* Preserve the bright image hero text and its original light-background palette. */
      .stApp:has(.crisp-theme-dark) .evolving-hero-copy h1,
      .stApp:has(.crisp-theme-dark) .evolving-hero-copy p,
      .stApp:has(.crisp-theme-dark) .evolving-hero-wordmark,
      .stApp:has(.crisp-theme-dark) .evolving-hero-tagline { color:#073f35 !important; }
      .stApp:has(.crisp-theme-dark) .modules-page { color:#d7e5df !important; }
      .stApp:has(.crisp-theme-dark) .module-card { background:#192622 !important; border-color:#36564a !important; }
      .stApp:has(.crisp-theme-dark) .module-heading { color:#e5efeb !important; }
      .stApp:has(.crisp-theme-dark) .module-description { color:#c8d8d1 !important; }
      .stApp:has(.crisp-theme-dark) .module-chip { background:#21372e !important; color:#bce8ce !important; }
      .stApp:has(.crisp-theme-dark) .module-card:nth-child(2) .module-chip { background:#26364a !important; color:#c4d8ff !important; }
      /* Module selection buttons and form controls need a dark inactive state. */
      .stApp:has(.crisp-theme-dark) [data-testid="stButton"] button[kind="secondary"],
      .stApp:has(.crisp-theme-dark) [data-testid="stBaseButton-secondary"] {
        background:#1b3029 !important; color:#e5efeb !important; border:1px solid #45675a !important;
      }
      .stApp:has(.crisp-theme-dark) [data-testid="stButton"] button[kind="secondary"] p,
      .stApp:has(.crisp-theme-dark) button[data-testid="stBaseButton-secondary"] p { color:#e5efeb !important; }
      .stApp:has(.crisp-theme-dark) [data-testid="stButton"] button[kind="secondary"]:hover,
      .stApp:has(.crisp-theme-dark) [data-testid="stBaseButton-secondary"]:hover {
        background:#254238 !important; color:#ffffff !important; border-color:#5d8b73 !important;
      }
      .stApp:has(.crisp-theme-dark) input::placeholder,
      .stApp:has(.crisp-theme-dark) textarea::placeholder { color:#9aada4 !important; opacity:1 !important; }
      .stApp:has(.crisp-theme-dark) [data-testid="stMarkdownContainer"] a { color:#75d6a0 !important; }
      .stApp:has(.crisp-theme-dark) [style*="color:#86868B" i] { color:#bdcec6 !important; }
      .stApp:has(.crisp-theme-dark) .required-selection-card {
        background:linear-gradient(110deg,#382f1e 0%,#30291d 100%) !important;
        border-color:#80632d !important; border-left-color:#e0a93f !important; box-shadow:0 5px 16px rgba(0,0,0,.2) !important;
      }
      .stApp:has(.crisp-theme-dark) .required-selection-heading { color:#ffe0a0 !important; }
      .stApp:has(.crisp-theme-dark) .required-selection-copy { color:#e8ca8d !important; }
      .stApp:has(.crisp-theme-dark) .required-selection-badge { background:#59451d !important; color:#ffe08a !important; }
      /* The radio choices and info alerts use pale surfaces, so give them dark text. */
      .stApp:has(.crisp-theme-dark) div[data-testid="stRadio"] div[role="radiogroup"] {
        background:#eaf0f2 !important; border-color:#c5d1d4 !important; box-shadow:none !important;
      }
      .stApp:has(.crisp-theme-dark) div[data-testid="stRadio"] div[role="radiogroup"] label,
      .stApp:has(.crisp-theme-dark) div[data-testid="stRadio"] div[role="radiogroup"] label p,
      .stApp:has(.crisp-theme-dark) div[data-testid="stRadio"] div[role="radiogroup"] label span,
      .stApp:has(.crisp-theme-dark) div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) * { color:#172b26 !important; }
      .stApp:has(.crisp-theme-dark) button:disabled,
      .stApp:has(.crisp-theme-dark) button[disabled],
      .stApp:has(.crisp-theme-dark) button[aria-disabled="true"] {
        background:#35433d !important; background-color:#35433d !important; border:1px solid #52675d !important;
        color:#d2ded8 !important; opacity:1 !important; box-shadow:none !important;
      }
      .stApp:has(.crisp-theme-dark) button:disabled p,
      .stApp:has(.crisp-theme-dark) button[disabled] p,
      .stApp:has(.crisp-theme-dark) button[aria-disabled="true"] p { color:#d2ded8 !important; opacity:1 !important; }
      .stApp:has(.crisp-theme-dark) input:disabled,
      .stApp:has(.crisp-theme-dark) textarea:disabled,
      .stApp:has(.crisp-theme-dark) [aria-disabled="true"] input {
        background:#24312c !important; color:#aebdb5 !important; border-color:#45564e !important; opacity:1 !important;
      }
      @media (prefers-reduced-motion: reduce) {
        .stApp:has(.crisp-theme-dark) * { scroll-behavior:auto !important; }
      }
    </style>
    """)

def load_all_styles():
    load_base_css()
