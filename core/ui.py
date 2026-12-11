import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, .stApp, .stMarkdown, button, input, textarea {font-family:'Inter',system-ui,sans-serif}
.stApp{background:radial-gradient(900px 420px at 90% -8%,#e0e7ff 0%,transparent 65%),
  radial-gradient(700px 380px at -5% 105%,#cffafe 0%,transparent 60%),#f6f7fb}
.block-container{padding-top:1.4rem;max-width:1200px}
#MainMenu, footer, header[data-testid="stHeader"]{visibility:hidden;height:0}

/* sidebar */
section[data-testid="stSidebar"]{background:linear-gradient(180deg,#1e1b4b 0%,#312e81 100%)}
section[data-testid="stSidebar"] *{color:#e0e7ff}
[data-testid="stSidebarNavLink"]{border-radius:12px;margin:2px 0;padding:.55rem .8rem;font-weight:500}
[data-testid="stSidebarNavLink"]:hover{background:#ffffff1a}
[data-testid="stSidebarNavLink"][aria-current="page"]{background:#ffffff26;font-weight:700}

/* hero */
.hero{position:relative;overflow:hidden;background:linear-gradient(135deg,#4f46e5 0%,#7c3aed 55%,#06b6d4 100%);
  color:#fff;padding:2.8rem 2.6rem;border-radius:26px;margin-bottom:1.3rem;box-shadow:0 22px 44px -22px #4f46e5cc}
.hero:before{content:"";position:absolute;width:320px;height:320px;border-radius:50%;right:-80px;top:-110px;background:#ffffff1f}
.hero:after{content:"";position:absolute;width:190px;height:190px;border-radius:50%;right:150px;bottom:-110px;background:#ffffff14}
.hero h1{margin:0 0 .5rem;font-size:2.5rem;font-weight:800;color:#fff;letter-spacing:-.02em;position:relative}
.hero p{margin:0;font-size:1.08rem;opacity:.93;max-width:660px;line-height:1.55;position:relative}
.pill{display:inline-block;background:#ffffff26;backdrop-filter:blur(6px);border:1px solid #ffffff33;
  border-radius:999px;padding:.28rem .85rem;font-size:.8rem;font-weight:600;margin:1.1rem .45rem 0 0;position:relative}

/* page header */
.ph{margin:.2rem 0 1.2rem}
.ph h2{margin:0;font-weight:800;letter-spacing:-.02em;background:linear-gradient(90deg,#312e81,#4f46e5 60%,#0891b2);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.ph p{margin:.25rem 0 0;color:#6b7280}

/* cards & kpis */
.card{background:#fff;border:1px solid #e8eaf2;border-top:4px solid var(--a);border-radius:20px;
  padding:1.25rem 1.3rem 1.1rem;min-height:196px;transition:.22s;box-shadow:0 1px 3px #0000000d}
.card:hover{transform:translateY(-5px);box-shadow:0 18px 34px -16px var(--a)}
.card .ic{font-size:1.7rem;width:3rem;height:3rem;display:flex;align-items:center;justify-content:center;
  background:var(--t);border-radius:15px;margin-bottom:.8rem}
.card h4{margin:0 0 .35rem;color:#1e1b4b;font-weight:700}
.card p{margin:0;color:#6b7280;font-size:.91rem;line-height:1.5}
.kpi{display:flex;gap:.85rem;align-items:center;background:#fff;border:1px solid #e8eaf2;border-radius:18px;
  padding:.9rem 1.1rem;box-shadow:0 1px 3px #0000000d}
.kpi .ki{font-size:1.35rem;width:2.7rem;height:2.7rem;border-radius:13px;display:flex;align-items:center;
  justify-content:center;background:linear-gradient(135deg,#eef2ff,#cffafe)}
.kpi span{display:block;color:#6b7280;font-size:.74rem;text-transform:uppercase;letter-spacing:.06em;font-weight:600}
.kpi b{font-size:1.5rem;color:#312e81;font-weight:800}
.step{display:flex;gap:.9rem;align-items:flex-start;background:#fff;border:1px solid #e8eaf2;border-radius:18px;
  padding:1rem 1.1rem;color:#4b5563;font-size:.93rem;line-height:1.5;height:100%}
.step i{flex:none;font-style:normal;font-weight:800;color:#fff;width:2rem;height:2rem;border-radius:50%;
  display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#4f46e5,#06b6d4)}
.foot{text-align:center;color:#9ca3af;font-size:.82rem;margin:2.2rem 0 .5rem}

/* widgets */
button[kind="primary"], a[kind="primary"]{background:linear-gradient(135deg,#4f46e5,#7c3aed)!important;
  border:0!important;color:#fff!important;border-radius:12px!important;font-weight:600!important;
  box-shadow:0 8px 18px -8px #4f46e5}
button[kind="primary"]:hover, a[kind="primary"]:hover{filter:brightness(1.08);transform:translateY(-1px)}
div.stButton>button, div[data-testid="stLinkButton"] a, div[data-testid="stDownloadButton"] button{border-radius:12px;font-weight:600}
a[data-testid="stPageLink-NavLink"]{background:#eef2ff;border-radius:12px;justify-content:center;font-weight:600;
  padding:.45rem .6rem;margin-top:.55rem}
a[data-testid="stPageLink-NavLink"]:hover{background:#e0e7ff}
.stTabs [data-baseweb="tab-list"]{gap:.5rem;border:0}
.stTabs [data-baseweb="tab"]{background:#fff;border:1px solid #e5e7eb;border-radius:999px;padding:.35rem 1.15rem;height:auto}
.stTabs [aria-selected="true"]{background:#4f46e5;border-color:#4f46e5}
.stTabs [aria-selected="true"] p{color:#fff!important;font-weight:700}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"]{display:none}
[data-testid="stPlotlyChart"]{background:#fff;border:1px solid #e8eaf2;border-radius:18px;padding:.4rem;
  box-shadow:0 1px 3px #0000000d}
[data-testid="stExpander"]{background:#fff;border-radius:16px;border:1px solid #e8eaf2}
[data-testid="stDataFrame"]{border-radius:14px;overflow:hidden}
</style>
"""

ACCENTS = {"indigo": ("#4f46e5", "#eef2ff"), "cyan": ("#0891b2", "#cffafe"),
           "amber": ("#d97706", "#fef3c7"), "pink": ("#db2777", "#fce7f3")}


def header(title, sub=""):
    st.markdown(f'<div class="ph"><h2>{title}</h2><p>{sub}</p></div>', unsafe_allow_html=True)


def card(icon, title, text, accent="indigo"):
    a, t = ACCENTS[accent]
    st.markdown(f'<div class="card" style="--a:{a};--t:{t}"><div class="ic">{icon}</div>'
                f'<h4>{title}</h4><p>{text}</p></div>', unsafe_allow_html=True)


def kpi(label, value, icon="📌"):
    st.markdown(f'<div class="kpi"><div class="ki">{icon}</div><div><span>{label}</span><b>{value}</b></div></div>',
                unsafe_allow_html=True)
