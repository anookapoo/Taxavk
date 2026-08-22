"""
DTAA Advisor - Main Streamlit Application
AI-Powered Double Tax Treaty Advisory Suite for Chartered Accountants
Built under Income Tax Act, 2025 | Income Tax Rules, 2026
TAXAVK — Beespoke Tax Advisors | AICA Level 2 Capstone 2026
"""

import streamlit as st
import pandas as pd
import os
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="DTAA Advisor | TAXAVK",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS — TAXAVK Robotic-Green theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&family=Share+Tech+Mono&display=swap');

    :root {
        --taxavk-black:   #0B0F0D;
        --taxavk-panel:   #101613;
        --taxavk-green:   #00E68A;
        --taxavk-green-2: #00B96B;
        --taxavk-green-dim: #0A3B29;
        --taxavk-grid:    rgba(0,230,138,0.14);
        --taxavk-text:    #D7FCE9;
        --taxavk-muted:   #7FA394;
    }

    /* App background — subtle circuit / grid texture */
    .stApp {
        background-color: var(--taxavk-black);
        background-image:
            linear-gradient(var(--taxavk-grid) 1px, transparent 1px),
            linear-gradient(90deg, var(--taxavk-grid) 1px, transparent 1px);
        background-size: 34px 34px;
    }
    html, body, [class*="css"] { color: var(--taxavk-text); }

    /* Main header — robotic HUD panel */
    .main-header {
        background: linear-gradient(135deg, #06120D, #0E2A1D 55%, #06120D);
        color: var(--taxavk-text);
        padding: 1.6rem 2rem;
        border-radius: 10px;
        border: 1px solid var(--taxavk-green);
        box-shadow: 0 0 18px rgba(0,230,138,0.25), inset 0 0 30px rgba(0,230,138,0.05);
        margin-bottom: 1.5rem;
        position: relative;
    }
    .main-header::before {
        content: "";
        position: absolute; top: 0; left: 0; right: 0; height: 3px;
        background: linear-gradient(90deg, transparent, var(--taxavk-green), transparent);
    }
    .main-header h1 {
        color: var(--taxavk-green);
        margin: 0; font-size: 2rem;
        font-family: 'Orbitron', sans-serif; font-weight: 700;
        letter-spacing: 1px;
        text-shadow: 0 0 12px rgba(0,230,138,0.55);
    }
    .main-header p {
        color: var(--taxavk-muted); margin: 0.4rem 0 0; font-size: 0.9rem;
        font-family: 'Share Tech Mono', monospace;
    }
    .main-header .brand-tag {
        display: inline-block; margin-top: 0.6rem;
        font-family: 'Orbitron', sans-serif; font-size: 0.75rem;
        letter-spacing: 2px; color: var(--taxavk-black);
        background: var(--taxavk-green); padding: 3px 10px; border-radius: 4px;
    }

    /* Risk badges */
    .risk-low { background: rgba(0,230,138,0.15); color: #00E68A; padding: 6px 14px;
                border-radius: 4px; font-weight: 600; font-size: 0.85rem;
                border: 1px solid rgba(0,230,138,0.4); font-family: 'Share Tech Mono', monospace; }
    .risk-med { background: rgba(255,196,0,0.12); color: #FFC400; padding: 6px 14px;
                border-radius: 4px; font-weight: 600; font-size: 0.85rem;
                border: 1px solid rgba(255,196,0,0.4); font-family: 'Share Tech Mono', monospace; }
    .risk-high { background: rgba(255,64,64,0.12); color: #FF5C5C; padding: 6px 14px;
                 border-radius: 4px; font-weight: 600; font-size: 0.85rem;
                 border: 1px solid rgba(255,64,64,0.4); font-family: 'Share Tech Mono', monospace; }

    /* Info boxes */
    .ita-box { background: rgba(0,230,138,0.06); border-left: 3px solid var(--taxavk-green);
               padding: 0.8rem 1rem; border-radius: 0 6px 6px 0;
               margin: 0.8rem 0; font-size: 0.85rem; color: var(--taxavk-text);
               font-family: 'Share Tech Mono', monospace; }
    .warning-box { background: rgba(255,64,64,0.08); border-left: 3px solid #FF5C5C;
                   padding: 0.8rem 1rem; border-radius: 0 6px 6px 0;
                   margin: 0.8rem 0; font-size: 0.85rem; color: #FF9C9C;
                   font-family: 'Share Tech Mono', monospace; }
    .success-box { background: rgba(0,230,138,0.10); border-left: 3px solid var(--taxavk-green-2);
                   padding: 0.8rem 1rem; border-radius: 0 6px 6px 0;
                   margin: 0.8rem 0; font-size: 0.85rem; color: var(--taxavk-green);
                   font-family: 'Share Tech Mono', monospace; }

    /* Cards */
    .metric-card { background: var(--taxavk-panel); border: 1px solid var(--taxavk-green-dim);
                   border-radius: 8px; padding: 1rem; text-align: center;
                   box-shadow: 0 0 10px rgba(0,230,138,0.08); }
    .metric-card h3 { color: var(--taxavk-green); font-size: 1.8rem; margin: 0;
                       font-family: 'Orbitron', sans-serif; text-shadow: 0 0 8px rgba(0,230,138,0.4); }
    .metric-card p { color: var(--taxavk-muted); font-size: 0.75rem; margin: 0.3rem 0 0;
                      font-family: 'Share Tech Mono', monospace; letter-spacing: 0.5px; text-transform: uppercase; }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #06110C, #0A1712);
        border-right: 1px solid var(--taxavk-green-dim);
    }
    .css-1d391kg { background: #06110C; }

    /* Buttons — robotic accent */
    .stButton > button {
        background: linear-gradient(135deg, var(--taxavk-green-2), var(--taxavk-green));
        color: #05130D; font-family: 'Orbitron', sans-serif; font-weight: 700;
        border: none; border-radius: 6px; letter-spacing: 0.5px;
        box-shadow: 0 0 12px rgba(0,230,138,0.35);
    }
    .stButton > button:hover {
        box-shadow: 0 0 20px rgba(0,230,138,0.6);
        transform: translateY(-1px);
    }

    /* Tabs */
    .stTabs [data-baseweb="tab"] {
        font-family: 'Share Tech Mono', monospace; color: var(--taxavk-muted);
    }
    .stTabs [aria-selected="true"] {
        color: var(--taxavk-green) !important;
        border-bottom-color: var(--taxavk-green) !important;
    }

    /* Output area */
    .output-box { background: var(--taxavk-panel); border: 1px solid var(--taxavk-green-dim);
                  border-radius: 6px; padding: 1.2rem;
                  font-family: 'Share Tech Mono', monospace; line-height: 1.7;
                  color: var(--taxavk-text); }

    /* Headings */
    h1, h2, h3 { font-family: 'Orbitron', sans-serif; color: var(--taxavk-green); }

    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ── MARKDOWN STRIPPER — for clean plain text downloads ───────────────────────
def strip_markdown(text):
    import re
    text = re.sub(r'^#{1,6}\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'\*{1,3}(.*?)\*{1,3}', r'\1', text)
    text = re.sub(r'^---+$', '─' * 60, text, flags=re.MULTILINE)
    text = re.sub(r'^\|[-| :]+\|$', '', text, flags=re.MULTILINE)
    text = re.sub(r'^\|(.+)\|$', lambda m: '  '.join(
        c.strip() for c in m.group(1).split('|') if c.strip()
    ), text, flags=re.MULTILINE)
    text = re.sub(r'`{1,3}', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


# ── IMPORTS (lazy to handle missing packages gracefully) ──────────────────
def import_modules():
    try:
        from treaty_reader import (get_available_treaties, get_all_treaty_names,
                                   detect_country_from_filename, TREATIES_FOLDER)
        from advisor import (generate_advisory, generate_notice_reply,
                             generate_rate_comparison, classify_form_145,
                             get_claude_client)
        return True, get_available_treaties, get_all_treaty_names, \
               detect_country_from_filename, TREATIES_FOLDER, \
               generate_advisory, generate_notice_reply, \
               generate_rate_comparison, classify_form_145, get_claude_client
    except ImportError as e:
        return False, str(e), None, None, None, None, None, None, None, None


result = import_modules()
MODULES_OK = result[0]


# ── HEADER ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🤖 DTAA ADVISOR</h1>
    <p>AI-Powered Double Tax Treaty Advisory Suite &nbsp;|&nbsp;
       Built under Income Tax Act, 2025 &nbsp;|&nbsp;
       Income Tax Rules, 2026</p>
    <span class="brand-tag">TAXAVK — BEESPOKE TAX ADVISORS</span>
</div>
""", unsafe_allow_html=True)

# ITA 2025 banner
st.markdown("""
<div class="ita-box">
<b>ITA 2025 Active:</b> Form 145 (replaces 15CA) &nbsp;|&nbsp;
Form 146 (replaces 15CB) &nbsp;|&nbsp;
Form 41 mandatory (replaces Form 10F) &nbsp;|&nbsp;
Section 393 (replaces Section 195) &nbsp;|&nbsp;
Rule 220(3) exempt list — 33 categories
</div>
""", unsafe_allow_html=True)


# ── SIDEBAR ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🤖 DTAA Advisor")
    st.markdown("**TAXAVK — Beespoke Tax Advisors**")
    st.markdown("---")

    # Password-based AI access — one password per user, managed via Streamlit Secrets
    st.markdown("#### 🔑 AI Features Access")
    st.caption("Enter access password provided by TAXAVK — Beespoke Tax Advisors.")
    access_password = st.text_input(
        "Access Password",
        value="",
        type="password",
        placeholder="Enter password...",
        help="Contact TAXAVK — Beespoke Tax Advisors for access."
    )

    # Load valid passwords list from Secrets
    # In Streamlit Secrets set: PASSWORDS = ["KKUSER001", "KKUSER002", "KKUSER003"]
    valid_passwords = st.secrets.get("PASSWORDS", [])

    if access_password and access_password in valid_passwords:
        if "ANTHROPIC_API_KEY" in st.secrets:
            os.environ["ANTHROPIC_API_KEY"] = st.secrets["ANTHROPIC_API_KEY"]
        st.success("✅ Access granted")
    elif access_password:
        os.environ.pop("ANTHROPIC_API_KEY", None)
        st.error("❌ Incorrect password. Contact TAXAVK — Beespoke Tax Advisors.")
    else:
        os.environ.pop("ANTHROPIC_API_KEY", None)

    st.markdown("---")

    # Treaties status
    st.markdown("#### 📂 Treaty Library")
    treaties_path = Path(__file__).parent / "treaties"
    if treaties_path.exists():
        pdfs = list(treaties_path.glob("*.pdf"))
        st.success(f"✅ {len(pdfs)} treaty PDFs loaded")
        with st.expander("View loaded treaties"):
            for pdf in sorted(pdfs):
                if "afghanistan" not in pdf.name.lower():
                    st.caption(f"📄 {pdf.name[:50]}")
    else:
        st.error("❌ Treaties folder not found")
        st.caption("Expected: treaties/ folder in project root")
        st.info("Create treaties/ folder in your repo and add treaty PDFs")

    st.markdown("---")
    st.markdown("#### ℹ️ About")
    st.caption("AICA Level 2 Capstone Project")
    st.caption("May 2026")
    st.caption("25 Indian DTAAs covered")


# ── STATS ROW ─────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown('<div class="metric-card"><h3>25</h3><p>Indian DTAAs</p></div>',
                unsafe_allow_html=True)
with col2:
    treaties_path = Path(__file__).parent / "treaties"
    count = len(list(treaties_path.glob("*.pdf"))) if treaties_path.exists() else 0
    st.markdown(f'<div class="metric-card"><h3>{count}</h3><p>PDFs Loaded</p></div>',
                unsafe_allow_html=True)
with col3:
    st.markdown('<div class="metric-card"><h3>5</h3><p>Core Modules</p></div>',
                unsafe_allow_html=True)
with col4:
    st.markdown('<div class="metric-card"><h3>&lt;10m</h3><p>Per Advisory</p></div>',
                unsafe_allow_html=True)

st.markdown("---")


# ── TABS ──────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "🔍 DTAA Rate Lookup",
    "📋 AI Advisory",
    "📄 Form 145 Classifier",
    "📨 Notice Reply Drafter",
    "📚 Treaty Search",
    "📝 Form 145 Draft",
    "🏛️ Form 146 Draft",
    "📋 Form 41 Template"
])


# ════════════════════════════════════════════════════════════════════════════
# TAB 1 — DTAA RATE LOOKUP
# ════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("### 🔍 DTAA Rate Comparator")
    st.caption("Compare DTAA rates vs domestic Section 393 rates. "
               "Green = DTAA beneficial. ⚠️ = Use domestic rate.")

    # Rate database
    rate_data = {
        "Country": ["USA", "UK", "UAE", "Singapore", "Mauritius", "Germany",
                    "Japan", "Canada", "Australia", "Netherlands", "France",
                    "Switzerland", "Hong Kong", "Malaysia", "China",
                    "New Zealand", "South Africa", "Sri Lanka", "Thailand", "Italy"],
        "Dividend DTAA%": [15, 15, 10, 15, "Nil", 10, 10, 15, 15, 10,
                            10, 10, 5, 10, 10, 15, 10, 15, 15, 15],
        "Interest DTAA%": [15, 15, 12.5, 15, "Nil", 10, 10, 15, 15, 10,
                            10, 10, 10, 10, 10, 10, 10, 10, 15, 15],
        "Royalty DTAA%": [15, 15, 10, 10, 15, 10, 10, 15, 10, 10,
                           10, 10, 10, 10, 10, 10, 10, 10, 15, 20],
        "FTS DTAA%": [15, 15, "N/A", 10, "N/A", 10, 10, 15, 10, 10,
                       10, 10, 10, 10, 10, "N/A", 10, 10, 15, 20],
        "Cap Gains DTAA%": ["Domestic", "Domestic", "Exempt", "Domestic",
                             "Domestic*", "Domestic", "Domestic", "Domestic",
                             "Domestic", "Domestic", "Domestic", "Domestic",
                             "Exempt", "Exempt", "Domestic", "Domestic",
                             "Domestic", "Domestic", "Domestic", "Domestic"],
        "MLI": ["No", "Yes", "Yes", "Yes", "Yes", "Yes", "No", "Yes", "Yes",
                 "Yes", "Yes", "Yes", "No", "Yes", "Partial", "Yes",
                 "No", "No", "No", "Yes"],
        "GAAR Risk": ["LOW", "MEDIUM", "MEDIUM", "MEDIUM", "HIGH", "MEDIUM",
                       "LOW", "MEDIUM", "MEDIUM", "MEDIUM", "MEDIUM", "MEDIUM",
                       "LOW", "MEDIUM", "MEDIUM", "LOW", "LOW", "LOW",
                       "LOW", "MEDIUM"],
    }

    df = pd.DataFrame(rate_data)

    col_a, col_b = st.columns([1, 2])
    with col_a:
        selected_country = st.selectbox(
            "Select Country",
            options=["All Countries"] + df["Country"].tolist()
        )
        income_filter = st.selectbox(
            "Income Type",
            ["All", "Dividend", "Interest", "Royalty", "FTS", "Capital Gains"]
        )

    with col_b:
        # Domestic rates reference
        st.markdown("""
        <div class="ita-box">
        <b>Domestic Rates (Section 393 ITA 2025):</b><br>
        Dividend: 20% + SC + Cess &nbsp;|&nbsp;
        Interest: 20% + SC + Cess &nbsp;|&nbsp;
        Royalty: 10% + SC + Cess &nbsp;|&nbsp;
        FTS: 10% + SC + Cess &nbsp;|&nbsp;
        Capital Gains: 12.5% (LTCG Sec 112A) / 20% (STCG)
        </div>
        """, unsafe_allow_html=True)

        if selected_country == "Italy":
            st.markdown("""
            <div class="warning-box">
            ⚠️ <b>Italy Royalty Trap:</b> DTAA rate is 20% vs domestic 10%.
            Always use domestic rate for India-Italy royalty payments.
            </div>
            """, unsafe_allow_html=True)

        if selected_country == "Mauritius" and income_filter in ["Capital Gains", "All"]:
            st.markdown("""
            <div class="warning-box">
            ⚠️ <b>Mauritius Capital Gains:</b> Post-2016 Protocol — shares acquired after 1 April 2017
            taxable at full domestic rate (12.5% LTCG). Grandfathering only for pre-April 2017 acquisitions.
            HIGH GAAR risk — substance in Mauritius must be demonstrated.
            </div>
            """, unsafe_allow_html=True)

    # Display table
    if selected_country != "All Countries":
        display_df = df[df["Country"] == selected_country]
    else:
        display_df = df

    # Filter columns based on income type
    if income_filter == "Dividend":
        display_df = display_df[["Country", "Dividend DTAA%", "MLI", "GAAR Risk"]]
    elif income_filter == "Interest":
        display_df = display_df[["Country", "Interest DTAA%", "MLI", "GAAR Risk"]]
    elif income_filter == "Royalty":
        display_df = display_df[["Country", "Royalty DTAA%", "MLI", "GAAR Risk"]]
    elif income_filter == "FTS":
        display_df = display_df[["Country", "FTS DTAA%", "MLI", "GAAR Risk"]]
    elif income_filter == "Capital Gains":
        display_df = display_df[["Country", "Cap Gains DTAA%", "MLI", "GAAR Risk"]]

    # Color code GAAR risk
    def color_gaar(val):
        colors = {"HIGH": "background-color: #FCE4D6; color: #9C0006",
                  "MEDIUM": "background-color: #FFF2CC; color: #7D6608",
                  "LOW": "background-color: #E2EFDA; color: #375623"}
        return colors.get(val, "")

    if "GAAR Risk" in display_df.columns:
        styled_df = display_df.style.map(color_gaar, subset=["GAAR Risk"])
    else:
        styled_df = display_df.style
    st.dataframe(styled_df, use_container_width=True, hide_index=True)

    if selected_country != "All Countries":
        row = df[df["Country"] == selected_country].iloc[0]
        st.markdown("#### Key Notes")
        c1, c2, c3 = st.columns(3)
        with c1:
            risk = row["GAAR Risk"]
            icon = "🔴" if risk == "HIGH" else "🟡" if risk == "MEDIUM" else "🟢"
            st.metric("GAAR Risk", f"{icon} {risk}")
        with c2:
            st.metric("MLI Applies", "✅ Yes" if row["MLI"] == "Yes" else "❌ No")
        with c3:
            st.metric("Form 41", "✅ Mandatory")

        # AI Rate Analysis button
        if st.button(f"🤖 Get AI Rate Analysis for {selected_country}", type="primary"):
            with st.spinner(f"Analysing India-{selected_country} DTAA rates..."):
                    try:
                        from advisor import generate_rate_comparison
                        result = generate_rate_comparison(selected_country)
                        st.markdown("#### AI Rate Analysis")
                        st.markdown(
                            f'<div class="output-box">{result}</div>',
                            unsafe_allow_html=True
                        )
                    except Exception as e:
                        st.error(f"Error: {str(e)}")


# ════════════════════════════════════════════════════════════════════════════
# TAB 2 — AI ADVISORY
# ════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("### 📋 AI-Powered DTAA Advisory")
    st.caption("Describe your cross-border transaction. "
               "The AI reads the actual treaty PDF and generates a structured advisory.")

    col1, col2 = st.columns(2)
    with col1:
        adv_country = st.selectbox(
            "Country of Payee/Recipient",
            ["USA", "UK", "UAE", "Singapore", "Mauritius", "Germany",
             "Japan", "Canada", "Australia", "Netherlands", "France",
             "Switzerland", "Hong Kong", "Malaysia", "China",
             "New Zealand", "South Africa", "Sri Lanka", "Thailand", "Italy"],
            key="adv_country"
        )
        adv_income = st.selectbox(
            "Nature of Income",
            ["Royalty / Software Licence", "Fees for Technical Services (FTS)",
             "Dividend", "Interest", "Capital Gains", "Salary / Employment Income",
             "Business Profits / PE income", "Other Income"],
            key="adv_income"
        )

    with col2:
        adv_amount = st.number_input(
            "Transaction Amount (Rs. Lakhs)",
            min_value=0.0, value=25.0, step=1.0
        )
        adv_trc = st.selectbox(
            "TRC Available?",
            ["Yes — TRC obtained", "No — TRC not yet obtained",
             "In process of obtaining"]
        )

    adv_details = st.text_area(
        "Transaction Details",
        placeholder="Describe the transaction: e.g. Indian company paying annual software licence "
                    "fee of Rs. 25 lakhs to a US-based company. Services involve use of proprietary "
                    "software under EULA. No copyright rights transferred.",
        height=100
    )

    use_treaty_pdf = st.checkbox(
        "📄 Use actual treaty PDF for analysis (recommended)",
        value=True
    )

    # Demo scenarios

    if st.button("🤖 Generate DTAA Advisory", type="primary", key="gen_advisory"):
        if not adv_details.strip():
            st.warning("Please describe the transaction details.")
        elif not os.getenv("ANTHROPIC_API_KEY"):
            st.warning("🔑 Please enter your access password in the sidebar to use AI Advisory.")
        else:
            income_map = {
                "Royalty / Software Licence": "royalty",
                "Fees for Technical Services (FTS)": "fts",
                "Dividend": "dividend",
                "Interest": "interest",
                "Capital Gains": "capital gains",
                "Salary / Employment Income": "salary",
                "Business Profits / PE income": "business profits",
                "Other Income": "other"
            }
            income_type = income_map.get(adv_income, adv_income.lower())
            full_details = (f"{adv_details}\n\nAmount: Rs. {adv_amount} lakhs. "
                           f"TRC status: {adv_trc}.")

            with st.spinner("Reading treaty PDF and generating advisory... (20-30 seconds)"):
                try:
                    from advisor import generate_advisory
                    result = generate_advisory(
                        adv_country, income_type,
                        full_details, use_treaty_pdf
                    )
                    st.markdown("#### Advisory Output")
                    st.markdown(result)
                    st.download_button(
                        "📥 Download Advisory as Text",
                        data=strip_markdown(result),
                        file_name=f"DTAA_Advisory_{adv_country}_{income_type}.txt",
                        mime="text/plain"
                    )
                except Exception as e:
                    st.error(f"Error generating advisory: {str(e)}")


# ════════════════════════════════════════════════════════════════════════════
# TAB 3 — FORM 145 CLASSIFIER
# ════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("### 📄 Form 145 / Form 146 Classifier")
    st.markdown("""
    <div class="ita-box">
    <b>ITA 2025 Update (w.e.f. 1 April 2026):</b>
    Form 15CA → <b>Form 145</b> &nbsp;|&nbsp;
    Form 15CB → <b>Form 146</b> &nbsp;|&nbsp;
    Rule 37BB → <b>Rule 220(3)</b> (33 exempt categories) &nbsp;|&nbsp;
    Form 10F → <b>Form 41</b> (mandatory)
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        f_payment = st.selectbox(
            "Nature of Payment",
            ["Royalty / Software Licence", "Fees for Technical Services",
             "Dividend to NRI", "Interest to NR Lender",
             "Capital Gains (NR seller)", "Salary to NR Employee",
             "Import of Goods", "Professional Services",
             "Rent of Foreign Property", "Partnership Profit",
             "RBI Exempt List Payment"]
        )
    with col2:
        f_amount = st.number_input("Amount (Rs. Lakhs)", min_value=0.0, value=10.0)
    with col3:
        f_taxable = st.selectbox(
            "Taxable in India?",
            ["Yes — chargeable to tax", "No — not chargeable", "Exempt under Rule 220(3)"]
        )

    f_dtaa = st.selectbox(
        "DTAA Benefit Claimed?",
        ["Yes — DTAA rate applied", "No — domestic rate applied",
         "Nil TDS — Article 7 (Business Profits, no PE)"]
    )

    # Instant classification logic
    st.markdown("#### Instant Classification")

    if f_payment == "Import of Goods" or "Exempt" in f_taxable:
        part = "PART D"
        part_color = "#DDEBF7"
        part_text_color = "#185FA5"
        form146 = "❌ Not Required"
        form41 = "❌ Not Required"
        note = "RBI exempt list under Rule 220(3) — No Form 145 required at all."
    elif "not chargeable" in f_taxable and f_amount <= 5:
        part = "PART A"
        part_color = "#E2EFDA"
        part_text_color = "#375623"
        form146 = "❌ Not Required"
        form41 = "✅ Required if DTAA claimed"
        note = "Non-taxable, ≤ Rs. 5 lakh. Remitter files on portal. No CA required."
    elif "not chargeable" in f_taxable and f_amount > 5:
        part = "PART B"
        part_color = "#FFF2CC"
        part_text_color = "#7D6608"
        form146 = "✅ REQUIRED"
        form41 = "✅ Mandatory"
        note = "Non-taxable but > Rs. 5 lakh. AO certificate OR Form 146 needed."
    else:
        part = "PART C"
        part_color = "#FCE4D6"
        part_text_color = "#9C0006"
        form146 = "✅ REQUIRED — Upload BEFORE Form 145 Part C"
        form41 = "✅ MANDATORY under Rule 75 / Section 159(8) ITA 2025"
        note = "Chargeable remittance. Form 146 (CA Certificate) mandatory."

    col_r1, col_r2, col_r3, col_r4 = st.columns(4)
    with col_r1:
        st.markdown(
            f'<div style="background:{part_color};color:{part_text_color};'
            f'padding:1rem;border-radius:8px;text-align:center;">'
            f'<b style="font-size:1.4rem">{part}</b><br>'
            f'<small>Form 145</small></div>',
            unsafe_allow_html=True
        )
    with col_r2:
        st.markdown(
            f'<div style="background:#F0F0F0;padding:1rem;border-radius:8px;">'
            f'<b>Form 146</b><br>{form146}</div>',
            unsafe_allow_html=True
        )
    with col_r3:
        st.markdown(
            f'<div style="background:#F0F0F0;padding:1rem;border-radius:8px;">'
            f'<b>Form 41 (ITA 2025)</b><br>{form41}</div>',
            unsafe_allow_html=True
        )
    with col_r4:
        st.markdown(
            f'<div style="background:#F0F0F0;padding:1rem;border-radius:8px;">'
            f'<b>TRC Required</b><br>{"✅ Yes" if "Not Required" not in form41 else "❌ No"}</div>',
            unsafe_allow_html=True
        )

    st.info(f"📌 {note}")

    if st.button("🤖 Get Detailed AI Classification", key="classify_btn"):
        with st.spinner("Generating detailed classification..."):
                try:
                    from advisor import classify_form_145
                    result = classify_form_145(f_payment, f_amount, f_taxable, f_dtaa)
                    st.markdown(
                        f'<div class="output-box">{result}</div>',
                        unsafe_allow_html=True
                    )
                except Exception as e:
                    st.error(f"Error: {str(e)}")


# ════════════════════════════════════════════════════════════════════════════
# TAB 4 — NOTICE REPLY DRAFTER
# ════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("### 📨 IT Department Notice Reply Drafter")
    st.caption("Generate submission-ready formal replies citing treaty articles, "
               "Supreme Court judgments, and CBDT circulars.")

    col1, col2 = st.columns(2)
    with col1:
        n_country = st.selectbox(
            "Country of Foreign Entity",
            ["USA", "UK", "UAE", "Singapore", "Mauritius", "Germany",
             "Japan", "Canada", "Australia", "Netherlands", "France",
             "Switzerland", "Hong Kong", "Malaysia", "China"],
            key="n_country"
        )
        n_type = st.selectbox(
            "Notice Type",
            ["FTS / Royalty characterisation dispute",
             "PE allegation — Business Profits",
             "GAAR / Treaty Shopping challenge",
             "Short deduction / Non-deduction of TDS",
             "MFN clause dispute",
             "Beneficial ownership challenge",
             "Transfer Pricing adjustment"]
        )
    with col2:
        n_article = st.text_input(
            "Treaty Article in dispute",
            placeholder="e.g. Article 12 (FTS) vs Article 7 (Business Profits)"
        )
        n_section = st.text_input(
            "ITA 2025 Section",
            placeholder="e.g. Section 393"
        )

    n_facts = st.text_area(
        "Facts of the Case",
        placeholder="Describe: what payment was made, to whom, what TDS was deducted, "
                    "what is the department's objection, what documents were obtained...",
        height=120
    )

    if st.button("📝 Draft Notice Reply", type="primary", key="draft_notice"):
        if not n_facts.strip():
            st.warning("Please describe the facts of the case.")
        elif not os.getenv("ANTHROPIC_API_KEY"):
            st.warning("🔑 Please enter your access password in the sidebar to use this feature.")
        else:
            with st.spinner("Drafting formal reply (30-40 seconds)..."):
                try:
                    from advisor import generate_notice_reply
                    result = generate_notice_reply(n_type, n_country, n_facts, n_article)
                    st.markdown("#### Draft Notice Reply")
                    st.markdown(result)
                    st.download_button(
                        "📥 Download Reply as Text",
                        data=strip_markdown(result),
                        file_name=f"Notice_Reply_{n_country}_{n_type[:20]}.txt",
                        mime="text/plain"
                    )
                except Exception as e:
                    st.error(f"Error: {str(e)}")


# ════════════════════════════════════════════════════════════════════════════
# TAB 5 — TREATY SEARCH
# ════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown("### 📚 Treaty Text Search")
    st.caption("Search and view actual CBDT treaty text from the treaty library.")

    treaties_path = Path(__file__).parent / "treaties"

    if not treaties_path.exists():
        st.error("❌ Treaties folder not found")
        st.info("Add a 'treaties/' folder to your GitHub repository and commit your treaty PDFs into it.")
    else:
        pdfs = sorted([p for p in treaties_path.glob("*.pdf")
                       if "afghanistan" not in p.name.lower()])

        if not pdfs:
            st.warning("No PDF files found in the treaties/ folder in your repository.")
        else:
            col1, col2 = st.columns(2)
            with col1:
                selected_pdf = st.selectbox(
                    "Select Treaty PDF",
                    options=[p.name for p in pdfs]
                )
            with col2:
                search_topic = st.text_input(
                    "Search Topic",
                    placeholder="e.g. royalties, dividends, permanent establishment, FTS"
                )

            if st.button("🔍 Search Treaty", key="search_treaty"):
                if not os.getenv("ANTHROPIC_API_KEY"):
                    st.warning("🔑 Please enter your access password in the sidebar to use Treaty Search.")
                else:
                    selected_path = treaties_path / selected_pdf
                    with st.spinner("Reading PDF and finding relevant sections..."):
                        try:
                            from treaty_reader import (extract_text_from_pdf,
                                                        find_relevant_sections)
                            text = extract_text_from_pdf(selected_path, max_pages=80)

                            if search_topic:
                                relevant = find_relevant_sections(text, search_topic)
                                if relevant:
                                    st.success(f"✅ Found relevant sections for '{search_topic}'")
                                    st.markdown(f"#### Treaty Text — Results for '{search_topic}'")
                                    # Clean and display in scrollable text area
                                    clean_text = relevant.replace("---", "\n" + "─"*60 + "\n")
                                    st.text_area(
                                        label="Relevant Treaty Sections",
                                        value=clean_text,
                                        height=400,
                                        label_visibility="collapsed"
                                    )
                                    st.download_button(
                                        "📥 Download Treaty Extract",
                                        data=clean_text,
                                        file_name=f"Treaty_{selected_pdf[:20]}_{search_topic[:20]}.txt",
                                        mime="text/plain"
                                    )
                                else:
                                    st.info(f"No specific results for '{search_topic}'. Showing first 2000 characters.")
                                    st.text_area(
                                        label="Treaty Text",
                                        value=text[:2000],
                                        height=400,
                                        label_visibility="collapsed"
                                    )
                            else:
                                st.markdown("#### Treaty Text (first 3000 characters)")
                                st.text_area(
                                    label="Treaty Text",
                                    value=text[:3000],
                                    height=400,
                                    label_visibility="collapsed"
                                )

                        except Exception as e:
                            st.error(f"Error reading PDF: {str(e)}")

            # Show PDF info
            st.markdown("#### Available Treaties")
            pdf_info = []
            for p in pdfs:
                size_kb = p.stat().st_size // 1024
                pdf_info.append({
                    "File Name": p.name[:60],
                    "Size (KB)": size_kb,
                    "Type": "MLI Synthesised" if "synthes" in p.name.lower()
                            else "Comprehensive"
                })
            st.dataframe(pd.DataFrame(pdf_info), use_container_width=True, hide_index=True)




# ════════════════════════════════════════════════════════════════════════════
# TAB 6 — FORM 145 DRAFT GENERATOR
# ════════════════════════════════════════════════════════════════════════════
with tab6:
    st.markdown("### 📝 Form 145 Draft Generator")
    st.markdown("""
    <div class="ita-box">
    <b>ITA 2025:</b> Form 145 replaces Form 15CA (w.e.f. 1 April 2026) — Section 397(3)(d) |
    Rule 220 IT Rules 2026 | File on TRACES portal before remittance
    </div>
    """, unsafe_allow_html=True)
    st.caption("Generate a pre-filled Form 145 draft. CA to review and upload on TRACES portal.")

    col1, col2 = st.columns(2)
    with col1:
        f145_remitter_name = st.text_input("Remitter Name (Indian Entity)", placeholder="e.g. TechSoft Pvt Ltd")
        f145_remitter_pan = st.text_input("Remitter PAN", placeholder="e.g. AAACT1234A")
        f145_remitter_address = st.text_area("Remitter Address", height=80, placeholder="Full address with PIN")
        f145_country = st.selectbox("Country of Remittance", [
            "USA", "UK", "UAE", "Singapore", "Mauritius", "Germany",
            "Japan", "Canada", "Australia", "Netherlands", "France",
            "Switzerland", "Hong Kong", "Malaysia", "China", "New Zealand",
            "South Africa", "Sri Lanka", "Thailand", "Italy"
        ])
        f145_currency = st.selectbox("Currency", ["USD", "GBP", "AED", "EUR", "SGD", "JPY", "CAD", "AUD"])

    with col2:
        f145_payee_name = st.text_input("Payee Name (Foreign Entity)", placeholder="e.g. DataCorp LLC")
        f145_payee_address = st.text_area("Payee Address (Foreign)", height=80, placeholder="Full foreign address")
        f145_nature = st.selectbox("Nature of Remittance", [
            "Royalty / Software Licence",
            "Fees for Technical Services (FTS)",
            "Dividend",
            "Interest",
            "Capital Gains",
            "Salary / Employment Income",
            "Business Profits",
            "Other"
        ])
        f145_amount_foreign = st.number_input("Amount (Foreign Currency)", min_value=0.0, step=1000.0)
        f145_amount_inr = st.number_input("Amount (Rs. Lakhs)", min_value=0.0, step=0.5)
        f145_tds_rate = st.number_input("TDS Rate (%)", min_value=0.0, max_value=40.0, step=0.5, value=10.0)
        f145_part = st.selectbox("Form 145 Part", ["Part A", "Part B", "Part C", "Part D"])

    f145_dtaa = st.checkbox("DTAA Benefit Claimed", value=True)
    f145_trc = st.checkbox("TRC Obtained from Payee", value=True)
    f145_form41 = st.checkbox("Form 41 Obtained from Payee", value=True)
    f145_form146 = st.checkbox("Form 146 (CA Certificate) Obtained", value=True)
    f145_purpose = st.text_input("Purpose Code (RBI)", placeholder="e.g. P0802 for software royalty")
    f145_remarks = st.text_area("Additional Remarks", height=60)

    if st.button("📝 Generate Form 145 Draft", type="primary", key="gen_f145"):
        if not f145_remitter_name or not f145_payee_name:
            st.warning("Please fill Remitter Name and Payee Name.")
        else:
            tds_amount = (f145_amount_inr * f145_tds_rate / 100)
            net_remittance = f145_amount_inr - tds_amount

            draft = f"""
FORM 145 — DRAFT
[Under Section 397(3)(d) of Income Tax Act, 2025 read with Rule 220 of Income Tax Rules, 2026]
[Replaces erstwhile Form 15CA]

{'='*70}
FORM 145 — {f145_part.upper()}
{'='*70}

PART I — REMITTER DETAILS
Name of Remitter        : {f145_remitter_name}
PAN of Remitter         : {f145_remitter_pan or '[TO BE FILLED]'}
Address                 : {f145_remitter_address or '[TO BE FILLED]'}
Status                  : Company / Firm / Individual [select]
Residential Status      : Resident

PART II — PAYEE DETAILS
Name of Payee           : {f145_payee_name}
Address (Foreign)       : {f145_payee_address or '[TO BE FILLED]'}
Country of Residence    : {f145_country}
PAN / Tax ID            : [TO BE FILLED — Payee TIN]
Email                   : [TO BE FILLED]

PART III — REMITTANCE DETAILS
Nature of Remittance    : {f145_nature}
Currency                : {f145_currency}
Amount (Foreign Curr.)  : {f145_currency} {f145_amount_foreign:,.2f}
Amount (Indian Rs.)     : Rs. {f145_amount_inr:.2f} Lakhs
Purpose Code (RBI)      : {f145_purpose or '[TO BE FILLED]'}
Country of Remittance   : {f145_country}
Bank through which      : [TO BE FILLED — AD Bank Name and Branch]
  remittance is made
Date of Remittance      : [TO BE FILLED]

PART IV — TAX DEDUCTION DETAILS
Applicable Rate         : {f145_tds_rate}%
TDS Amount Deducted     : Rs. {tds_amount:.2f} Lakhs
Net Remittance Amount   : Rs. {net_remittance:.2f} Lakhs
TDS Challan No.         : [TO BE FILLED after TDS deposit]
BSR Code of Bank        : [TO BE FILLED]
Date of TDS Deposit     : [TO BE FILLED]

PART V — DTAA AND COMPLIANCE DETAILS
DTAA Benefit Claimed    : {'Yes' if f145_dtaa else 'No'}
Applicable DTAA         : India-{f145_country} DTAA
Applicable Article      : [TO BE FILLED — Article No.]
TRC Obtained            : {'Yes' if f145_trc else 'No'}
Form 41 Obtained        : {'Yes' if f145_form41 else 'No'}
Form 146 Obtained       : {'Yes' if f145_form146 else 'No — Obtain before filing'}
Form 146 Cert No.       : [TO BE FILLED — from CA]
Form 146 Date           : [TO BE FILLED]

PART VI — DECLARATION
I/We hereby declare that the information given above is true and correct
to the best of my/our knowledge and belief.

Name of Authorised Person : [TO BE FILLED]
Designation               : [TO BE FILLED]
Date                      : [TO BE FILLED]
Place                     : [TO BE FILLED]

{'='*70}
ADDITIONAL REMARKS: {f145_remarks or 'Nil'}
{'='*70}

IMPORTANT NOTES:
1. This is a DRAFT only. Review carefully before filing on TRACES portal.
2. Form 145 {f145_part} to be filed at: https://www.tdscpc.gov.in
3. Form 146 (CA Certificate) must be uploaded BEFORE Form 145 Part C/D.
4. Form 41 must be obtained from payee BEFORE remittance.
5. TDS to be deposited via Challan 281 within 7 days of deduction.
6. File Form 27Q quarterly return for TDS on non-resident payments.

ITA 2025 References:
- Section 397(3)(d) — Form 145 filing requirement
- Rule 220 IT Rules 2026 — Form 145 Parts A/B/C/D
- Section 393 — TDS on payments to non-residents
- Section 159(8) / Rule 75 — Form 41 mandatory

DISCLAIMER: This draft is for reference only. Actual Form 145 must be
filed on the TRACES portal (www.tdscpc.gov.in) by the authorised person.
Portal submission cannot be automated and requires DSC/OTP authentication.
"""
            st.markdown("#### Form 145 Draft")
            st.text_area("Draft Output", value=draft, height=500, label_visibility="collapsed")
            st.download_button(
                "📥 Download Form 145 Draft",
                data=draft,
                file_name=f"Form145_Draft_{f145_remitter_name[:15]}_{f145_country}.txt",
                mime="text/plain"
            )
            st.info("📌 Upload this on TRACES portal after review. Form 146 must be uploaded first.")


# ════════════════════════════════════════════════════════════════════════════
# TAB 7 — FORM 146 DRAFT GENERATOR
# ════════════════════════════════════════════════════════════════════════════
with tab7:
    st.markdown("### 🏛️ Form 146 Draft Generator")
    st.markdown("""
    <div class="ita-box">
    <b>ITA 2025:</b> Form 146 replaces Form 15CB (w.e.f. 1 April 2026) — Section 397(3)(d) |
    Must be certified by a Practising Chartered Accountant | Upload on TRACES before Form 145
    </div>
    """, unsafe_allow_html=True)
    st.caption("Generate Form 146 CA Certificate draft. CA to review, certify with DSC and upload on TRACES.")

    if not os.getenv("ANTHROPIC_API_KEY"):
        st.warning("🔑 Please enter your access password in the sidebar to use Form 146 Draft Generator.")
    else:
        col1, col2 = st.columns(2)
        with col1:
            f146_remitter = st.text_input("Remitter Name", placeholder="e.g. TechSoft Pvt Ltd", key="f146_rem")
            f146_remitter_pan = st.text_input("Remitter PAN", placeholder="e.g. AAACT1234A", key="f146_rpan")
            f146_payee = st.text_input("Payee Name (NR)", placeholder="e.g. DataCorp LLC", key="f146_pay")
            f146_country = st.selectbox("Country", [
                "USA", "UK", "UAE", "Singapore", "Mauritius", "Germany",
                "Japan", "Canada", "Australia", "Netherlands", "France",
                "Switzerland", "Hong Kong", "Malaysia", "China", "New Zealand"
            ], key="f146_cty")
            f146_nature = st.selectbox("Nature of Payment", [
                "Royalty / Software Licence",
                "Fees for Technical Services (FTS)",
                "Dividend", "Interest", "Capital Gains", "Business Profits"
            ], key="f146_nat")

        with col2:
            f146_amount = st.number_input("Amount (Rs. Lakhs)", min_value=0.0, step=0.5, key="f146_amt")
            f146_dtaa_article = st.text_input("Applicable DTAA Article", placeholder="e.g. Article 12", key="f146_art")
            f146_dtaa_rate = st.number_input("DTAA Rate (%)", min_value=0.0, max_value=40.0, step=0.5, key="f146_rate")
            f146_domestic_rate = st.number_input("Domestic Rate (%)", min_value=0.0, max_value=40.0, step=0.5, value=10.0, key="f146_dom")
            f146_applicable_rate = st.number_input("Applicable Rate (Lower of above) (%)", min_value=0.0, max_value=40.0, step=0.5, key="f146_app")
            f146_trc = st.selectbox("TRC Status", ["Obtained and Verified", "Not Obtained"], key="f146_trc")
            f146_form41 = st.selectbox("Form 41 Status", ["Obtained and Verified", "Not Obtained"], key="f146_f41")

        f146_ca_name = st.text_input("CA Name", placeholder="e.g. TAXAVK — Beespoke Tax Advisors", key="f146_ca")
        f146_ca_memno = st.text_input("CA Membership Number", placeholder="e.g. 078991", key="f146_mem")
        f146_ca_firm = st.text_input("CA Firm Name", placeholder="e.g. TAXAVK — Beespoke Tax Advisors", key="f146_firm")
        f146_remarks = st.text_area("CA Remarks / Qualifications", height=80,
            placeholder="Any qualifications or conditions...", key="f146_rem2")

        if st.button("🏛️ Generate Form 146 Draft", type="primary", key="gen_f146"):
            if not f146_remitter or not f146_payee or not f146_ca_name:
                st.warning("Please fill Remitter, Payee, and CA Name.")
            else:
                tds_amount = f146_amount * f146_applicable_rate / 100

                draft146 = f"""
FORM 146 — DRAFT
[Under Section 397(3)(d) of Income Tax Act, 2025 read with Rule 220 of Income Tax Rules, 2026]
[Replaces erstwhile Form 15CB]
[To be certified by a Practising Chartered Accountant]

{'='*70}
CERTIFICATE UNDER SECTION 397(3)(d) OF INCOME TAX ACT, 2025
FORM 146 — CA CERTIFICATE
{'='*70}

I, {f146_ca_name}, Chartered Accountant, Membership No. {f146_ca_memno},
{f'Partner/Proprietor of {f146_ca_firm},' if f146_ca_firm else ''}
having been appointed to certify the particulars relating to remittance
by {f146_remitter} (PAN: {f146_remitter_pan or '[PAN]'}) hereby certify as follows:

PART I — DETAILS OF REMITTER
Name                    : {f146_remitter}
PAN                     : {f146_remitter_pan or '[TO BE FILLED]'}
Status                  : [Company / Firm / Individual]
Address                 : [TO BE FILLED]

PART II — DETAILS OF PAYEE / BENEFICIARY
Name                    : {f146_payee}
Country of Residence    : {f146_country}
Tax Identification No.  : [TO BE FILLED — Payee TIN in {f146_country}]
Address                 : [TO BE FILLED]

PART III — DETAILS OF REMITTANCE
Nature of Remittance    : {f146_nature}
Amount of Remittance    : Rs. {f146_amount:.2f} Lakhs
Currency                : [TO BE FILLED]
Purpose Code (RBI)      : [TO BE FILLED]
Proposed Date           : [TO BE FILLED]

PART IV — DTAA ANALYSIS AND RATE CERTIFICATION

Applicable DTAA         : India-{f146_country} Double Taxation Avoidance Agreement
Applicable Article      : {f146_dtaa_article or '[TO BE FILLED]'}
DTAA Rate               : {f146_dtaa_rate}% (as per {f146_dtaa_article or 'applicable article'})
Domestic Rate           : {f146_domestic_rate}% (Section 393 read with Section 115A ITA 2025)
More Beneficial Rate    : {f146_applicable_rate}% (being lower of DTAA and Domestic rate)
                          [Under Section 159(2) ITA 2025]

TDS Amount Certifiable  : Rs. {tds_amount:.2f} Lakhs

PART V — DOCUMENTATION VERIFICATION

Tax Residency Certificate (TRC): {f146_trc}
  - Issued by              : Tax Authority of {f146_country}
  - Period covered         : [TO BE FILLED]
  - Reference No.          : [TO BE FILLED]

Form 41 (erstwhile Form 10F): {f146_form41}
  - Submitted by           : {f146_payee}
  - Under Rule 75, Section 159(8) ITA 2025
  - Contains               : Status, Nationality, TIN, Period, Address ✓

PART VI — BENEFICIAL OWNERSHIP VERIFICATION
I hereby certify that based on my examination of available information
and documents, {f146_payee} is the beneficial owner of the above income
and is not a conduit entity.

PART VII — GAAR / PPT ASSESSMENT
Based on my examination, the transaction appears to be:
□ Commercially motivated and not primarily tax-driven
□ Beneficial ownership is clear and not challenged
□ No conduit arrangement is evident
□ MLI PPT / GAAR risk: [LOW / MEDIUM / HIGH — CA to assess]

PART VIII — CA CERTIFICATION

I hereby certify that:
(a) The information furnished above is based on the books of account,
    documents and other records produced before me;
(b) The proposed remittance is in accordance with the provisions of the
    Income Tax Act, 2025 and Income Tax Rules, 2026;
(c) The rate of TDS deducted/to be deducted is correct as per the
    applicable provisions;
(d) Form 41 and Tax Residency Certificate have been duly obtained and
    verified;
(e) To the best of my knowledge and belief, no information material to
    this certificate has been suppressed.

{'CA REMARKS / QUALIFICATIONS:' if f146_remarks else ''}
{f146_remarks if f146_remarks else ''}

Signature of Chartered Accountant: _______________
Name                              : {f146_ca_name}
Membership Number                 : {f146_ca_memno}
Firm Name                         : {f146_ca_firm or '[FIRM NAME]'}
FRN                               : [TO BE FILLED]
Date                              : [TO BE FILLED]
Place                             : [TO BE FILLED]
UDIN                              : [TO BE FILLED — Generate on ICAI portal]

{'='*70}
IMPORTANT NOTES FOR CA:
1. This draft requires your professional review before certification.
2. Generate UDIN on ICAI portal (www.udin.icai.org) before signing.
3. Upload on TRACES portal BEFORE Form 145 is filed.
4. This certificate is valid only with your DSC/OTP authentication.
5. Portal: https://www.tdscpc.gov.in

ITA 2025 References:
- Section 397(3)(d) — Form 146 certification requirement
- Rule 220 IT Rules 2026 — CA Certificate requirement
- Section 159(2) — Beneficial rate selection
- Section 159(8) / Rule 75 — Form 41 verification

DISCLAIMER: This is a DRAFT for reference. The certifying CA is solely
responsible for the accuracy of this certificate. Actual filing on
TRACES portal requires DSC authentication and cannot be automated.
{'='*70}
"""
                st.markdown("#### Form 146 Draft")
                st.text_area("Draft Output", value=draft146, height=500, label_visibility="collapsed")
                st.download_button(
                    "📥 Download Form 146 Draft",
                    data=draft146,
                    file_name=f"Form146_Draft_{f146_remitter[:15]}_{f146_country}.txt",
                    mime="text/plain"
                )
                st.warning("⚠️ CA must review, generate UDIN, sign with DSC and upload on TRACES portal.")


# ════════════════════════════════════════════════════════════════════════════
# TAB 8 — FORM 41 TEMPLATE GENERATOR
# ════════════════════════════════════════════════════════════════════════════
with tab8:
    st.markdown("### 📋 Form 41 Template Generator")
    st.markdown("""
    <div class="ita-box">
    <b>ITA 2025:</b> Form 41 replaces Form 10F (w.e.f. 1 April 2026) — Rule 75, Section 159(8) |
    MANDATORY for ALL DTAA benefit claims | To be furnished by Non-Resident payee
    </div>
    """, unsafe_allow_html=True)
    st.caption("Generate Form 41 data collection template to send to your non-resident payee.")

    col1, col2 = st.columns(2)
    with col1:
        f41_payee_name = st.text_input("Payee Name (NR Entity)", placeholder="e.g. DataCorp LLC", key="f41_name")
        f41_country = st.selectbox("Country of Residence", [
            "USA", "UK", "UAE", "Singapore", "Mauritius", "Germany",
            "Japan", "Canada", "Australia", "Netherlands", "France",
            "Switzerland", "Hong Kong", "Malaysia", "China", "New Zealand"
        ], key="f41_cty")
        f41_status = st.selectbox("Status of Payee", [
            "Company", "Firm", "Individual", "Trust", "LLP", "LLC", "Other"
        ], key="f41_status")
        f41_nature = st.selectbox("Nature of Income", [
            "Royalty / Software Licence",
            "Fees for Technical Services",
            "Dividend", "Interest", "Capital Gains", "Business Profits"
        ], key="f41_nat")

    with col2:
        f41_dtaa_article = st.text_input("DTAA Article being claimed",
            placeholder="e.g. Article 12 — Royalties", key="f41_art")
        f41_fy = st.text_input("Financial Year", value="2025-26", key="f41_fy")
        f41_remitter = st.text_input("Indian Remitter Name", placeholder="e.g. TechSoft Pvt Ltd", key="f41_rem")
        f41_ca_name = st.text_input("CA Name (for letter)", placeholder="e.g. TAXAVK — Beespoke Tax Advisors", key="f41_ca")

    if st.button("📋 Generate Form 41 Template", type="primary", key="gen_f41"):
        if not f41_payee_name or not f41_remitter:
            st.warning("Please fill Payee Name and Remitter Name.")
        else:
            template41 = f"""
FORM 41 — DATA COLLECTION TEMPLATE
[Under Rule 75 read with Section 159(8) of Income Tax Act, 2025]
[Replaces erstwhile Form 10F]
[To be completed by Non-Resident Payee and returned to Indian Remitter]

{'='*70}
REQUEST FOR FORM 41 PARTICULARS
{'='*70}

Date: [TO BE FILLED by {f41_payee_name}]

To,
The Authorised Signatory
{f41_payee_name}
{f41_country}

Sub: Request for Form 41 Particulars under Section 159(8) of ITA 2025

Dear Sir/Madam,

We, {f41_remitter}, are required to deduct TDS on the payment to be made
to you under Section 393 of the Income Tax Act, 2025.

To avail the benefit of India-{f41_country} DTAA under {f41_dtaa_article},
we are required to obtain the following particulars from you in Form 41
as mandated by Rule 75 of Income Tax Rules, 2026.

Please furnish the following information:

{'='*70}
FORM 41 — PARTICULARS TO BE FURNISHED BY {f41_payee_name.upper()}
{'='*70}

MANDATORY FIELDS (Rule 75, Section 159(8) ITA 2025):

1. STATUS OF THE PERSON
   Status (tick): □ Company  □ Firm  □ Individual  □ Trust  □ LLC  □ LLP  □ Other
   Suggested: {f41_status}
   Your Response: _______________________________________________

2. NATIONALITY / COUNTRY OF INCORPORATION
   Country: _______________________________________________
   (Suggested: {f41_country})

3. TAX IDENTIFICATION NUMBER IN COUNTRY OF RESIDENCE
   TIN / EIN / UTR / UEN (as applicable): _______________________________________________
   Name of Issuing Authority: _______________________________________________

4. PERIOD FOR WHICH RESIDENTIAL STATUS IS CLAIMED
   From Date: _______________ To Date: _______________
   Financial Year: {f41_fy}
   Confirm residence in {f41_country} for above period: □ Yes  □ No

5. ADDRESS IN COUNTRY OF RESIDENCE
   Registered/Official Address:
   _______________________________________________
   _______________________________________________
   _______________________________________________
   City/State/ZIP: _______________________________________________
   Country: {f41_country}

6. DTAA BENEFIT CLAIMED
   Treaty: India-{f41_country} DTAA
   Article being claimed: {f41_dtaa_article or '[TO BE FILLED]'}
   Nature of Income: {f41_nature}

7. BENEFICIAL OWNERSHIP DECLARATION
   I/We hereby declare that:
   (a) We are the beneficial owner of the income described above
   (b) We are NOT a conduit or pass-through entity
   (c) The income will not be passed on to a resident of a third country
       to obtain treaty benefits not otherwise available

   Confirmation: □ Yes, we confirm the above declarations

8. PERMANENT ESTABLISHMENT (PE) DECLARATION
   Do you have a PE in India? □ Yes  □ No
   If yes, income attributable to PE: _______________________________________________

9. TAX RESIDENCY CERTIFICATE (TRC)
   TRC Enclosed: □ Yes  □ No — Will provide by: _______________
   TRC issued by: _______________________________________________
   TRC Reference Number: _______________________________________________
   TRC Valid for period: _______________________________________________

{'='*70}
DECLARATION BY AUTHORISED SIGNATORY OF {f41_payee_name.upper()}
{'='*70}

I, _________________________, being duly authorised, hereby declare that:

(a) The information furnished above is true and correct;
(b) The entity is a tax resident of {f41_country} for the period stated;
(c) The Tax Identification Number stated above is correct;
(d) We are eligible to claim benefits under India-{f41_country} DTAA;
(e) We will immediately inform {f41_remitter} of any change in residential
    status or any other information affecting the above declaration.

Name of Authorised Person  : _______________________________________________
Designation                : _______________________________________________
Date                       : _______________________________________________
Place                      : _______________________________________________
Signature                  : _______________________________________________
Official Stamp             : [AFFIX COMPANY STAMP]

{'='*70}
IMPORTANT NOTES FOR {f41_payee_name.upper()}:
1. This form is MANDATORY under Section 159(8) of ITA 2025.
2. Without this form, {f41_remitter} CANNOT avail DTAA benefit and must
   deduct TDS at the higher domestic rate of 20-40%.
3. Enclose a copy of your Tax Residency Certificate (TRC) with this form.
4. Return the signed form along with TRC to {f41_remitter} / {f41_ca_name or 'the CA'}.
5. This information will be used for Form 146 CA Certificate preparation.

FOR QUERIES CONTACT:
{f41_ca_name or '[CA NAME]'}
Chartered Accountant
[Contact details]

{'='*70}
LEGAL REFERENCE:
Rule 75, Income Tax Rules, 2026 (Form 41 requirements)
Section 159(8), Income Tax Act, 2025 (mandatory for DTAA benefit)
Replaces erstwhile Form 10F under Rule 21AB of Income Tax Rules, 1962

DISCLAIMER: This template is for guidance only. The non-resident entity
is responsible for accuracy of declarations made in Form 41.
{'='*70}
"""
            st.markdown("#### Form 41 Template")
            st.text_area("Template Output", value=template41, height=500, label_visibility="collapsed")
            st.download_button(
                "📥 Download Form 41 Template",
                data=template41,
                file_name=f"Form41_Template_{f41_payee_name[:15]}_{f41_country}.txt",
                mime="text/plain"
            )
            st.success("✅ Send this to your non-resident payee for completion. Collect signed copy before remittance.")
            st.info("📌 Form 41 must be signed by authorised signatory of the foreign entity and returned along with TRC.")


# ── FOOTER ────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#7FA394; font-size:0.8rem; font-family:'Share Tech Mono', monospace;">
🤖 DTAA ADVISOR — TAXAVK — BEESPOKE TAX ADVISORS &nbsp;|&nbsp;
AICA Level 2 Capstone 2026 &nbsp;|&nbsp;
Built under Income Tax Act, 2025 | Income Tax Rules, 2026 &nbsp;|&nbsp;
Form 145 | Form 146 | Form 41 | Section 393<br>
<i>This tool is for professional guidance only. Verify with actual treaty text before filing.</i>
</div>
""", unsafe_allow_html=True)
