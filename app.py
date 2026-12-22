import base64
from pathlib import Path

import streamlit as st

# ---------------------------------------------------------------
# EDIT THIS BLOCK ONLY. Everything on the page is built from it.
# Leave linkedin / email empty ("") to hide them.
# ---------------------------------------------------------------
PROFILE = {
    "name_first": "ARYAN",
    "name_last": "DHANWANI",
    "tagline": "Data Science / AI / Machine Learning",
    "bio": (
        "I am a Data Science and AI/ML learner who learns by doing: I experiment first, "
        "then turn concepts into applications that solve real problems. Before data, I spent "
        "3+ years as a video editor, so I care about how things look and how they are told."
    ),
    "degree": "BCA (currently pursuing)",
    "training": "Red & White Skill Education",
    "focus": "Data Science, AI, Machine Learning",
    "github": "https://github.com/aryandhanwani",
    "linkedin": "https://www.linkedin.com/in/aryan-dhanwani-9b0ab9246/",
    "email": "aryandhanwani11@gmail.com",
}

SKILLS = {
    "DATA": ("#2347E8", "#F4EFE4", ["Python", "SQL", "NumPy", "Pandas", "Data Cleaning", "Preprocessing", "Statistics", "EDA"]),
    "MACHINE LEARNING": ("#FF4F36", "#141414", ["Scikit-learn", "XGBoost", "LightGBM", "CatBoost", "Regression", "Classification", "Clustering", "Ensembles", "Feature Selection", "Model Evaluation"]),
    "DEEP LEARNING": ("#FFC531", "#141414", ["TensorFlow", "PyTorch", "Keras", "OpenCV", "Neural Networks", "CNN", "RNN", "Computer Vision"]),
    "VISUALS & BI": ("#0FA37F", "#141414", ["Power BI", "Excel", "Matplotlib", "Seaborn", "Plotly", "Dashboards"]),
}

PROJECTS = [
    {
        "tag": "Deep Learning",
        "title": "Breast Cancer Classifier",
        "text": "Compares a single-layer perceptron with multi-layer networks on the Breast Cancer Wisconsin dataset (569 samples, 30 features). Tests ReLU, Tanh and Sigmoid activations and uses early stopping to reduce overfitting.",
        "stack": ["TensorFlow", "Keras", "MLP", "StandardScaler"],
        "url": "https://github.com/aryandhanwani/pr1_deeplearning",
        "color": "#FF9EC4",
    },
    {
        "tag": "Computer Vision",
        "title": "CNN from Scratch on CIFAR-10",
        "text": "Builds convolutional networks step by step on CIFAR-10 (60,000 images, 10 classes): edge-detection kernels, padding, strides, feature maps and pooling.",
        "stack": ["TensorFlow", "Keras", "NumPy", "SciPy"],
        "url": "https://github.com/aryandhanwani/Deep_Learning_Project4",
        "color": "#2347E8",
    },
    {
        "tag": "Unsupervised Learning",
        "title": "Mall Customer Segmentation",
        "text": "Groups shoppers by annual income and spending score using K-Means and hierarchical clustering. The number of clusters is chosen with the elbow method and checked with the silhouette score.",
        "stack": ["K-Means", "Hierarchical", "Scikit-learn", "Seaborn"],
        "url": "https://github.com/aryandhanwani/unsupervised_project_1-",
        "color": "#FFC531",
    },
]

INK, CREAM, BLUE, RED, YEL, GRN, PINK = "#141414", "#F4EFE4", "#2347E8", "#FF4F36", "#FFC531", "#0FA37F", "#FF9EC4"

st.set_page_config(
    page_title=f"{PROFILE['name_first'].title()} {PROFILE['name_last'].title()} | Data Science Profile",
    page_icon="🟡",
    layout="wide",
)


def photo_data_uri():
    for name in ("photo1.jpg", "photo1.png"):
        p = Path(__file__).parent / "assets" / name
        if p.exists():
            mime = "image/jpeg" if name.endswith("jpg") else "image/png"
            return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()
    return ""


def html(s: str):
    # strip indentation so Markdown never treats the HTML as a code block
    st.markdown("\n".join(line.strip() for line in s.splitlines() if line.strip()), unsafe_allow_html=True)


st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Space+Mono:wght@400;700&display=swap');
html, body, [class*="css"], .stApp {{ font-family: 'Space Grotesk', sans-serif; color: {INK}; }}
.stApp {{ background: {CREAM}; }}
header[data-testid="stHeader"], footer, #MainMenu {{ display: none; }}
.block-container {{ max-width: 1120px; padding: 2.2rem 1.2rem 3rem; }}
.mono {{ font-family: 'Space Mono', monospace; }}
.label {{ font-family: 'Space Mono', monospace; font-size: .85rem; letter-spacing: .14em; text-transform: uppercase; }}
.hero-name {{ font-weight: 700; font-size: clamp(3rem, 9vw, 6.6rem); line-height: .95; letter-spacing: -.02em; margin: .4rem 0 1.2rem; }}
.hero-name span {{ color: {BLUE}; display: block; }}
.pill {{ display: inline-block; background: {INK}; color: {CREAM}; font-family: 'Space Mono', monospace; font-weight: 700;
         padding: .7rem 1.4rem; border-radius: 999px; font-size: .95rem; letter-spacing: .06em; text-transform: uppercase; }}
.bio {{ font-size: 1.2rem; line-height: 1.55; max-width: 34rem; margin-top: 1.4rem; }}
.photo-wrap {{ position: relative; width: min(100%, 360px); margin: 0 auto; aspect-ratio: 1; }}
.photo-wrap .bg {{ position: absolute; inset: 6% 0 0 6%; background: {BLUE}; border: 4px solid {INK}; border-radius: 50%; }}
.photo-wrap img {{ position: absolute; inset: 0 6% 6% 0; width: 88%; height: 88%; object-fit: cover; border: 4px solid {INK};
                   border-radius: 28px; box-shadow: 8px 8px 0 {INK}; background: {YEL}; }}
.photo-wrap .s1 {{ position: absolute; right: -4%; top: -2%; width: 22%; height: 22%; background: {RED}; border: 4px solid {INK}; border-radius: 0 100% 0 0; }}
.photo-wrap .s2 {{ position: absolute; left: -4%; bottom: 2%; width: 20%; height: 20%; background: {YEL}; border: 4px solid {INK}; border-radius: 50%; }}
.photo-wrap .s3 {{ position: absolute; right: 2%; bottom: -3%; width: 0; height: 0; border-left: 28px solid transparent;
                   border-right: 28px solid transparent; border-bottom: 48px solid {GRN}; }}
.sec {{ font-size: 2.4rem; font-weight: 700; margin: 3.2rem 0 1.2rem; letter-spacing: -.01em; }}
.sec i {{ display: inline-block; width: .8em; height: .8em; border: 4px solid {INK}; border-radius: 50%; margin-right: .5em; vertical-align: -.05em; }}
.card {{ border: 4px solid {INK}; border-radius: 20px; box-shadow: 8px 8px 0 {INK}; padding: 1.5rem 1.6rem; height: 100%; }}
.card h3 {{ font-size: 1.5rem; margin: 0 0 .9rem; font-weight: 700; }}
.chip {{ display: inline-block; border: 2.5px solid currentColor; border-radius: 999px; padding: .2rem .8rem; margin: 0 .4rem .5rem 0;
         font-family: 'Space Mono', monospace; font-size: .8rem; font-weight: 700; }}
.facts {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 1rem; }}
.fact {{ border: 4px solid {INK}; border-radius: 16px; padding: 1rem 1.2rem; }}
.fact .label {{ opacity: .75; font-size: .72rem; }}
.fact div:last-child {{ font-size: 1.15rem; font-weight: 700; margin-top: .25rem; }}
.proj {{ display: flex; border: 4px solid {INK}; border-radius: 20px; overflow: hidden; box-shadow: 8px 8px 0 {INK}; margin-bottom: 1.6rem; background: {CREAM}; }}
.proj .art {{ flex: 0 0 150px; border-right: 4px solid {INK}; display: flex; align-items: center; justify-content: center; }}
.proj .art b {{ width: 70px; height: 70px; background: {CREAM}; border: 4px solid {INK}; }}
.proj .body {{ padding: 1.4rem 1.6rem; }}
.proj h3 {{ font-size: 1.7rem; margin: .2rem 0 .6rem; font-weight: 700; }}
.proj p {{ font-size: 1.05rem; line-height: 1.5; margin: 0 0 1rem; }}
.proj a.go {{ display: inline-block; margin-top: .4rem; background: {INK}; color: {CREAM} !important; text-decoration: none; padding: .5rem 1.1rem;
              border-radius: 999px; font-family: 'Space Mono', monospace; font-weight: 700; font-size: .85rem; }}
.proj a.go:hover {{ background: {RED}; }}
.loop {{ background: {INK}; color: {CREAM}; border-radius: 24px; padding: 2.2rem 1rem; text-align: center; margin-top: 3rem; border: 4px solid {INK}; }}
.loop .row {{ display: flex; justify-content: space-around; flex-wrap: wrap; gap: 1.2rem; margin-bottom: 1.4rem; }}
.loop .row div {{ font-family: 'Space Mono', monospace; font-weight: 700; letter-spacing: .1em; }}
.loop .row b {{ display: block; width: 64px; height: 64px; margin: 0 auto .6rem; border: 4px solid {CREAM}; }}
.loop .msg {{ color: {YEL}; font-weight: 700; font-size: 1.35rem; }}
.links a {{ display: inline-block; margin: .3rem .6rem .3rem 0; background: {CREAM}; color: {INK} !important; border: 4px solid {INK}; text-decoration: none;
            padding: .6rem 1.2rem; border-radius: 999px; font-family: 'Space Mono', monospace; font-weight: 700; box-shadow: 4px 4px 0 {INK}; }}
.links a:hover {{ background: {YEL}; }}
div[role="radiogroup"] label p {{ font-family: 'Space Mono', monospace; font-weight: 700; }}
@media (max-width: 700px) {{ .proj {{ flex-direction: column; }} .proj .art {{ flex-basis: 90px; border-right: 0; border-bottom: 4px solid {INK}; }} }}
</style>
""",
    unsafe_allow_html=True,
)

# ------------------------------- HERO -------------------------------
photo = photo_data_uri()
left, right = st.columns([3, 2], gap="large", vertical_alignment="center")
with left:
    html(
        f"""
        <div class="label">Hello, I am</div>
        <div class="hero-name">{PROFILE['name_first']}<span>{PROFILE['name_last']}</span></div>
        <div class="pill">{PROFILE['tagline']}</div>
        <div class="bio">{PROFILE['bio']}</div>
        """
    )
with right:
    img = f'<img src="{photo}" alt="Portrait of {PROFILE["name_first"].title()}">' if photo else ""
    html(f'<div class="photo-wrap"><div class="bg"></div>{img}<div class="s1"></div><div class="s2"></div><div class="s3"></div></div>')

# ------------------------------- ABOUT -------------------------------
html('<div class="sec"><i style="background:#FFC531"></i>About me</div>')
facts = [("Studying", PROFILE["degree"], YEL), ("Training at", PROFILE["training"], PINK), ("Focus", PROFILE["focus"], GRN), ("Also", "Video editor, 3+ years", "#FFFFFF")]
html('<div class="facts">' + "".join(f'<div class="fact" style="background:{c}"><div class="label">{k}</div><div>{v}</div></div>' for k, v, c in facts) + "</div>")

# ------------------------------- SKILLS -------------------------------
html('<div class="sec"><i style="background:#FF4F36"></i>Toolbox</div>')
items_ = list(SKILLS.items())
for r in range(0, len(items_), 2):
    cols = st.columns(2, gap="medium")
    for col, (name, (bg, fg, items)) in zip(cols, items_[r:r + 2]):
        chips = "".join(f'<span class="chip">{t}</span>' for t in items)
        with col:
            html(f'<div class="card" style="background:{bg};color:{fg};margin-bottom:1.6rem"><h3>{name}</h3>{chips}</div>')

# ------------------------------- PROJECTS -------------------------------
html('<div class="sec"><i style="background:#2347E8"></i>Projects</div>')
tags = ["All"] + sorted({p["tag"] for p in PROJECTS})
pick = st.radio("Filter projects", tags, horizontal=True, label_visibility="collapsed")
shapes = ["border-radius:50%", "border-radius:0 100% 0 0", "clip-path:polygon(50% 0,100% 100%,0 100%)"]
for idx, p in enumerate(PROJECTS):
    if pick not in ("All", p["tag"]):
        continue
    chips = "".join(f'<span class="chip">{t}</span>' for t in p["stack"])
    html(
        f"""
        <div class="proj">
        <div class="art" style="background:{p['color']}"><b style="{shapes[idx % 3]}"></b></div>
        <div class="body">
        <div class="label">Project / {p['tag']}</div>
        <h3>{p['title']}</h3>
        <p>{p['text']}</p>
        <div>{chips}</div>
        <a class="go" href="{p['url']}" target="_blank">View on GitHub &rarr;</a>
        </div></div>
        """
    )

# ------------------------------- CONNECT -------------------------------
html('<div class="sec"><i style="background:#0FA37F"></i>Connect</div>')
links = [("GitHub", PROFILE["github"]), ("LinkedIn", PROFILE["linkedin"]), ("Email", f"mailto:{PROFILE['email']}" if PROFILE["email"] else "")]
html('<div class="links">' + "".join(f'<a href="{u}" target="_blank">{n}</a>' for n, u in links if u) + "</div>")

html(
    f"""
    <div class="loop">
    <div class="row">
    <div><b style="background:{YEL};border-radius:50%"></b>LEARN</div>
    <div><b style="background:{RED}"></b>BUILD</div>
    <div><b style="background:{GRN};clip-path:polygon(50% 0,100% 100%,0 100%);border:0"></b>TEST</div>
    <div><b style="background:{PINK};clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);border:0"></b>REPEAT</div>
    </div>
    <div class="msg">Thanks for stopping by. Keep being curious.</div>
    </div>
    """
)
