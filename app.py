"""
⚡ UXGuard AI - Indie Developer UX & Accessibility Micro-Audit Assistant
Innoviast AI Development Track | Week 5: Human-Centered AI Product Innovation Sprint
"""

import os
import streamlit as st
from PIL import Image
import ux_analyzer

# Safely attempt to load environment variables if python-dotenv is installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

st.set_page_config(
    page_title="UXGuard AI - Micro-Audit Assistant",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom Glassmorphism CSS Inject
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 10% 20%, rgba(15, 23, 42, 1) 0%, rgba(30, 41, 59, 1) 100%);
        color: #f8fafc;
    }

    /* Glass Container */
    .glass-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 20px;
    }

    /* Pinned Sticky Notes */
    .sticky-note {
        position: relative;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.4);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        color: #0f172a;
    }
    
    .sticky-note:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 30px -5px rgba(0, 0, 0, 0.5);
    }

    .sticky-pin {
        position: absolute;
        top: -12px;
        left: 50%;
        transform: translateX(-50%);
        font-size: 22px;
    }

    .sticky-accessibility {
        background: linear-gradient(135deg, #fef08a 0%, #fde047 100%);
        border-left: 6px solid #eab308;
    }

    .sticky-conversion {
        background: linear-gradient(135deg, #fbcfe8 0%, #f472b6 100%);
        border-left: 6px solid #ec4899;
    }

    .sticky-layout {
        background: linear-gradient(135deg, #bbf7d0 0%, #4ade80 100%);
        border-left: 6px solid #22c55e;
    }

    .note-title {
        font-size: 16px;
        font-weight: 800;
        margin-bottom: 6px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .note-wcag {
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        background: rgba(0, 0, 0, 0.12);
        padding: 2px 8px;
        border-radius: 4px;
        margin-left: auto;
    }

    .note-desc {
        font-size: 14px;
        line-height: 1.5;
        margin-top: 8px;
        color: #1e293b;
    }

    .score-badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 100px;
        height: 100px;
        border-radius: 50%;
        font-size: 36px;
        font-weight: 900;
        color: #ffffff;
        background: radial-gradient(circle, #2563eb 0%, #1d4ed8 100%);
        box-shadow: 0 0 25px rgba(37, 99, 235, 0.6);
    }

    /* Disclaimer Footer */
    .disclaimer-text {
        font-size: 12px;
        color: #94a3b8;
        text-align: center;
        margin-top: 30px;
        font-style: italic;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar Credentials & Info
user_api_key = os.getenv("OPENAI_API_KEY", "")

with st.sidebar:
    st.image("https://img.icons8.com/isometric-line/100/lightning-bolt.png", width=60)
    st.title("⚡ UXGuard AI")
    

    st.markdown("---")
    st.subheader("💡 About MVP")
    st.markdown(
        "UXGuard AI provides instant micro-audits of landing page screenshots for "
        "**WCAG color contrast**, **CTA button visibility**, and **responsive layouts**."
    )
    st.info("🛡️ **Privacy Assured**: Images are processed in-memory and never stored.")

# Header Bar
st.markdown("## ⚡ UXGuard AI: Landing Page Micro-Audit Assistant")
st.markdown(
    "*Instant WCAG Accessibility Compliance & UI Conversion Friction Scanner for Indie Developers*"
)

# Main Grid Layout
col_left, col_right = st.columns([1, 1.2], gap="large")

with col_left:
    st.markdown("### 📥 Project Input")
    
    # Preset Selector
    sample_choice = st.selectbox(
        "🎯 Or test with a pre-loaded sample UI:",
        options=[
            "Upload Custom Image / URL",
            "Sample 1: Low Contrast Landing Page (#666 on White)",
            "Sample 2: Invisible CTA SaaS Hero Section",
            "Sample 3: WCAG Compliant Dashboard UI",
            "Sample 4: Low Resolution Scan (< 600px width)",
        ],
    )

    image_to_analyze = None

    if sample_choice == "Sample 1: Low Contrast Landing Page (#666 on White)":
        sample_path = os.path.join("sample_images", "low_contrast_landing.png")
        if os.path.exists(sample_path):
            image_to_analyze = Image.open(sample_path)
            st.image(image_to_analyze, caption="Loaded: Sample 1", use_container_width=True)

    elif sample_choice == "Sample 2: Invisible CTA SaaS Hero Section":
        sample_path = os.path.join("sample_images", "invisible_cta_saas.png")
        if os.path.exists(sample_path):
            image_to_analyze = Image.open(sample_path)
            st.image(image_to_analyze, caption="Loaded: Sample 2", use_container_width=True)

    elif sample_choice == "Sample 3: WCAG Compliant Dashboard UI":
        sample_path = os.path.join("sample_images", "wcag_compliant_dashboard.png")
        if os.path.exists(sample_path):
            image_to_analyze = Image.open(sample_path)
            st.image(image_to_analyze, caption="Loaded: Sample 3", use_container_width=True)

    elif sample_choice == "Sample 4: Low Resolution Scan (< 600px width)":
        sample_path = os.path.join("sample_images", "low_res_sample.png")
        if os.path.exists(sample_path):
            image_to_analyze = Image.open(sample_path)
            st.image(image_to_analyze, caption="Loaded: Sample 4", use_container_width=True)

    else:
        uploaded_file = st.file_uploader(
            "Upload Landing Page Screenshot", type=["png", "jpg", "jpeg", "webp"]
        )
        url_input = st.text_input("Or Paste Landing Page URL", placeholder="https://my-saas-mvp.com")

        if uploaded_file is not None:
            image_to_analyze = Image.open(uploaded_file)
            st.image(image_to_analyze, caption="Uploaded Screenshot", use_container_width=True)
        elif url_input:
            st.info("🌐 URL target received. Simulating screenshot render for analysis...")
            # Default placeholder image for URL mock
            sample_path = os.path.join("sample_images", "low_contrast_landing.png")
            if os.path.exists(sample_path):
                image_to_analyze = Image.open(sample_path)

    run_btn = st.button("⚡ Generate Quick Sketchpad Notes", type="primary", use_container_width=True)

with col_right:
    st.markdown("### 📝 AI Sketchpad Feedback")

    if run_btn or image_to_analyze is not None:
        if image_to_analyze is None:
            st.warning("Please upload an image or select a sample UI to begin audit.")
        else:
            with st.spinner("Analyzing WCAG contrast ratios and CTA friction..."):
                audit = ux_analyzer.run_ux_audit(image_to_analyze, api_key=user_api_key)

            score = audit.get("ux_health_score", 75)
            engine = audit.get("engine", "Offline Engine")
            cards = audit.get("cards", [])
            is_low_res = audit.get("is_low_res", False)
            res_warning = audit.get("resolution_warning")

            # Low resolution alert banner if applicable
            if is_low_res and res_warning:
                st.warning(res_warning)

            # Score Bar
            sc_col1, sc_col2 = st.columns([1, 3])
            with sc_col1:
                st.markdown(f'<div class="score-badge">{score}</div>', unsafe_allow_html=True)
            with sc_col2:
                st.markdown(f"#### Overall UX Health Score: **{score}/100**")
                st.caption(f"Engine: **{engine}** | Resolution: `{audit.get('dimensions', 'N/A')}`")
                if score >= 80:
                    st.success("Great job! UI has strong contrast and clear calls to action.")
                elif score >= 50:
                    st.warning("Action Needed: Moderate accessibility or CTA visibility issues found.")
                else:
                    st.error("Critical Friction: Severe WCAG contrast failures detected.")

            st.markdown("---")

            # Filter tabs
            tab_all, tab_access, tab_conv, tab_layout = st.tabs(
                ["All Notes", "🚨 Accessibility", "💡 Conversion", "✅ Layout"]
            )

            def render_card(card):
                cat = card.get("category", "accessibility").lower()
                style_class = "sticky-accessibility"
                pin_emoji = "📌"
                if cat == "conversion":
                    style_class = "sticky-conversion"
                    pin_emoji = "💡"
                elif cat == "layout":
                    style_class = "sticky-layout"
                    pin_emoji = "✅"

                title = card.get("title", "UI Issue")
                wcag = card.get("wcag", "General")
                desc = card.get("description", "")
                recom = card.get("recommendation", "")
                snippet = card.get("code_snippet")

                st.markdown(
                    f"""
                    <div class="sticky-note {style_class}">
                        <div class="note-title">
                            <span>{pin_emoji} {title}</span>
                            <span class="note-wcag">{wcag}</span>
                        </div>
                        <div class="note-desc">{desc}</div>
                        <div style="margin-top: 8px; font-weight: 600; font-size: 13px;">👉 Fix: {recom}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if snippet:
                    st.code(snippet, language="css")

            with tab_all:
                for c in cards:
                    render_card(c)

            with tab_access:
                access_cards = [c for c in cards if c.get("category") == "accessibility"]
                for c in (access_cards or cards):
                    render_card(c)

            with tab_conv:
                conv_cards = [c for c in cards if c.get("category") == "conversion"]
                for c in (conv_cards or cards):
                    render_card(c)

            with tab_layout:
                layout_cards = [c for c in cards if c.get("category") == "layout"]
                for c in (layout_cards or cards):
                    render_card(c)

    else:
        st.info("👈 Select a sample UI or upload a screenshot on the left to view audit notes.")

# Disclaimer Footer
st.markdown("---")
st.markdown(
    '<div class="disclaimer-text">'
    '⚠️ <strong>Human Review & Safe Fallback Disclaimer:</strong> '
    'AI-generated audits are suggestions only. Developers must manually verify color contrast ratios, '
    'accessibility compliance, and UI layouts on real target devices.'
    '</div>',
    unsafe_allow_html=True,
)
