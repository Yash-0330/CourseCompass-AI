import html
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="CourseCompass | Discover your next skill", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")

MODEL_DIR = Path(__file__).resolve().parent / "models"

@st.cache_resource(show_spinner="Loading recommendation engine...")
def load_models():
    profiles = joblib.load(MODEL_DIR / "course_profiles.pkl")
    similarity = joblib.load(MODEL_DIR / "similarity_matrix.pkl")
    details = joblib.load(MODEL_DIR / "course_details.pkl")
    return profiles.reset_index(drop=True), similarity, details

try:
    course_profiles, similarity_matrix, course_details = load_models()
except Exception as exc:
    st.error("Could not load model files. Keep the models folder next to app.py.")
    st.exception(exc)
    st.stop()

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
html, body, [class*="css"], [data-testid="stApp"] {font-family:'DM Sans',sans-serif;}
.stApp {background:radial-gradient(ellipse at 85% 0%,rgba(90,70,180,.20),transparent 36%),radial-gradient(ellipse at 5% 40%,rgba(17,135,161,.11),transparent 35%),#090d1b;color:#f3f5ff;}
[data-testid="stSidebar"] {background:#101629;border-right:1px solid #283047;}
[data-testid="stSidebar"] * {color:#e5eaf8;}
.block-container {max-width:1320px;padding-top:2.2rem;padding-bottom:3rem;}
h1,h2,h3 {font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.025em;}
.hero {background:linear-gradient(115deg,#171f3b 0%,#25224b 55%,#15394c 100%);border:1px solid #384365;border-radius:25px;padding:36px 40px;margin:6px 0 25px;position:relative;overflow:hidden;box-shadow:0 20px 60px #03071355;}
.hero:after {content:'✦';position:absolute;right:8%;top:2%;font-size:160px;color:#a8d6ff10;transform:rotate(20deg);}
.eyebrow {color:#a8e7ff;font-size:12px;font-weight:800;letter-spacing:.17em;text-transform:uppercase;}
.hero h1 {font-size:clamp(2rem,4vw,3.4rem);line-height:1.13;margin:12px 0;color:white;}
.hero h1 span {color:#7ce0ff;}
.hero p {max-width:660px;color:#cbd6ed;font-size:1.03rem;line-height:1.7;}
.pill {display:inline-block;padding:7px 12px;background:#ffffff13;border:1px solid #ffffff27;border-radius:40px;color:#d5e6ff;font-size:12px;margin:6px 6px 0 0;}
.section-head {font-family:'Space Grotesk',sans-serif;font-size:1.4rem;font-weight:700;margin:20px 0 10px;}
.metric-tile {background:#151d33;border:1px solid #303c5a;border-radius:17px;padding:18px 20px;min-height:116px;}
.metric-label {color:#a4b1cf;font-size:13px;font-weight:600;}
.metric-value {color:white;font-size:29px;font-weight:800;margin-top:8px;font-family:'Space Grotesk',sans-serif;}
.course-card {background:linear-gradient(150deg,#19233c,#111a30);border:1px solid #35415f;border-radius:19px;padding:21px;margin:9px 0 12px;min-height:260px;box-shadow:0 8px 28px #02050d30;}
.course-card:hover {border-color:#64b8e0;}
.card-kicker {font-size:11px;letter-spacing:.11em;color:#78d7f6;font-weight:800;text-transform:uppercase;}
.card-title {font-size:20px;font-weight:800;color:#f6f9ff;margin:11px 0 12px;line-height:1.3;min-height:52px;}
.tag {display:inline-block;background:#263350;color:#dbe7ff;padding:5px 10px;border-radius:8px;font-size:12px;margin:0 5px 8px 0;}
.card-stats {display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px;}
.card-stat {background:#0c1428;border-radius:11px;padding:10px;}
.card-stat small {display:block;color:#94a7c7;font-size:11px;margin-bottom:4px;}
.card-stat strong {font-size:15px;color:#f2f7ff;}
.card-foot {font-size:11px;color:#95a8c8;margin-top:13px;}
.note {background:#12283b;border:1px solid #2b5871;padding:14px 18px;border-radius:13px;color:#c9e8fa;font-size:13px;line-height:1.6;}
.stButton>button[kind="primary"] {background:linear-gradient(90deg,#4675f5,#00a7cb);border:none;border-radius:12px;font-weight:800;min-height:46px;box-shadow:0 7px 25px #1363ba55;}
.stButton>button {border-radius:12px;}
[data-testid="stMetric"] {background:#151d33;border:1px solid #303c5a;border-radius:15px;padding:14px;}
@media(max-width:700px){.hero{padding:25px 22px}.block-container{padding-top:1rem}.card-title{min-height:auto}}
</style>""", unsafe_allow_html=True)


def safe(value):
    return html.escape(str(value))


def text_value(value, fallback="Not available"):
    if pd.isna(value) or str(value).strip() == "":
        return fallback
    return str(value)


def number_value(value, decimals=1):
    try:
        return f"{float(value):,.{decimals}f}" if pd.notna(value) else "N/A"
    except (ValueError, TypeError):
        return "N/A"


def recommend_courses(course_name, top_n=5):
    matches = course_profiles[course_profiles["course_name"] == course_name]
    if matches.empty:
        return pd.DataFrame()
    selected_index = matches.index[0]
    scores = sorted(enumerate(similarity_matrix[selected_index]), key=lambda pair: pair[1], reverse=True)
    used_names = {course_name.strip().casefold()}
    results = []
    for index, score in scores:
        profile = course_profiles.iloc[index]
        name = str(profile["course_name"])
        if name.strip().casefold() in used_names:
            continue
        used_names.add(name.strip().casefold())
        results.append({"Course Name": name, "Difficulty Level": profile["difficulty_level"], "Certification": profile["certification_offered"], "Similarity Score": round(float(score), 3)})
        if len(results) >= top_n:
            break
    if not results:
        return pd.DataFrame()
    recommendations = pd.DataFrame(results).merge(course_details, left_on="Course Name", right_on="course_name", how="left")
    return recommendations.drop(columns=["course_name"]).rename(columns={"rating":"Average Rating", "course_price":"Average Price", "course_duration_hours":"Duration (Hours)", "study_material_available":"Study Material"})

with st.sidebar:
    st.markdown("### ✦ CourseCompass")
    st.caption("YOUR PERSONAL LEARNING DISCOVERY SPACE")
    st.divider()
    st.markdown("**🧭 Navigation**")
    st.write("🏠 Discover courses")
    st.write("📊 Compare recommendations")
    st.write("🧠 How it works")
    st.divider()
    st.markdown("**⚙️ Recommendation engine**")
    st.write("TF-IDF + Cosine Similarity")
    st.caption("Based on course name, difficulty and certification availability.")
    st.divider()
    st.markdown("**🎓 P727 Academic Project**")
    st.caption("Online Course Recommendation System · Content-based filtering")

st.markdown("""<div class="hero"><div class="eyebrow">✦ AI-POWERED COURSE DISCOVERY</div><h1>Your next skill starts <span>right here.</span></h1><p>Explore relevant online courses with an intelligent, content-based recommendation engine. Find your direction, compare options, and keep learning.</p><span class="pill">✦ Personalized discovery</span><span class="pill">🎓 Explore learning paths</span><span class="pill">⚡ Instant recommendations</span></div>""", unsafe_allow_html=True)

course_names = sorted(course_profiles["course_name"].dropna().astype(str).unique().tolist())
col_a, col_b, col_c = st.columns(3)
for col, label, value in [(col_a,"Courses to explore",len(course_names)),(col_b,"Recommendation approach","Content-based"),(col_c,"Suggestions per search",5)]:
    with col:
        st.markdown(f'<div class="metric-tile"><div class="metric-label">{safe(label)}</div><div class="metric-value">{safe(value)}</div></div>', unsafe_allow_html=True)

st.markdown('<div class="section-head">🔎 Discover your next course</div>', unsafe_allow_html=True)
st.caption("Choose a course you like. Then refine the recommended results using the filters.")
selected_course = st.selectbox("What would you like to learn more about?", course_names, index=None, placeholder="Search or select a course...")
filter_col1, filter_col2 = st.columns(2)
with filter_col1:
    difficulty_filter = st.selectbox("Difficulty", ["All levels"] + sorted(course_profiles["difficulty_level"].dropna().astype(str).unique().tolist()))
with filter_col2:
    certification_filter = st.selectbox("Certification", ["Any certification"] + sorted(course_profiles["certification_offered"].dropna().astype(str).unique().tolist()))

if st.button("✨ Find my recommendations", type="primary", use_container_width=True):
    if not selected_course:
        st.warning("Please select a course first.")
    else:
        st.session_state["last_selected_course"] = selected_course

if "last_selected_course" in st.session_state:
    chosen = st.session_state["last_selected_course"]
    # Fetch all other distinct course names, then filter, then show up to five.
    result = recommend_courses(chosen, top_n=max(len(course_names)-1, 5))
    if not result.empty:
        if difficulty_filter != "All levels":
            result = result[result["Difficulty Level"].astype(str) == difficulty_filter]
        if certification_filter != "Any certification":
            result = result[result["Certification"].astype(str) == certification_filter]
        result = result.head(5).reset_index(drop=True)

    st.markdown('<div class="section-head">🏆 Recommended for you</div>', unsafe_allow_html=True)
    st.caption(f"Based on: {chosen} · Up to 5 different course names")
    if result.empty:
        st.info("No courses match these filters. Try a different difficulty or certification option.")
    else:
        a, b, c = st.columns(3)
        a.metric("Matching courses",len(result))
        b.metric("Average similarity",number_value(result["Similarity Score"].mean(),3))
        c.metric("Average rating",number_value(result["Average Rating"].mean(),2))
        columns = st.columns(2)
        for position, (_, row) in enumerate(result.iterrows()):
            with columns[position % 2]:
                certification = text_value(row["Certification"])
                difficulty = text_value(row["Difficulty Level"])
                study_material = text_value(row["Study Material"])
                st.markdown(f'''<div class="course-card"><div class="card-kicker">✦ RECOMMENDATION {position+1:02d} · {number_value(row["Similarity Score"]*100,1)}% TEXT SIMILARITY</div><div class="card-title">{safe(row["Course Name"])}</div><span class="tag">📚 {safe(difficulty)}</span><span class="tag">🏅 {safe(certification)}</span><div class="card-stats"><div class="card-stat"><small>⭐ Average rating</small><strong>{number_value(row["Average Rating"],2)}</strong></div><div class="card-stat"><small>💰 Average price (dataset units)</small><strong>{number_value(row["Average Price"],2)}</strong></div><div class="card-stat"><small>⏱️ Average duration</small><strong>{number_value(row["Duration (Hours)"],1)} hours</strong></div><div class="card-stat"><small>📖 Study materials</small><strong>{safe(study_material)}</strong></div></div><div class="card-foot">Course-level averages from the dataset · Not a verified live listing</div></div>''',unsafe_allow_html=True)

        st.markdown('<div class="section-head">📊 Compare your recommendations</div>',unsafe_allow_html=True)
        chart_col, table_col = st.columns([1,1])
        with chart_col:
            st.markdown("**Text similarity by course**")
            st.bar_chart(result.set_index("Course Name")["Similarity Score"],horizontal=True)
        with table_col:
            st.markdown("**Detailed comparison**")
            st.dataframe(result,hide_index=True,use_container_width=True)
        st.download_button("⬇️ Download recommendations (CSV)",data=result.to_csv(index=False).encode("utf-8"),file_name="course_recommendations.csv",mime="text/csv")

st.divider()
st.markdown('<div class="section-head">🧠 How CourseCompass works</div>',unsafe_allow_html=True)
step1,step2,step3 = st.columns(3)
with step1:
    st.markdown("**01 · Select**")
    st.caption("Choose a course name that matches your interests.")
with step2:
    st.markdown("**02 · Match**")
    st.caption("TF-IDF and cosine similarity compare course name, difficulty and certification text.")
with step3:
    st.markdown("**03 · Discover**")
    st.caption("Review different course names with aggregated ratings, price and duration.")
st.markdown('<div class="note">ℹ️ <b>About these results:</b> Similarity is a text-based match, not model accuracy or a probability of satisfaction. Ratings, prices and durations are dataset averages by course name, not verified current offerings. Course selection uses the first matching profile when multiple profiles share the same name.</div>',unsafe_allow_html=True)
st.caption("P727 · Online Course Recommendation System · Built with Streamlit, Python and scikit-learn")
