import streamlit as st
from datetime import date

# --- PAGINA CONFIGURATIE ---
st.set_page_config(
    page_title="Gutsy Live Sales Tracker",
    page_icon="gutsy_logo.png",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- CUSTOM CSS VOOR MOBILE-FIRST & GUTSY STIJL ---
st.markdown(
    """
    <style>
    /* Verberg standaard Streamlit menu/footer voor strakke app-look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .block-container {
        padding-top: 1.2rem !important;
        padding-bottom: 2rem !important;
        max-width: 520px !important;
    }

    /* Zorg dat knoppen-rijen op smartphone naast elkaar blijven staan */
    @media (max-width: 640px) {
        [data-testid="stHorizontalBlock"] {
            flex-wrap: nowrap !important;
            gap: 0.45rem !important;
        }
        [data-testid="stColumn"] {
            min-width: 0 !important;
            flex: 1 1 0% !important;
        }
    }

    /* Grote, duimvriendelijke knoppen */
    div.stButton > button {
        width: 100%;
        min-height: 3.1rem;
        border-radius: 12px;
        font-weight: 700;
        font-size: 1rem;
        border: 1px solid #d1d5db;
        transition: all 0.15s ease;
    }
    div.stButton > button:active {
        transform: scale(0.97);
    }

    /* Hero Scorebord Kaart */
    .gutsy-card {
        background: linear-gradient(145deg, #143628 0%, #1e4d38 100%);
        color: #ffffff;
        padding: 1.35rem;
        border-radius: 18px;
        box-shadow: 0 10px 25px rgba(20, 54, 40, 0.22);
        margin-bottom: 1rem;
    }
    .gutsy-card.target-reached {
        background: linear-gradient(145deg, #0f5132 0%, #198754 100%);
        box-shadow: 0 10px 28px rgba(25, 135, 84, 0.32);
    }
    .badge-pending {
        display: inline-block;
        background: rgba(255, 255, 255, 0.15);
        color: #fde68a;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 0.6rem;
    }
    .badge-success {
        display: inline-block;
        background: #dcfce7;
        color: #14532d;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        margin-bottom: 0.6rem;
    }
    .hero-grid {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        margin-top: 0.4rem;
        margin-bottom: 0.9rem;
    }
    .hero-label {
        font-size: 0.8rem;
        opacity: 0.85;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .hero-payout {
        font-size: 2.35rem;
        font-weight: 800;
        line-height: 1.1;
    }
    .hero-weight {
        text-align: right;
    }
    .hero-weight-val {
        font-size: 1.55rem;
        font-weight: 800;
        color: #a7f3d0;
    }
    .progress-bg {
        background: rgba(255, 255, 255, 0.2);
        border-radius: 999px;
        height: 12px;
        width: 100%;
        overflow: hidden;
        margin: 0.5rem 0;
    }
    .progress-fill {
        background: #4ade80;
        height: 100%;
        border-radius: 999px;
        transition: width 0.3s ease;
    }
    .progress-meta {
        display: flex;
        justify-content: space-between;
        font-size: 0.82rem;
        opacity: 0.92;
    }

    /* Detail tegels */
    .stat-box {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 0.7rem 0.5rem;
        text-align: center;
        margin-bottom: 0.8rem;
    }
    .stat-val {
        font-size: 1.15rem;
        font-weight: 800;
        color: #0f172a;
    }
    .stat-lbl {
        font-size: 0.72rem;
        color: #64748b;
        margin-top: 0.15rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- HULPFUNCTIES ---
def fmt_nl(value: float, decimals: int = 2) -> str:
    """Formatteert getallen op zijn Belgisch/Nederlands met een komma."""
    formatted = f"{value:.{decimals}f}"
    if decimals > 0:
        formatted = formatted.rstrip("0").rstrip(".") if decimals == 1 else formatted
    return formatted.replace(".", ",")

# --- INITIALISEER SESSION STATE (GEHEUGEN PER GEBRUIKER) ---
if "food_kg" not in st.session_state:
    st.session_state.food_kg = 0.0
if "supplements" not in st.session_state:
    st.session_state.supplements = 0
if "confirm_reset" not in st.session_state:
    st.session_state.confirm_reset = False

# --- BEREKENINGEN ---
TARGET_KG = 26.0
food_kg = round(st.session_state.food_kg, 2)
supplements = st.session_state.supplements

supp_comm_kg = round(supplements * 2.5, 2)
total_comm_kg = round(food_kg + supp_comm_kg, 2)
accrued_eur = total_comm_kg * 1.0
target_reached = total_comm_kg >= TARGET_KG
payable_eur = accrued_eur if target_reached else 0.0
remaining_kg = max(0.0, round(TARGET_KG - total_comm_kg, 2))
pct_achieved = (total_comm_kg / TARGET_KG) * 100
bar_width = min(100.0, pct_achieved)

# --- HEADER & HERO SCOREBORD ---
st.markdown("### 🐕 Gutsy Live Sales Tracker")

card_class = "gutsy-card target-reached" if target_reached else "gutsy-card"
badge_html = (
    '<div class="badge-success">✅ Target behaald! Uitbetaling actief</div>'
    if target_reached
    else f'<div class="badge-pending">⏳ Nog {fmt_nl(remaining_kg, 1)} kg tot uitbetaling</div>'
)
status_right = (
    f"+{fmt_nl(total_comm_kg - TARGET_KG, 1)} kg extra"
    if target_reached
    else f"Nog {fmt_nl(remaining_kg, 1)} kg nodig"
)

st.markdown(
    f"""
    <div class="{card_class}">
        {badge_html}
        <div class="hero-grid">
            <div>
                <div class="hero-label">Uitbetaalbare commissie</div>
                <div class="hero-payout">€{fmt_nl(payable_eur, 2)}</div>
                <div style="font-size: 0.82rem; opacity: 0.85; margin-top: 0.2rem;">
                    Opgebouwd: <strong>€{fmt_nl(accrued_eur, 2)}</strong>
                </div>
            </div>
            <div class="hero-weight">
                <div class="hero-label">Totaal commissie</div>
                <div class="hero-weight-val">{fmt_nl(total_comm_kg, 1)} kg</div>
                <div style="font-size: 0.78rem; opacity: 0.8;">Target: 26 kg</div>
            </div>
        </div>
        <div class="progress-bg">
            <div class="progress-fill" style="width: {bar_width:.1f}%;"></div>
        </div>
        <div class="progress-meta">
            <span><strong>{fmt_nl(pct_achieved, 0)}%</strong> van target</span>
            <span>{status_right}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- DETAIL TELLERS ---
d1, d2, d3 = st.columns(3)
with d1:
    st.markdown(
        f'<div class="stat-box"><div class="stat-val">{fmt_nl(food_kg, 1)} kg</div><div class="stat-lbl">Voeding verkocht</div></div>',
        unsafe_allow_html=True,
    )
with d2:
    st.markdown(
        f'<div class="stat-box"><div class="stat-val">{supplements} st.</div><div class="stat-lbl">Supplementen</div></div>',
        unsafe_allow_html=True,
    )
with d3:
    st.markdown(
        f'<div class="stat-box"><div class="stat-val">{fmt_nl(supp_comm_kg, 1)} kg</div><div class="stat-lbl">Suppl. gewicht</div></div>',
        unsafe_allow_html=True,
    )

# --- KNOPPEN: HONDENVOEDING ---
st.markdown("**🥩 Hondenvoeding (€1 / kg)**")

r1_c1, r1_c2, r1_c3 = st.columns(3)
if r1_c1.button("+1 kg", key="f1"):
    st.session_state.food_kg += 1.0
    st.rerun()
if r1_c2.button("+2 kg", key="f2"):
    st.session_state.food_kg += 2.0
    st.rerun()
if r1_c3.button("+2,5 kg", key="f25"):
    st.session_state.food_kg += 2.5
    st.rerun()

r2_c1, r2_c2, r2_c3 = st.columns(3)
if r2_c1.button("+4 kg", key="f4"):
    st.session_state.food_kg += 4.0
    st.rerun()
if r2_c2.button("+6 kg", key="f6"):
    st.session_state.food_kg += 6.0
    st.rerun()
if r2_c3.button("+10 kg", key="f10"):
    st.session_state.food_kg += 10.0
    st.rerun()

r3_c1, r3_c2 = st.columns(2)
if r3_c1.button("−1 kg", key="f_min1"):
    st.session_state.food_kg = max(0.0, st.session_state.food_kg - 1.0)
    st.rerun()
if r3_c2.button("Reset voeding", key="f_reset"):
    st.session_state.food_kg = 0.0
    st.rerun()

st.markdown("---")

# --- KNOPPEN: SUPPLEMENTEN ---
st.markdown("**💊 Supplementen (2,5 kg / €2,50 per stuk)**")

s1, s2, s3 = st.columns(3)
if s1.button("+1 suppl.", key="s_plus", type="primary"):
    st.session_state.supplements += 1
    st.rerun()
if s2.button("−1 suppl.", key="s_min"):
    st.session_state.supplements = max(0, st.session_state.supplements - 1)
    st.rerun()
if s3.button("Reset suppl.", key="s_reset"):
    st.session_state.supplements = 0
    st.rerun()

st.markdown("---")

# --- SHIFT SAMENVATTING (HANDIG VOOR COLLEGA'S & MANAGERS) ---
with st.expander("📋 Shift samenvatting kopiëren (voor WhatsApp / Manager)"):
    col_n, col_w = st.columns(2)
    promotor_naam = col_n.text_input("Jouw naam", placeholder="bv. Dean")
    winkel_naam = col_w.text_input("Winkel", placeholder="bv. Zowizoo Kontich")
    vandaag = date.today().strftime("%d/%m/%Y")

    samenvatting = (
        f"🐕 Gutsy Shift Overzicht ({vandaag})\n"
        f"Promotor: {promotor_naam or '-'}\n"
        f"Winkel: {winkel_naam or '-'}\n"
        f"• Voeding: {fmt_nl(food_kg, 1)} kg\n"
        f"• Supplementen: {supplements} stuks ({fmt_nl(supp_comm_kg, 1)} kg)\n"
        f"• Totaal commissiegewicht: {fmt_nl(total_comm_kg, 1)} kg\n"
        f"• Uitbetaalbare commissie: €{fmt_nl(payable_eur, 2)}"
    )
    st.code(samenvatting, language=None)

# --- VOLLEDIGE RESET MET BEVEILIGING ---
if not st.session_state.confirm_reset:
    if st.button("🗑️ Reset volledige shift", key="reset_all_ask"):
        st.session_state.confirm_reset = True
        st.rerun()
else:
    st.warning("Weet je zeker dat je de volledige shift wilt wissen?")
    c_yes, c_no = st.columns(2)
    if c_yes.button("✅ Ja, wis alles", key="reset_yes", type="primary"):
        st.session_state.food_kg = 0.0
        st.session_state.supplements = 0
        st.session_state.confirm_reset = False
        st.rerun()
    if c_no.button("❌ Annuleren", key="reset_no"):
        st.session_state.confirm_reset = False
        st.rerun()
