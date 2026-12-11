import plotly.express as px
import streamlit as st

from core import db, ui

ui.header("📊 Dashboard", "Cleaned data read directly from the SQLite database.")
C = ["#4f46e5"]
PAL = ["#4f46e5", "#06b6d4", "#f59e0b", "#ec4899", "#10b981", "#8b5cf6", "#ef4444"]
px.defaults.template = "plotly_white"


def style(fig):
    fig.update_layout(margin=dict(l=10, r=10, t=45, b=10), height=340, paper_bgcolor="rgba(0,0,0,0)", font=dict(family="Inter, sans-serif", size=12, color="#374151"),
                      title_font=dict(size=15, color="#1e1b4b"),
                      showlegend=False)
    return fig


def bar_count(df, col, title, n=10):
    d = df[col].value_counts().head(n).reset_index()
    d.columns = [col, "count"]
    return style(px.bar(d, x="count", y=col, orientation="h", title=title, color_discrete_sequence=C)
                 .update_yaxes(autorange="reversed"))


def donut(df, col, title):
    f = px.pie(df, names=col, hole=.55, title=title, color_discrete_sequence=PAL)
    return style(f).update_layout(showlegend=True)


def rng(label, s, col, step=1):
    lo, hi = float(s.min()), float(s.max())
    if lo == hi:
        return lo, hi
    return col.slider(label, lo, hi, (lo, hi), step=step)


def show(source, mil):
    df = db.load(source)
    if df.empty:
        st.info(f"No data for {source} yet. Scrape it or add Cars.db to the data folder.")
        return
    with st.expander("🎛️ Filters", expanded=True):
        c = st.columns(3)
        brands = c[0].multiselect("Brand", sorted(df["brand"].dropna().unique()))
        y0, y1 = rng("Year", df["year"], c[1])
        p0, p1 = rng("Price (M FCFA)", df["price"] / 1e6, c[2], 0.1)
    if brands:
        df = df[df["brand"].isin(brands)]
    df = df[df["year"].between(y0, y1) & (df["price"] / 1e6).between(p0, p1)]
    if df.empty:
        st.warning("No listing matches these filters.")
        return
    k = st.columns(4)
    with k[0]: ui.kpi("Listings", f"{len(df):,}", "🚘")
    with k[1]: ui.kpi("Average price", f"{df['price'].mean()/1e6:,.1f} M", "💰")
    with k[2]: ui.kpi("Median price", f"{df['price'].median()/1e6:,.1f} M", "⚖️")
    with k[3]: ui.kpi("Avg mileage", f"{df[mil].mean():,.0f} km", "🛣️")
    st.write("")
    a, b = st.columns(2)
    a.plotly_chart(style(px.histogram(df, x="price", nbins=30, title="Price distribution (FCFA)",
                                      color_discrete_sequence=C)), use_container_width=True)
    b.plotly_chart(bar_count(df, "brand", "Top 10 brands"), use_container_width=True)
    a, b = st.columns(2)
    top = df.groupby("brand")["price"].mean().sort_values(ascending=False).head(10).reset_index()
    a.plotly_chart(style(px.bar(top, x="brand", y="price", title="Average price by brand",
                                color_discrete_sequence=C)), use_container_width=True)
    b.plotly_chart(style(px.scatter(df.sample(min(len(df), 1500), random_state=1), x=mil, y="price",
                                    color="year", title="Mileage vs price", opacity=.6))
                   .update_layout(showlegend=False), use_container_width=True)
    if source == "Gaaraas":
        a, b = st.columns(2)
        a.plotly_chart(donut(df, "gearbox", "Gearbox"), use_container_width=True)
        b.plotly_chart(bar_count(df, "region", "Listings by region"), use_container_width=True)
    else:
        a, b, c3 = st.columns(3)
        a.plotly_chart(donut(df, "transmission", "Transmission"), use_container_width=True)
        b.plotly_chart(donut(df, "fuel", "Fuel type"), use_container_width=True)
        c3.plotly_chart(bar_count(df, "category", "Vehicle category"), use_container_width=True)
    with st.expander("🔎 See the data"):
        st.dataframe(df, use_container_width=True)


t1, t2 = st.tabs(["Dakar-Auto", "Gaaraas"])
with t1:
    show("Dakar-Auto", "kms_driven")
with t2:
    show("Gaaraas", "mileage")
