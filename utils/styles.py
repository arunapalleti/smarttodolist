import streamlit as st

def load_css():
    """
    Generates and injects custom CSS based on the active theme (light or dark mode)
    selected in st.session_state.
    """
    # Ensure theme is initialized in session state
    if "theme" not in st.session_state:
        st.session_state["theme"] = "light"

    theme = st.session_state["theme"]

    # Define color palettes
    if theme == "dark":
        primary = "#3B82F6"        # Vibrant Blue
        accent = "#8B5CF6"         # Vibrant Purple
        bg = "#0F172A"             # Slate 900
        card_bg = "#1E293B"        # Slate 800
        text_color = "#F1F5F9"     # Slate 100
        text_muted = "#94A3B8"     # Slate 400
        border_color = "#334155"   # Slate 700
        shadow = "rgba(0, 0, 0, 0.3) 0px 4px 12px"
        hover_shadow = "rgba(0, 0, 0, 0.5) 0px 8px 24px"
    else:
        primary = "#2563EB"        # Blue 600
        accent = "#7C3AED"         # Purple 600
        bg = "#F8FAFC"             # Slate 50
        card_bg = "#FFFFFF"
        text_color = "#0F172A"     # Slate 900
        text_muted = "#64748B"     # Slate 500
        border_color = "#E2E8F0"   # Slate 200
        shadow = "rgba(0, 0, 0, 0.04) 0px 4px 12px"
        hover_shadow = "rgba(0, 0, 0, 0.08) 0px 8px 24px"

    # CSS Injection
    css_content = f"""
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

    :root {{
        --primary-color: {primary};
        --accent-color: {accent};
        --bg-color: {bg};
        --card-bg: {card_bg};
        --text-color: {text_color};
        --text-muted: {text_muted};
        --border-color: {border_color};
    }}

    /* Global Typography Reset */
    html, body, [class*="css"], .stMarkdown, p, h1, h2, h3, h4, h5, h6 {{
        font-family: 'Plus Jakarta Sans', 'Outfit', -apple-system, sans-serif !important;
    }}

    /* Hide Streamlit default styling elements for a more native app feel */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}

    /* Apply main app background */
    .stApp {{
        background-color: {bg} !important;
        color: {text_color} !important;
    }}

    /* Beautiful Gradient Headers */
    .gradient-text {{
        background: linear-gradient(135deg, {primary} 0%, {accent} 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        letter-spacing: -0.025em;
    }}

    .sub-text {{
        color: {text_muted};
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }}

    /* Notion/ClickUp Style Cards */
    .custom-card {{
        background-color: {card_bg};
        border: 1px solid {border_color};
        border-radius: 16px;
        padding: 24px;
        box-shadow: {shadow};
        margin-bottom: 20px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }}
    .custom-card:hover {{
        transform: translateY(-2px);
        box-shadow: {hover_shadow};
        border-color: {primary}80;
    }}

    /* Metrics Visual Cards */
    .metric-container {{
        display: flex;
        align-items: center;
        background-color: {card_bg};
        border: 1px solid {border_color};
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 15px;
        box-shadow: {shadow};
        transition: all 0.2s ease-in-out;
    }}
    .metric-container:hover {{
        border-color: {primary}60;
        transform: translateY(-1px);
    }}
    .metric-icon {{
        font-size: 24px;
        background: linear-gradient(135deg, {primary}20 0%, {accent}20 100%);
        color: {primary};
        width: 48px;
        height: 48px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-right: 16px;
    }}
    .metric-info {{
        display: flex;
        flex-direction: column;
    }}
    .metric-label {{
        font-size: 0.85rem;
        color: {text_muted};
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 0.05em;
    }}
    .metric-value {{
        font-size: 1.6rem;
        font-weight: 700;
        color: {text_color};
    }}

    /* Custom Tag / Badge design */
    .badge {{
        display: inline-block;
        padding: 4px 10px;
        font-size: 0.75rem;
        font-weight: 600;
        border-radius: 20px;
        text-transform: uppercase;
        letter-spacing: 0.03em;
        margin-right: 6px;
    }}
    .badge-high {{
        background-color: #FEE2E2;
        color: #EF4444;
    }}
    .badge-medium {{
        background-color: #FEF3C7;
        color: #D97706;
    }}
    .badge-low {{
        background-color: #ECFDF5;
        color: #10B981;
    }}
    .badge-category {{
        background-color: #EFF6FF;
        color: #2563EB;
    }}

    /* Style Streamlit native buttons */
    div.stButton > button {{
        background: linear-gradient(135deg, {primary} 0%, {primary}dd 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 8px 20px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease-in-out !important;
        box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2) !important;
    }}
    div.stButton > button:hover {{
        background: linear-gradient(135deg, {accent} 0%, {accent}dd 100%) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 12px -1px rgba(124, 58, 237, 0.3) !important;
    }}
    
    /* Secondary/Action Buttons (e.g. edit, delete) */
    .st-emotion-cache-1vt4y4q, .st-emotion-cache-19vt5n1 {{
        border-radius: 8px !important;
    }}

    /* Custom Divider */
    .custom-hr {{
        height: 1px;
        background-color: {border_color};
        margin: 24px 0;
        border: none;
    }}
    </style>
    """
    st.markdown(css_content, unsafe_allow_html=True)

def render_metric_card(label: str, value: str, icon: str):
    """
    Renders a custom styled metric card using HTML.
    """
    card_html = f"""
    <div class="metric-container">
        <div class="metric-icon">{icon}</div>
        <div class="metric-info">
            <span class="metric-label">{label}</span>
            <span class="metric-value">{value}</span>
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)
