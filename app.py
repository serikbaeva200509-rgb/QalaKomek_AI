import streamlit as st
from model import analyze_problem

st.set_page_config(
    page_title="QalaKomek AI",
    page_icon="🏙️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#eaf2ff,#f8fbff);
}
.main-title {
    font-size: 44px;
    font-weight: 800;
    color: #17365D;
}
.subtitle {
    color: #64748b;
    font-size: 18px;
}
div.stButton > button {
    background-color: #1769aa;
    color: white;
    border-radius: 12px;
    height: 50px;
    font-weight: bold;
    border: none;
}
div.stButton > button:hover {
    background-color: #104d80;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🏙️ QalaKomek AI</div>',
            unsafe_allow_html=True)
st.markdown('<div class="subtitle">Қызылорда қаласының интеллектуалды көмекшісі</div>',
            unsafe_allow_html=True)

st.divider()

c1, c2, c3 = st.columns(3)
c1.metric("🌆 Қала", "Қызылорда")
c2.metric("🤖 Жүйе", "AI Active")
c3.metric("📩 Қабылдау", "Белсенді")

st.divider()

st.subheader("📋 Қалалық мәселені хабарлау")
st.write("Өз мәселеңізді сипаттаңыз. Жүйе оны автоматты түрде талдайды.")

problem = st.text_area(
    "Өтініш мәтіні",
    placeholder="Мысалы: Біздің көшеде шамдар жанбайды...",
    height=140
)

if st.button("🤖 Өтінішті ЖИ арқылы талдау", use_container_width=True):
    if len(problem.strip()) < 5:
        st.warning("Өтінішті толық енгізіңіз.")
    else:
        result = analyze_problem(problem)

        st.success("Талдау аяқталды!")
        a, b = st.columns(2)

        with a:
            st.info("📌 Мәселе санаты")
            st.subheader(result["category"])

        with b:
            st.info("📊 Модель сенімділігі")
            st.subheader(str(result["confidence"]) + "%")

        st.warning("💡 Ұсыныс: " + result["recommendation"])

st.divider()
st.caption("© 2026 QalaKomek AI | Smart City Kyzylorda")

