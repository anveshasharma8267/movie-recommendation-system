import streamlit as st
import io
import contextlib
from typing import List

# Try importing backend `titles` and `recommend` from app.py
try:
    from app import titles, recommend
except Exception as e:
    titles = []
    def recommend(name):
        raise RuntimeError(f"Could not import backend: {e}")

st.set_page_config(page_title="🎬 Movie Recommendation System", page_icon="🎬", layout="centered")

# --- Minimal dark theme CSS ---
st.markdown(
    """
    <style>
    :root{--bg:#0b0b0b; --card:#111; --muted:#b3b3b3; --accent:#e50914;}
    .stApp {
        background: linear-gradient(180deg,#050505,#0b0b0b);
        color: #fff;
    }
    .container {max-width:880px; margin:0 auto}
    .subtitle {color:var(--muted); margin-top:-8px; margin-bottom:18px}
    .card {background:#0f0f0f; border:1px solid rgba(255,255,255,0.04); padding:14px; border-radius:8px; margin-bottom:12px}
    .movie-title{font-weight:600; color:#fff;}
    .muted{color:var(--muted); font-size:13px}
    .recommend-btn button{background:var(--accent)}
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Page header ---
with st.container():
    st.title("🎬 Movie Recommendation System")
    st.markdown("<div class='subtitle'>Select a movie and get similar movie recommendations using Machine Learning.</div>", unsafe_allow_html=True)

st.markdown("---")

# --- Input area ---
st.markdown("**Choose a movie**")
movie_options = titles if titles else ["No movies available"]
movie_choice = st.selectbox("", options=movie_options, index=0)

col1, col2 = st.columns([1, 1])
with col1:
    recommend_clicked = st.button("Recommend 🎯")
with col2:
    st.write("")

# Helper: call recommend safely and capture printed output when necessary
def get_recommendations(movie_name: str) -> List[str]:
    buf = io.StringIO()
    recs = None
    try:
        with contextlib.redirect_stdout(buf):
            recs = recommend(movie_name)
    except Exception as err:
        return [f"Error: {err}"]

    stdout = buf.getvalue()
    if isinstance(recs, list):
        return recs

    # Fallback: parse printed lines
    lines = [ln.strip() for ln in stdout.splitlines() if ln.strip()]
    for i, ln in enumerate(lines):
        if 'Recommended' in ln:
            parsed = lines[i+1 : i+6]
            if parsed:
                return parsed
    return lines[:5]

# --- Recommendations output ---
if recommend_clicked:
    if not titles:
        st.error("No movie list available from backend. Check `app.py`.")
    elif movie_choice == "No movies available":
        st.error("No movies available to select.")
    else:
        with st.spinner("Finding recommendations... 🔎"):
            results = get_recommendations(movie_choice)

        st.header("Recommended for You ✨")
        st.markdown("<div class='muted'>Top 5 similar movies based on overview text.</div>", unsafe_allow_html=True)
        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        if not results:
            st.info("No recommendations found.")
        else:
            cols = st.columns(3)
            for i, title in enumerate(results[:5]):
                col = cols[i % 3]
                with col:
                 st.markdown(f"<div class='card'><div class='movie-title'>{i+1}. {title}</div></div>", unsafe_allow_html=True)


        st.markdown("---")
        st.markdown("Need posters or links? Ask to add images and details.")

# Footer
st.markdown("<div style='text-align:center; color:#7a7a7a; padding-top:12px;'>Built with ❤️ — Streamlit UI for movie recommendations.</div>", unsafe_allow_html=True)
