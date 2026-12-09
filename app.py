import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    create_database,
    update_database,
    update_demo_patient_details,
    save_patient,
    get_all_patients,
    get_patients_for_asha,
    add_demo_patients,
    remove_duplicate_demo_data,
    create_villages_table,
    add_demo_villages,
    create_asha_workers_table,
    add_demo_asha_workers,
    verify_asha_login,
    update_doctor_care,
    delete_patient
)

from risk_engine import assess_pcos_risk, assess_anemia
import base64
from pathlib import Path
# ============================================================
# 🌸 VISUAL DESIGN
# ============================================================

def get_base64_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()


background_path = Path(__file__).parent / "assets" / "background.png"

background_base64 = get_base64_image(background_path)

st.markdown(
    f"""
    <style>

    /* ================================
       🌸 MAIN BACKGROUND
       ================================ */

    [data-testid="stAppViewContainer"] {{
        background-image:
            linear-gradient(
                rgba(255, 240, 244, 0.70),
                rgba(255, 240, 244, 0.70)
            ),
            url("data:image/png;base64,{background_base64}");

        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}


    /* ================================
       🌸 MAIN CONTENT
       ================================ */

    .main .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }}


    /* ================================
       🌸 SIDEBAR
       ================================ */

    section[data-testid="stSidebar"] {{
        background: rgba(255, 235, 241, 0.95);
        border-right: 1px solid rgba(180, 50, 80, 0.12);
    }}

    section[data-testid="stSidebar"] > div {{
        padding-top: 1.5rem;
    }}

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label {{
        color: #6f1728 !important;
        font-weight: 600;
    }}


    /* ================================
       🌸 SIDEBAR NAVIGATION
       ================================ */

    section[data-testid="stSidebar"] div[role="radiogroup"] {{
        gap: 5px;
    }}

    section[data-testid="stSidebar"] div[role="radiogroup"] label {{
        border-radius: 12px;
        padding: 10px 14px;
        margin: 3px 0;
        background: transparent;
        transition: all 0.2s ease;
    }}

    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{
        background: rgba(239, 92, 118, 0.12);
    }}

       /* =========================================
       SIDEBAR NAVIGATION
       ========================================= */

    section[data-testid="stSidebar"] div[role="radiogroup"] label {{
        display: flex !important;
        align-items: center !important;
        width: 100% !important;
        border-radius: 12px !important;
        padding: 11px 14px !important;
        margin: 4px 0 !important;
        background: transparent !important;
        color: #75172b !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
    }}

    /* Remove the radio circle */

    section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {{
        display: none !important;
    }}

/* Hover */

    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{
        background: rgba(239, 92, 118, 0.12) !important;
    }}

/* Selected item */

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {{
    background: linear-gradient(
        90deg,
        #ffd0da,
        #ffe8ed
    ) !important;

    color: #a51c35 !important;

    font-weight: 800 !important;

    box-shadow: 0 4px 12px rgba(160, 40, 70, 0.10) !important;
}}

/* Selected text */

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {{
    color: #a51c35 !important;
    font-weight: 800 !important;
}}


    /* ================================
       🌸 HEADINGS
       ================================ */

    h1, h2, h3 {{
        color: #75172b !important;
    }}


    /* ================================
       🌸 SECTION TITLES
       ================================ */

    .section-title {{
        color: #7a172b;
        font-size: 30px;
        font-weight: 800;
        margin-bottom: 8px;
    }}


    /* ================================
       🌸 METRIC CARDS
       ================================ */

    div[data-testid="stMetric"] {{
        background: rgba(255, 248, 250, 0.90);
        border: 1px solid rgba(214, 75, 100, 0.12);
        padding: 18px;
        border-radius: 18px;
        box-shadow: 0 6px 18px rgba(130, 30, 55, 0.08);
    }}

    div[data-testid="stMetricLabel"] {{
        color: #7b5360 !important;
    }}

    div[data-testid="stMetricValue"] {{
        color: #861c32 !important;
        font-weight: 800;
    }}


    /* ================================
       🌸 BUTTONS
       ================================ */

    .stButton > button {{
        border-radius: 12px;
        border: none;
        background: linear-gradient(
            90deg,
            #e84c67,
            #c92d4d
        );
        color: white;
        font-weight: 700;
        padding: 0.65rem 1.2rem;
        box-shadow: 0 4px 12px rgba(180, 40, 65, 0.18);
    }}

    .stButton > button:hover {{
        background: linear-gradient(
            90deg,
            #d93d59,
            #b92342
        );
        color: white;
    }}


    /* ================================
       🌸 INPUTS
       ================================ */

    input,
    textarea,
    [data-baseweb="select"] > div {{
        border-radius: 10px !important;
    }}


    /* ================================
       🌸 TABLES
       ================================ */

    [data-testid="stDataFrame"] {{
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 5px 18px rgba(120, 30, 50, 0.07);
    }}

    </style>
    """,
    unsafe_allow_html=True
)
# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Menstrual Health Analytics",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# DATABASE INITIALIZATION
# =========================================================

create_database()
update_database()

create_villages_table()
add_demo_villages()

create_asha_workers_table()
add_demo_asha_workers()

#add_demo_patients()
update_demo_patient_details()


# =========================================================
# ASHA LOGIN
# =========================================================

if "asha_logged_in" not in st.session_state:
    st.session_state.asha_logged_in = False

if "asha_id" not in st.session_state:
    st.session_state.asha_id = None

if "asha_name" not in st.session_state:
    st.session_state.asha_name = None

if "asha_username" not in st.session_state:
    st.session_state.asha_username = None

if "village_id" not in st.session_state:
    st.session_state.village_id = None


if not st.session_state.asha_logged_in:

    st.markdown(
        """
        <div style="text-align:center; padding-top:80px;">
            <h1>🌸 Menstrual Health Analytics</h1>
            <p style="font-size:18px; color:#777;">
                Offline-first community health platform
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.subheader("🔐 ASHA Worker Login")

        username = st.text_input(
            "Username",
            placeholder="Enter your username"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password"
        )

        if st.button(
            "🔐 Login",
            use_container_width=True
        ):

            worker = verify_asha_login(
                username.strip(),
                password
            )

            if worker:

                st.session_state.asha_logged_in = True
                st.session_state.asha_id = worker[0]
                st.session_state.asha_name = worker[1]
                st.session_state.asha_username = worker[2]
                st.session_state.village_id = worker[3]

                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )

    st.info(
        "🔒 Only registered ASHA workers can access patient information."
    )

    st.stop()

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Menstrual Health Analytics",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# ASHA WORKER LOGIN
# --------------------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "asha_id" not in st.session_state:
    st.session_state.asha_id = None

if "asha_name" not in st.session_state:
    st.session_state.asha_name = None

if "asha_username" not in st.session_state:
    st.session_state.asha_username = None

if "asha_village" not in st.session_state:
    st.session_state.asha_village = None


if not st.session_state.logged_in:

    st.markdown(
        """
        <div style="text-align:center; padding-top:80px;">
            <h1>🌸 Menstrual Health Analytics</h1>
            <p style="font-size:18px; color:#777;">
                Offline-first community health platform
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.subheader("🔐 ASHA Worker Login")

        username = st.text_input(
            "Username",
            placeholder="Enter your username"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password"
        )

        if st.button(
            "🔐 Login",
            use_container_width=True
        ):

            worker = verify_asha_login(
                username.strip(),
                password
            )

            if worker:

                st.session_state.logged_in = True
                st.session_state.asha_id = worker[0]
                st.session_state.asha_name = worker[1]
                st.session_state.asha_username = worker[2]
                st.session_state.asha_village = worker[3]

                st.success(
                    f"Welcome, {worker[1]}! "
                    f"You are assigned to {worker[3]}."
                )

                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )

    st.info(
        "🔒 Only registered ASHA workers can access patient information."
    )

    st.stop()

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.main {
    background-color: #fafafa;
}

.block-container {
    padding-top: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

[data-testid="stSidebar"] {
    background-color: #f7f3f8;
}

[data-testid="stSidebar"] h1 {
    color: #7b3f8c;
}

h1, h2, h3 {
    color: #54245f;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #eadbea;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.05);
}

.section-title {
    font-size: 28px;
    font-weight: 700;
    color: #54245f;
}

.subtitle {
    color: #777777;
    font-size: 16px;
}

.info-box {
    background-color: #f5eef7;
    padding: 15px;
    border-radius: 12px;
    border-left: 5px solid #8e5aa5;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        "## 🌸 Menstrual Health"
    )

    st.caption("ASHA Care Portal")
    st.divider()

    st.markdown("### 👩‍⚕️ ASHA Worker")
    st.write(f"**Name:** {st.session_state.asha_name}")
    st.write(f"**ASHA ID:** {st.session_state.asha_id}")
    village_names = {
        "V001": "Guindy",
        "V002": "Ramapuram",
        "V003": "Velachery",
        "V004": "Anna Nagar",
        "V005": "Adyar",
        "V006": "Mylapore"
    }
    st.write(
        f"**Area:** {village_names.get(st.session_state.village_id, st.session_state.village_id)}"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "👩 Patient Records",
            "📊 Analytics",
            "📅 Follow-ups",
            "👨‍⚕️ Doctor Care",
            "📥 Download Data",
            "ℹ️ About"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("🔒 Offline-first healthcare prototype")

    st.caption("Designed for ASHA worker screening and follow-up")


# =========================================================
# LOAD DATA
# =========================================================

records = get_patients_for_asha(
    st.session_state.asha_id,
    st.session_state.village_id
)

columns = [
    "ID",
    "Patient ID",
    "Age",
    "Village",
    "Village ID",
    "ASHA ID",
    "Pregnant",
    "Cycle Regular",
    "Cycle Length",
    "Skipped Periods",
    "Heavy Bleeding",
    "Excess Hair",
    "Acne",
    "Hair Thinning",
    "Acanthosis",
    "Hb",
    "Fatigue",
    "Dizziness",
    "Breathlessness",
    "Aadhaar",
    "Follow-up Date",
    "Follow-up Status",
    "ASHA Notes",
    "Doctor Visit Date",
    "Doctor Report",
    "Medicines",
    "Medicine Instructions",
    "Next Doctor Follow-up",
    "Doctor Notes",
    "ASHA Worker"
]

if records:
    df = pd.DataFrame(records, columns=columns)

    df["Hb"] = pd.to_numeric(df["Hb"], errors="coerce")
else:
    df = pd.DataFrame(columns=columns)


# =========================================================
# CALCULATE HEALTH ANALYTICS
# =========================================================

pcos_results = []
anemia_results = []
priority_data = []

for record in records:

    patient_data = {
        "patient_id": record[1],
        "age": record[2],
        "village": record[3],
        "pregnant": record[4],
        "cycle_regular": record[5],
        "cycle_length": record[6],
        "skipped_periods": record[7],
        "heavy_bleeding": record[8],
        "excess_hair": record[9],
        "acne": record[10],
        "hair_thinning": record[11],
        "acanthosis": record[12],
        "hemoglobin": record[13],
        "fatigue": record[14],
        "dizziness": record[15],
        "breathlessness": record[16]
    }

    pcos_result = assess_pcos_risk(patient_data)
    anemia_result = assess_anemia(patient_data)

    pcos_results.append(pcos_result["risk"])
    anemia_results.append(anemia_result["status"])

    hb = record[13]

    if hb < 8 or pcos_result["risk"] == "Higher pattern risk":
        priority = "High"

    elif hb < 12 or pcos_result["risk"] == "Moderate pattern risk":
        priority = "Medium"

    else:
        priority = "Routine"

    priority_data.append({
        "Patient ID": record[1],
        "Village": record[3],
        "PCOS Pattern": pcos_result["risk"],
        "Hb (g/dL)": hb,
        "Follow-up Priority": priority
    })


# =========================================================
# SUMMARY VALUES
# =========================================================

total_patients = len(records)

higher_pcos = pcos_results.count("Higher pattern risk")

anemia_cases = sum(
    1 for record in records
    if record[13] < 12 and record[4] != "Yes"
)

high_priority = sum(
    1 for patient in priority_data
    if patient["Follow-up Priority"] == "High"
)

pending_count = len(
    df[
        df["Follow-up Status"].astype(str).str.lower() == "pending"
    ]
) if records else 0


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="section-title">🌸 Menstrual Health Data Gap Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Offline-first community health screening and follow-up system</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.info(
        "👩‍⚕️ Designed to help ASHA workers collect patient information, "
        "identify cases requiring follow-up, and maintain community health records."
    )

    # -------------------------
    # SUMMARY CARDS
    # -------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "👩 Total Patients",
        total_patients
    )

    col2.metric(
        "🌸 Higher Pattern Risk",
        higher_pcos
    )

    col3.metric(
        "🩸 Anaemia Cases",
        anemia_cases
    )

    col4.metric(
        "🚨 High Priority",
        high_priority
    )

    st.divider()

    if records:

        col1, col2 = st.columns(2)

        with col1:

            pcos_counts = pd.Series(
                pcos_results
            ).value_counts()
            fig = px.bar(
                x=pcos_counts.index,
                y=pcos_counts.values,
                title="🌸 PCOS Pattern Risk Distribution",
                labels={
                    "x": "Risk Level",
                    "y": "Patients"
                },
                color=pcos_counts.values,
                color_continuous_scale=[
                    [0, "#ffd6e0"],
                    [0.5, "#ff8fa3"],
                    [1, "#c1121f"]
            ]
            )

            fig.update_coloraxes(showscale=False)


            fig.update_layout(
                height=400,
                showlegend=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            village_counts = df["Village"].value_counts()
            fig = px.bar(
                x=village_counts.index,
                y=village_counts.values,
                title="📍 Patients by Village",
                labels={
                    "x": "Village",
                    "y": "Patients"
                },
                color=village_counts.values,
                color_continuous_scale=[
                    [0, "#ffd6e0"],
                    [0.5, "#ff8fa3"],
                    [1, "#c1121f"]
                ]
            )

            fig.update_coloraxes(showscale=False)


            fig.update_layout(
                height=400
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("🚨 Follow-up Priority")

        priority_df = pd.DataFrame(priority_data)

        priority_order = {
            "High": 0,
            "Medium": 1,
            "Routine": 2
        }

        priority_df["Order"] = (
            priority_df["Follow-up Priority"]
            .map(priority_order)
        )

        priority_df = priority_df.sort_values("Order")

        priority_df = priority_df.drop(
            columns=["Order"]
        )

        st.dataframe(
            priority_df,
            use_container_width=True,
            hide_index=True
        )

        st.warning(
            "⚠️ Priority levels are screening aids for follow-up and "
            "do not represent medical diagnoses."
        )

    else:

        st.info(
            "No patient records yet. Go to Patient Records → Add New Patient."
        )


# =========================================================
# PATIENT RECORDS
# =========================================================

elif page == "👩 Patient Records":

    st.markdown(
        '<div class="section-title">👩 Patient Records</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Register new patients and review existing community health records."
    )

    st.divider()

    # -------------------------
    # ADD PATIENT
    # -------------------------

    with st.expander("➕ Add New Patient", expanded=False):

        patient_id = st.text_input("Patient ID")

        aadhaar = st.text_input(
            "Aadhaar Number",
            max_chars=12,
            type="password"
        )

        col1, col2 = st.columns(2)

        with col1:
            age = st.number_input(
                "Age",
                min_value=10,
                max_value=60,
                step=1
            )

        with col2:
            village_names = {
                "V001": "Guindy",
                "V002": "Ramapuram",
                "V003": "Velachery",
                "V004": "Anna Nagar",
                "V005": "Adyar",
                "V006": "Mylapore"
            }
            village = st.text_input(
                "Village / Area",
                value=village_names.get(
                    st.session_state.village_id,
                    st.session_state.village_id
                ),
                disabled=True
            )

        pregnant = st.radio(
            "Pregnancy status",
            ["Yes", "No", "Unknown"],
            horizontal=True
        )

        st.subheader("🩸 Menstrual Information")

        cycle_regular = st.radio(
            "Are your periods regular?",
            ["Yes", "No", "Not sure"],
            horizontal=True
        )

        cycle_length = st.number_input(
            "Average menstrual cycle length (days)",
            min_value=1,
            max_value=100,
            step=1
        )

        skipped_periods = st.radio(
            "Do you frequently skip periods?",
            ["Yes", "No", "Not sure"],
            horizontal=True
        )

        heavy_bleeding = st.radio(
            "Do you experience unusually heavy bleeding?",
            ["Yes", "No", "Not sure"],
            horizontal=True
        )

        st.subheader("🌸 PCOS-associated Symptoms")

        col1, col2 = st.columns(2)

        with col1:

            excess_hair = st.radio(
                "Excess facial/body hair?",
                ["Yes", "No", "Not sure"],
                horizontal=True
            )

            acne = st.radio(
                "Persistent/severe acne?",
                ["Yes", "No", "Not sure"],
                horizontal=True
            )

        with col2:

            hair_thinning = st.radio(
                "Scalp hair thinning/loss?",
                ["Yes", "No", "Not sure"],
                horizontal=True
            )

            acanthosis = st.radio(
                "Darkened/thickened skin?",
                ["Yes", "No", "Not sure"],
                horizontal=True
            )

        st.subheader("🩸 Anaemia Information")

        hemoglobin = st.number_input(
            "Haemoglobin (Hb) level in g/dL",
            min_value=0.0,
            max_value=25.0,
            step=0.1
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            fatigue = st.radio(
                "Frequent fatigue?",
                ["Yes", "No", "Not sure"],
                horizontal=True
            )

        with col2:
            dizziness = st.radio(
                "Frequent dizziness?",
                ["Yes", "No", "Not sure"],
                horizontal=True
            )

        with col3:
            breathlessness = st.radio(
                "Shortness of breath?",
                ["Yes", "No", "Not sure"],
                horizontal=True
            )

        if st.button(
            "💾 Save Screening",
            type="primary",
            use_container_width=True
        ):

            if not patient_id.strip():
                st.error("Please enter a Patient ID.")

            elif not village.strip():
                st.error("Please enter the village/area.")

            else:

                patient_data = {
                    "patient_id": patient_id,
                    "aadhaar": aadhaar,
                    "age": age,
                    "village": village,
                    "village_id": st.session_state.village_id,
                    "asha_id": st.session_state.asha_id,
                    "pregnant": pregnant,
                    "cycle_regular": cycle_regular,
                    "cycle_length": cycle_length,
                    "skipped_periods": skipped_periods,
                    "heavy_bleeding": heavy_bleeding,
                    "excess_hair": excess_hair,
                    "acne": acne,
                    "hair_thinning": hair_thinning,
                    "acanthosis": acanthosis,
                    "hemoglobin": hemoglobin,
                    "fatigue": fatigue,
                    "dizziness": dizziness,
                    "breathlessness": breathlessness
                }

                save_patient(patient_data)
                
                pcos_result = assess_pcos_risk(
                    patient_data
                )

                anemia_result = assess_anemia(
                    patient_data
                )

                st.success(
                    "✅ Screening saved successfully!"
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader(
                        "🌸 PCOS Pattern Screening"
                    )

                    st.write(
                        f"**Risk level:** {pcos_result['risk']}"
                    )

                    st.write(
                        f"**Screening score:** {pcos_result['score']}"
                    )

                    if pcos_result["reasons"]:

                        st.write(
                            "**Observed patterns:**"
                        )

                        for reason in pcos_result["reasons"]:
                            st.write(
                                f"• {reason}"
                            )

                with col2:

                    st.subheader(
                        "🩸 Anaemia Screening"
                    )

                    st.write(
                        f"**Status:** {anemia_result['status']}"
                    )

                    st.write(
                        f"**Haemoglobin:** "
                        f"{anemia_result['hemoglobin']} g/dL"
                    )

                st.info(
                    "This is a screening aid and does not diagnose PCOS "
                    "or anaemia. Clinical evaluation is recommended when "
                    "concerning patterns are identified."
                )

    # -------------------------
    # FILTERS
    # -------------------------

    st.divider()

    st.subheader("🔎 Search & Filter Patients")

    if records:

        col1, col2, col3 = st.columns(3)

        with col1:

            search = st.text_input(
                "Search Patient ID"
            )

        with col2:

            villages = ["All"] + sorted(
                df["Village"].dropna().unique().tolist()
            )

            selected_village = st.selectbox(
                "Village",
                villages
            )

        with col3:

            statuses = ["All"] + sorted(
                df["Follow-up Status"]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_status = st.selectbox(
                "Follow-up Status",
                statuses
            )

        filtered_df = df.copy()

        if search:
            filtered_df = filtered_df[
                filtered_df["Patient ID"]
                .astype(str)
                .str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        if selected_village != "All":

            filtered_df = filtered_df[
                filtered_df["Village"]
                == selected_village
            ]

        if selected_status != "All":

            filtered_df = filtered_df[
                filtered_df["Follow-up Status"]
                == selected_status
            ]

        display_df = filtered_df.copy()

        if "Aadhaar" in display_df.columns:

            display_df["Aadhaar"] = (
                display_df["Aadhaar"]
                .astype(str)
                .apply(
                    lambda x:
                    "XXXX XXXX " + x[-4:]
                    if len(x) >= 4
                    else "Protected"
                )
            )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Showing {len(filtered_df)} of {len(df)} patients"
        )

    else:

        st.info("No patient records available.")


# =========================================================
# ANALYTICS
# =========================================================

elif page == "📊 Analytics":

    st.markdown(
        '<div class="section-title">📊 Community Health Analytics</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Visual overview of screening patterns across the community."
    )

    st.divider()

    if records:

        col1, col2 = st.columns(2)

        with col1:

            pcos_counts = pd.Series(
                pcos_results
            ).value_counts()

            fig = px.pie(
                values=pcos_counts.values,
                names=pcos_counts.index,
                title="🌸 PCOS Pattern Risk",
                color_discrete_sequence=[
                    "#ffd6e0",
                    "#ff8fa3",
                    "#e63946",
                    "#c1121f"
                ]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            anemia_counts = pd.Series(
                anemia_results
            ).value_counts()

            fig = px.bar(
                x=anemia_counts.index,
                y=anemia_counts.values,
                title="🩸 Anaemia Distribution",
                labels={
                    "x": "Status",
                    "y": "Patients"
                },
                color=anemia_counts.values,
                color_continuous_scale=[
                    [0, "#ffd6e0"],
                    [0.5, "#ff8fa3"],
                    [1, "#c1121f"]
                ]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("🩸 Haemoglobin Overview")

        hb_chart = px.bar(
            df,
            x="Patient ID",
            y="Hb",
            title="Haemoglobin Levels",
            labels={"Hb":"Haemoglobin (g/dL)"},
            color="Hb",
            color_continuous_scale=[
                [0, "#ffd6e0"],
                [0.5, "#ff8fa3"],
                [1, "#c1121f"]
            ]
        )

        hb_chart.add_hline(
            y=12,
            line_dash="dash",
            annotation_text="12 g/dL reference"
        )

        st.plotly_chart(
            hb_chart,
            use_container_width=True
        )

        st.subheader("📍 Screening by Village")
                
        village_counts = df["Village"].value_counts()

        fig = px.bar(
            x=village_counts.index,
            y=village_counts.values,
            labels={"x": "Village", "y": "Patients"},
            title="Patients Screened by Village",
            color=village_counts.values,
            color_continuous_scale=[
                [0, "#ffd6e0"],
                [0.5, "#ff8fa3"],
                [1, "#c1121f"]
            ]
        )

        fig.update_coloraxes(showscale=False)

        st.plotly_chart(fig, use_container_width=True)

 

    else:

        st.info(
            "Add patient records to generate analytics."
        )


# =========================================================
# FOLLOW-UPS
# =========================================================

elif page == "📅 Follow-ups":

    st.markdown(
        '<div class="section-title">📅 Follow-up Management</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Track patients requiring ASHA or clinical follow-up."
    )

    st.divider()

    if records:

        pending_df = df[
            df["Follow-up Status"]
            .astype(str)
            .str.lower()
            == "pending"
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📅 Pending",
            len(pending_df)
        )

        col2.metric(
            "🚨 High Priority",
            high_priority
        )

        col3.metric(
            "👥 Total Patients",
            total_patients
        )

        st.subheader(
            "📋 Pending Follow-ups"
        )

        if len(pending_df) > 0:

            display = pending_df[
                [
                    "Patient ID",
                    "Village",
                    "Follow-up Date",
                    "Follow-up Status",
                    "ASHA Notes"
                ]
            ]

            st.dataframe(
                display,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "✅ No pending follow-ups."
            )

        st.subheader(
            "🚨 Priority Patients"
        )

        priority_df = pd.DataFrame(
            priority_data
        )

        priority_df = priority_df[
            priority_df["Follow-up Priority"]
            == "High"
        ]

        if len(priority_df) > 0:

            st.dataframe(
                priority_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "No high-priority patients currently identified."
            )

    else:

        st.info(
            "No patient records available."
        )


# =========================================================
# DOCTOR CARE
# =========================================================

elif page == "👨‍⚕️ Doctor Care":

    st.markdown(
        '<div class="section-title">👨‍⚕️ Doctor Care & Reports</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Record doctor visits, reports, medicines and ASHA follow-up notes."
    )

    st.divider()

    if records:

        # -------------------------
        # SELECT PATIENT
        # -------------------------

        patient_options = df["Patient ID"].astype(str).tolist()

        selected_patient = st.selectbox(
            "Select Patient",
            patient_options
        )

        selected_row = df[
            df["Patient ID"].astype(str) == selected_patient
        ].iloc[0]

        st.info(
            f"👩 Patient: {selected_patient}  |  "
            f"📍 Area: {selected_row['Village']}"
        )

        st.subheader("🩺 Doctor Visit Information")

        col1, col2 = st.columns(2)

        with col1:

            doctor_visit_date = st.date_input(
                "Doctor Visit Date"
            )

        with col2:

            next_doctor_followup = st.date_input(
                "Next Doctor Follow-up"
            )

        doctor_report = st.text_area(
            "📋 Doctor Report",
            placeholder="Enter the information given by the doctor..."
        )

        medicines = st.text_area(
            "💊 Medicines Prescribed",
            placeholder="Enter medicines prescribed by the doctor..."
        )

        medicine_instructions = st.text_area(
            "📝 Medicine Instructions",
            placeholder="Enter dosage / timing / other instructions..."
        )

        doctor_notes = st.text_area(
            "👨‍⚕️ Doctor Notes",
            placeholder="Enter any additional instructions from the doctor..."
        )

        st.subheader("👩‍⚕️ ASHA Follow-up")

        asha_notes = st.text_area(
            "ASHA Notes",
            placeholder="Enter follow-up observations, patient response, reminders, etc."
        )

        if st.button(
            "💾 Save Doctor & Follow-up Information",
            type="primary",
            use_container_width=True
        ):

            update_doctor_care(
                selected_patient,
                str(doctor_visit_date),
                doctor_report,
                medicines,
                medicine_instructions,
                str(next_doctor_followup),
                doctor_notes,
                asha_notes
            )

            st.success(
                "✅ Doctor and follow-up information saved successfully!"
            )

            records = get_patients_for_asha(
                st.session_state.asha_id,
                st.session_state.village_id
            )
        
        df = pd.DataFrame(records, columns=columns)

        st.rerun()

        st.divider()

        # -------------------------
        # EXISTING DOCTOR RECORDS
        # -------------------------

        st.subheader("📋 Saved Doctor Information")

        doctor_df = df[
            [
                "Patient ID",
                "Village",
                "Doctor Visit Date",
                "Doctor Report",
                "Medicines",
                "Medicine Instructions",
                "Next Doctor Follow-up",
                "Doctor Notes",
                "ASHA Notes"
            ]
        ].copy()

        st.dataframe(
            doctor_df,
            use_container_width=True,
            hide_index=True
        )

        st.info(
            "Doctor information is entered by the ASHA worker "
            "after an external doctor consultation and stored locally."
        )

    else:

        st.info(
            "No patient records available."
        )

# =========================================================
# DOWNLOAD DATA
# =========================================================

elif page == "📥 Download Data":

    st.markdown(
        '<div class="section-title">📥 Download Patient Data</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Download filtered patient datasets for monitoring and follow-up."
    )

    st.divider()

    if records:

        df["Hb"] = pd.to_numeric(df["Hb"], errors="coerce")

        dataset_choice = st.selectbox(
            "Select Dataset",
            [
                "All Patient Data",
                "Low Hb Patients",
                "High-Priority Patients",
                "Pending Follow-ups",
                "Doctor Follow-ups"
            ]
        )

        if dataset_choice == "All Patient Data":

            download_df = df.copy()

        elif dataset_choice == "Low Hb Patients":

            download_df = df[
                pd.to_numeric(df["Hb"], errors="coerce") < 12
            ].copy()

        elif dataset_choice == "High-Priority Patients":

            download_df = df[
                (pd.to_numeric(df["Hb"], errors="coerce") < 8) |
                (df["Skipped Periods"].astype(str).str.lower() == "yes") |
                (df["Heavy Bleeding"].astype(str).str.lower() == "yes")
            ].copy()

        elif dataset_choice == "Pending Follow-ups":

            download_df = df[
                df["Follow-up Status"].astype(str).str.lower() == "pending"
            ].copy()

        elif dataset_choice == "Doctor Follow-ups":

            download_df = df[
                df["Next Doctor Follow-up"].notna()
            ].copy()

        st.write(f"**{len(download_df)} patient record(s) available**")

        st.dataframe(
            download_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = download_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download CSV",
            data=csv_data,
            file_name="menstrual_health_data.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:

        st.info("No patient records available.")
                    
     
# =========================================================
# ABOUT
# =========================================================

elif page == "ℹ️ About":

    st.markdown(
        '<div class="section-title">ℹ️ About the System</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("""
    ### 🌸 Menstrual Health Data Gap Analytics

    An offline-first community health screening prototype designed
    to support ASHA workers in underserved rural areas.

    **Key capabilities**

    - 👩 Patient information collection
    - 🩸 Haemoglobin and anaemia screening
    - 🌸 PCOS-associated pattern screening
    - 🚨 Follow-up prioritization
    - 📅 Follow-up tracking
    - 👨‍⚕️ Doctor reports and medicines
    - 📊 Community health analytics
    - 📥 Filtered data export
    - 🔒 Local offline storage

    ### 📱 Offline-first architecture

    ASHA Worker  
    ↓  
    Streamlit Application  
    ↓  
    Local SQLite Database  
    ↓  
    Risk Screening Engine  
    ↓  
    Patient Records & Follow-up  
    ↓  
    Export / Future Synchronization

    """)

    st.warning(
        "⚠️ This system is a screening and data-management prototype. "
        "It does not provide medical diagnosis."
    )