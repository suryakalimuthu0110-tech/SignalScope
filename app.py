import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# SIGNALSCOPE | Rural Girls' Education Observatory
# ============================================================

st.set_page_config(
    page_title="SignalScope | Education Observatory",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- DATA ----------
# Enrollment and dropout values are district-level categories from
# the project PDFs, not exact district percentages.
higher_enrollment = {
    "Chengalpattu", "Chennai", "Coimbatore", "Erode", "Kancheepuram",
    "Kanniyakumari", "Madurai", "Namakkal", "Thanjavur", "Thoothukudi",
    "Tiruchirappalli", "Tirunelveli", "Tiruppur", "Tiruvallur",
    "Vellore", "Virudhunagar"
}
moderate_enrollment = {
    "Cuddalore", "Dindigul", "Karur", "Mayiladuthurai", "Nagapattinam",
    "Nilgiris", "Ranipet", "Salem", "Sivaganga", "Tenkasi", "Theni", "Tiruvarur"
}
lower_enrollment = {
    "Ariyalur", "Dharmapuri", "Kallakurichi", "Krishnagiri", "Perambalur",
    "Pudukkottai", "Ramanathapuram", "Tirupathur", "Tiruvannamalai", "Viluppuram"
}

higher_dropout = {
    "Ariyalur", "Dharmapuri", "Kallakurichi", "Krishnagiri", "Perambalur",
    "Pudukkottai", "Ramanathapuram", "Tirupathur", "Tiruvannamalai", "Viluppuram"
}
moderate_dropout = {
    "Cuddalore", "Dindigul", "Karur", "Mayiladuthurai", "Nagapattinam",
    "Nilgiris", "Ranipet", "Salem", "Sivaganga", "Tenkasi", "Theni", "Tiruvarur"
}
lower_dropout = {
    "Chengalpattu", "Chennai", "Coimbatore", "Erode", "Kancheepuram",
    "Kanniyakumari", "Madurai", "Namakkal", "Thanjavur", "Thoothukudi",
    "Tiruchirappalli", "Tirunelveli", "Tiruppur", "Tiruvallur",
    "Vellore", "Virudhunagar"
}

# Women-safety labels supplied by the project user.
medium_safety = {
    "Ariyalur", "Cuddalore", "Dharmapuri", "Kallakurichi", "Krishnagiri",
    "Perambalur", "Ramanathapuram", "Theni", "Tiruvannamalai", "Viluppuram"
}

smart_classrooms = {
    "Ariyalur": 290, "Chengalpattu": 576, "Chennai": 300,
    "Coimbatore": 718, "Cuddalore": 744, "Dharmapuri": 807,
    "Dindigul": 834, "Erode": 697, "Kallakurichi": 566,
    "Kancheepuram": 391, "Kanniyakumari": 331, "Karur": 453,
    "Krishnagiri": 1119, "Madurai": 784, "Mayiladuthurai": 304,
    "Nagapattinam": 253, "Namakkal": 611, "Nilgiris": 196,
    "Perambalur": 210, "Pudukkottai": 1035, "Ramanathapuram": 635,
    "Ranipet": 391, "Salem": 996, "Sivaganga": 595, "Tenkasi": 293,
    "Thanjavur": 954, "Theni": 296, "Thoothukudi": 407,
    "Tiruchirappalli": 866, "Tirunelveli": 328, "Tirupathur": 468,
    "Tiruppur": 816, "Tiruvallur": 922, "Tiruvannamalai": 1282,
    "Tiruvarur": 521, "Vellore": 495, "Viluppuram": 699,
    "Virudhunagar": 554
}

districts = sorted(smart_classrooms.keys())

rows = []
for d in districts:
    enrollment = (
        "Higher" if d in higher_enrollment else
        "Moderate" if d in moderate_enrollment else "Lower"
    )
    dropout = (
        "Higher" if d in higher_dropout else
        "Moderate" if d in moderate_dropout else "Lower"
    )
    safety = "Medium" if d in medium_safety else "Good"
    rows.append({
        "District": d,
        "Girls' enrolment category": enrollment,
        "Girls' dropout category": dropout,
        "Smart classrooms": smart_classrooms[d],
        "Women safety label": safety
    })

data = pd.DataFrame(rows)

# ---------- THEME ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #0b1020;
    --panel: #141c31;
    --panel2: #19243d;
    --muted: #9aa8c7;
    --text: #f5f7ff;
    --purple: #8b7cff;
    --cyan: #48d8f5;
    --mint: #46d6ae;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background:
      radial-gradient(circle at 10% 0%, rgba(104,80,255,.18), transparent 28%),
      radial-gradient(circle at 95% 5%, rgba(39,197,235,.12), transparent 25%),
      #0b1020;
    color: var(--text);
}
.block-container { padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1500px; }
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111a30 0%, #0e1629 100%);
    border-right: 1px solid rgba(255,255,255,.07);
}
section[data-testid="stSidebar"] * { color: #edf1ff; }
h1,h2,h3 { font-family: 'Space Grotesk', sans-serif !important; color: #f7f8ff !important; }
p, label, span { color: #d5def4; }
.hero {
    padding: 30px 32px;
    border-radius: 24px;
    background: linear-gradient(115deg, rgba(111,89,255,.28), rgba(29,185,218,.13)),
                linear-gradient(135deg, #182440, #121b30);
    border: 1px solid rgba(164,174,255,.22);
    box-shadow: 0 18px 55px rgba(0,0,0,.20);
    margin-bottom: 24px;
}
.eyebrow {
    color: #a9a0ff; text-transform: uppercase; letter-spacing: 2px;
    font-size: 11px; font-weight: 800;
}
.hero h1 { font-size: clamp(30px, 4vw, 48px); margin: 8px 0 6px; }
.hero p { color: #c5d1ec; font-size: 15px; margin: 0; max-width: 760px; }
.metric {
    background: linear-gradient(145deg, rgba(28,41,68,.98), rgba(19,29,49,.98));
    border: 1px solid rgba(154,171,220,.14);
    border-radius: 19px;
    padding: 19px 20px;
    min-height: 132px;
    box-shadow: 0 10px 30px rgba(0,0,0,.13);
}
.metric-label { color: #aab8d6; font-size: 12px; font-weight: 700; letter-spacing: .5px; }
.metric-value { color: #fff; font-size: 27px; font-weight: 800; margin-top: 12px; font-family: 'Space Grotesk'; }
.metric-note { color: #8fa2c8; font-size: 11px; margin-top: 5px; }
.panel {
    background: rgba(20,29,49,.88);
    border: 1px solid rgba(154,171,220,.13);
    border-radius: 20px;
    padding: 20px 22px;
    margin: 8px 0 18px;
}
.small-muted { color: #9eacc9; font-size: 12px; }
.pill {
    display:inline-block; padding:6px 11px; border-radius:999px;
    background:rgba(139,124,255,.15); color:#c4bbff;
    border:1px solid rgba(139,124,255,.25); font-size:11px; font-weight:700;
}
div[data-testid="stSelectbox"] > div > div {
    background: #17233b; border-color: rgba(154,171,220,.25); border-radius: 12px;
}
.stButton > button, .stDownloadButton > button {
    border: 0; border-radius: 12px; padding: .65rem 1rem;
    color: white; font-weight: 700;
    background: linear-gradient(100deg, #7565f5, #2bbbdc);
}
.stButton > button:hover, .stDownloadButton > button:hover {
    border: 0; color: white; filter: brightness(1.12);
}
div[data-testid="stDataFrame"] { border: 1px solid rgba(154,171,220,.16); border-radius: 14px; overflow:hidden; }
hr { border-color: rgba(154,171,220,.13); }
footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## ◈ SignalScope")
    st.markdown("<span class='small-muted'>RURAL GIRLS' EDUCATION OBSERVATORY</span>", unsafe_allow_html=True)
    st.divider()
    page = st.radio(
        "NAVIGATION",
        ["Overview", "District Explorer", "District Comparison", "All District Data", "About & Sources"],
        label_visibility="visible"
    )
    st.divider()
    st.markdown("**ACADEMIC YEAR**")
    st.markdown("<span class='pill'>2025 – 2026</span>", unsafe_allow_html=True)
    st.markdown("<br><span class='small-muted'>A district-level view of education indicators across Tamil Nadu.</span>", unsafe_allow_html=True)

# ---------- HELPERS ----------
def category_color(value):
    colors = {
        "Higher": "#f6a45d",
        "Moderate": "#e8cb65",
        "Lower": "#46d6ae",
        "Good": "#46d6ae",
        "Medium": "#e8cb65"
    }
    return colors.get(value, "#8b7cff")

def make_category_chart(frame, col, title):
    counts = frame[col].value_counts().reindex(
        ["Higher", "Moderate", "Lower"], fill_value=0
    ).reset_index()
    counts.columns = ["Category", "Districts"]
    fig = px.bar(
        counts, x="Category", y="Districts", color="Category",
        color_discrete_map={
            "Higher": "#f6a45d", "Moderate": "#e8cb65", "Lower": "#46d6ae"
        }, text="Districts"
    )
    fig.update_layout(
        title=title, paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", font_color="#eaf0ff",
        margin=dict(l=10,r=10,t=55,b=10), height=300,
        showlegend=False, xaxis_title="", yaxis_title="Number of districts"
    )
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="rgba(180,195,230,.12)", dtick=2)
    fig.update_traces(textposition="outside", marker_line_width=0)
    return fig

def metric_card(label, value, note, icon):
    st.markdown(f"""
    <div class="metric">
      <div class="metric-label">{icon} &nbsp; {label}</div>
      <div class="metric-value">{value}</div>
      <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class="hero">
  <div class="eyebrow">Tamil Nadu • Education Intelligence</div>
  <h1>See the data. Understand the story.</h1>
  <p>Explore district-level indicators related to girls' education, school technology access and women-safety labels. Turn information into meaningful insight.</p>
</div>
""", unsafe_allow_html=True)

if page == "Overview":
    st.markdown("### Statewide snapshot")
    st.markdown("<p class='small-muted'>Coverage: all 38 districts • Academic year: 2025–2026</p>", unsafe_allow_html=True)
    total_smart = int(data["Smart classrooms"].sum())
    c1,c2,c3,c4 = st.columns(4)
    with c1: metric_card("DISTRICTS COVERED", "38", "Tamil Nadu districts", "⌖")
    with c2: metric_card("SMART CLASSROOMS", f"{total_smart:,}", "Total of district counts in project dataset", "▣")
    with c3: metric_card("ENROLMENT CATEGORIES", "3", "Higher • Moderate • Lower", "◈")
    with c4: metric_card("DROPOUT CATEGORIES", "3", "Higher • Moderate • Lower", "↘")

    st.markdown("### Education indicators at a glance")
    left,right = st.columns(2)
    with left:
        st.plotly_chart(make_category_chart(data, "Girls' enrolment category", "Girls' enrolment classification"), use_container_width=True)
    with right:
        st.plotly_chart(make_category_chart(data, "Girls' dropout category", "Girls' dropout classification"), use_container_width=True)

    st.markdown("<div class='panel'><b>How to read these categories</b><p class='small-muted'>The enrolment and dropout documents classify districts into Higher, Moderate and Lower tiers. These are category labels, not exact district percentages. For dropout, a lower tier indicates a more favourable retention classification.</p></div>", unsafe_allow_html=True)

elif page == "District Explorer":
    st.markdown("### Explore a district")
    st.markdown("<p class='small-muted'>Choose a district to view the indicators available in the project dataset.</p>", unsafe_allow_html=True)
    chosen = st.selectbox("Select Tamil Nadu district", districts, index=districts.index("Coimbatore") if "Coimbatore" in districts else 0)
    row = data[data["District"] == chosen].iloc[0]
    st.markdown(f"## {chosen}")
    st.markdown("<span class='pill'>Academic year 2025–2026</span>", unsafe_allow_html=True)
    a,b,c,d = st.columns(4)
    with a: metric_card("ENROLMENT CATEGORY", row["Girls' enrolment category"], "District tier from project PDF", "◈")
    with b: metric_card("DROPOUT CATEGORY", row["Girls' dropout category"], "District tier from project PDF", "↘")
    with c: metric_card("SMART CLASSROOMS", f"{int(row['Smart classrooms']):,}", "Count transcribed from supplied map", "▣")
    with d: metric_card("WOMEN SAFETY LABEL", row["Women safety label"], "User-provided classification", "✦")

    st.markdown("### District indicator profile")
    profile = pd.DataFrame({
        "Indicator": ["Girls' enrolment", "Girls' dropout", "Women safety"],
        "Classification": [
            row["Girls' enrolment category"],
            row["Girls' dropout category"],
            row["Women safety label"]
        ]
    })
    for _, r in profile.iterrows():
        color = category_color(r["Classification"])
        st.markdown(
            f"<div class='panel' style='padding:14px 18px; margin:8px 0;'>"
            f"<b>{r['Indicator']}</b><span style='float:right;color:{color};font-weight:800'>{r['Classification']}</span>"
            f"</div>", unsafe_allow_html=True
        )

elif page == "District Comparison":
    st.markdown("### Compare districts")
    st.markdown("<p class='small-muted'>Compare the available category labels and smart classroom counts for two districts.</p>", unsafe_allow_html=True)
    x,y = st.columns(2)
    with x:
        d1 = st.selectbox("First district", districts, index=0)
    with y:
        d2 = st.selectbox("Second district", districts, index=1)
    compare = data[data["District"].isin([d1,d2])].set_index("District")
    if d1 == d2:
        st.info("Choose two different districts to compare.")
    else:
        st.dataframe(compare.T, use_container_width=True)
        fig = px.bar(
            compare.reset_index(), x="District", y="Smart classrooms",
            color="District", text="Smart classrooms",
            color_discrete_sequence=["#8b7cff", "#48d8f5"]
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#eaf0ff", height=360, showlegend=False,
            margin=dict(l=10,r=10,t=30,b=10), yaxis_title="Smart classroom count"
        )
        fig.update_yaxes(gridcolor="rgba(180,195,230,.12)")
        st.plotly_chart(fig, use_container_width=True)

elif page == "All District Data":
    st.markdown("### All district records")
    st.markdown("<p class='small-muted'>Search, inspect and download the project dataset.</p>", unsafe_allow_html=True)
    search = st.text_input("Search district", placeholder="Type a district name...")
    view = data[data["District"].str.contains(search, case=False, na=False)] if search else data
    st.dataframe(view, use_container_width=True, hide_index=True)
    csv = view.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇ Download visible data as CSV",
        data=csv,
        file_name="signalscope_tamil_nadu_district_data_2025_26.csv",
        mime="text/csv"
    )

elif page == "About & Sources":
    st.markdown("### About SignalScope")
    st.markdown("""
    <div class='panel'>
      <h3>Project objective</h3>
      <p class='small-muted'>SignalScope is a student Data Science project designed to explore district-level information connected with rural girls' education in Tamil Nadu.</p>
      <h3>Indicators included</h3>
      <ul class='small-muted'>
        <li>Girls' enrolment district classification</li>
        <li>Girls' dropout district classification</li>
        <li>Government-school smart classroom counts</li>
        <li>Women-safety labels supplied for this project</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Data notes & limitations")
    st.warning(
        "Enrolment and dropout tiers are classifications from the supplied project PDFs; "
        "they are not exact district-level percentages. The women-safety labels were supplied "
        "by the project user and should not be presented as an official safety index. "
        "Smart classroom counts were transcribed from the supplied map and should be checked "
        "against the original source before final publication."
    )
    st.markdown("### Technology stack")
    st.markdown("<span class='pill'>Python</span> <span class='pill'>Streamlit</span> <span class='pill'>Pandas</span> <span class='pill'>Plotly</span>", unsafe_allow_html=True)

st.divider()
st.markdown(
    "<p class='small-muted' style='text-align:center'>SIGNALSCOPE • Rural Girls' Education Observatory • Student Data Science Project</p>",
    unsafe_allow_html=True
)
