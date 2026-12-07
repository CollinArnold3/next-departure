"""Next Departure: where should a finance graduate land?

Run locally:  .venv/bin/streamlit run app.py
"""

import base64
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import sounds
from scoring import FACTORS, FACTOR_BY_KEY, IMPORTANCE, MONTHS, score, weights_from_answers

st.set_page_config(page_title="Next Departure", page_icon="✈️", layout="wide")

DATA = Path(__file__).parent / "data_clean" / "site_counties.csv"
REPO = "https://github.com/CollinArnold3/next-departure"
STEPS = [f.key for f in FACTORS]          # one check-in question per factor
N_STEPS = len(STEPS)
DEFAULTS = {"home_fips": "05007", "ideal": 68, **{k: "Somewhat" for k in STEPS}}

STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "DC": "District of Columbia",
    "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana",
    "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
    "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri",
    "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey",
    "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio",
    "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont",
    "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming",
    "PR": "Puerto Rico",
}
ALL_STATES = "All states"

AMBER, NAVY, CREAM, SKY = "#FAC775", "#0C2D4F", "#F1EFE8", "#85B7EB"
ACCENT, BLUE = "#D85A30", "#185FA5"     # chart colors that read well on the light sky background
_PLANE = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g transform="rotate(90 12 12)">'
    '<path fill="#0C2D4F" d="M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 '
    '5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z"/></g></svg>'
)
PLANE_SVG = ('<img alt="plane" width="46" height="46" src="data:image/svg+xml;base64,'
             + base64.b64encode(_PLANE.encode()).decode() + '">')

st.markdown(
    """
<style>
@font-face { font-family: 'Bebas Neue'; src: url('app/static/fonts/BebasNeue-Regular.ttf'); }
@font-face { font-family: 'IBM Plex Mono'; src: url('app/static/fonts/IBMPlexMono-Regular.ttf'); font-weight: 400; }
@font-face { font-family: 'IBM Plex Mono'; src: url('app/static/fonts/IBMPlexMono-Medium.ttf'); font-weight: 500; }
@font-face { font-family: 'Inter'; src: url('app/static/fonts/Inter-Variable.ttf'); font-weight: 100 900; }
[data-testid="stAudio"] { position: absolute; width: 1px; height: 1px; opacity: 0; pointer-events: none; }
html, body, [class*="css"], .stMarkdown, p, li, label { font-family: 'Inter', sans-serif; }
h1, h2, h3, h4, h1 *, h2 *, h3 *, h4 * { font-family: 'Bebas Neue', sans-serif !important; letter-spacing: 1.5px; font-weight: 400 !important; color: #0C447C; }
h1 { color: #0C447C !important; }
.sky { position: relative; height: 150px; background: #8EC9F0; border-radius: 14px; overflow: hidden; margin-bottom: 18px; }
.cloud { position: absolute; background: rgba(255,255,255,.75); border-radius: 40px; animation: drift linear infinite; }
@keyframes drift { from { transform: translateX(110vw); } to { transform: translateX(-30vw); } }
.route { position: absolute; left: 6%; right: 6%; top: 82px; border-top: 3px dashed rgba(12,45,79,.35); }
.port { position: absolute; top: 96px; font-family: 'Bebas Neue'; font-size: 22px; color: #0C2D4F; letter-spacing: 2px; }
.plane { position: absolute; top: 56px; }
.bob { animation: bob 2.4s ease-in-out infinite; }
@keyframes bob { 50% { transform: translateY(-6px); } }
.board { background: #0C2D4F; border-radius: 12px; padding: 14px 18px; font-family: 'IBM Plex Mono', monospace; }
.board table { width: 100%; border-collapse: separate; border-spacing: 0 5px; }
.board th { color: #85B7EB; font-family: 'Bebas Neue'; font-size: 17px; letter-spacing: 1.5px; text-align: left; font-weight: 400; }
.flap { display: inline-block; min-width: .68em; text-align: center; background: #163F6B; color: #FFFFFF; margin-right: 1px;
        padding: 1px 1px; border-radius: 2px; font-size: 17px; animation: flip .5s both; transform-origin: 50% 50%; }
@keyframes flip { 0% { transform: rotateX(90deg); color: #163F6B; } 70% { transform: rotateX(-15deg); } 100% { transform: rotateX(0); } }
.pass { background: #F1EFE8; color: #0B1E33; border-radius: 14px; display: flex; overflow: hidden; margin-bottom: 10px; }
.pass .main { padding: 14px 18px; flex: 1; }
.pass .stub { background: #FAC775; padding: 14px 16px; border-left: 2px dashed #0B1E33; text-align: center; min-width: 110px; }
.pass .big { font-family: 'Bebas Neue'; font-size: 34px; line-height: 1; }
.pass .lbl { font-size: 11px; color: #5F5E5A; text-transform: uppercase; letter-spacing: 1px; }
.pass .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px 14px; margin-top: 10px; font-size: 14px; }
.qcard { background: #FFFFFF; border-radius: 14px; padding: 6px 22px 16px; }
</style>
""",
    unsafe_allow_html=True,
)


# ------------------------------------------------------------------- data
@st.cache_data
def load_counties() -> pd.DataFrame:
    return pd.read_csv(DATA, dtype={"fips": str})


@st.cache_data
def scored(home_fips: str, ideal: int, weight_items: tuple) -> pd.DataFrame:
    return score(load_counties(), home_fips, ideal, dict(weight_items))


counties = load_counties()
ss = st.session_state
ss.setdefault("answers", dict(DEFAULTS))
ss.setdefault("step", 0)
ss.setdefault("prev_pct", 0.0)
ss.setdefault("checked_in", False)


def current_weights() -> dict:
    a = ss.answers
    return weights_from_answers({k: IMPORTANCE[a[k]] for k in STEPS})


def current_scores() -> pd.DataFrame:
    w = current_weights()
    return scored(ss.answers["home_fips"], ss.answers["ideal"], tuple(sorted(w.items())))


def home_row() -> pd.Series:
    return counties.loc[counties.fips == ss.answers["home_fips"]].iloc[0]


def fmt(key: str, v) -> str:
    if pd.isna(v):
        return "n/a"
    return {
        "rent": f"${v:,.0f}/mo", "income": f"${v:,.0f}", "unemployment": f"{v:.1f}%",
        "mig_per_1000": f"{v:+.1f}", "temp_gap": f"{v:.1f}°F", "distance": f"{v:,.0f} mi",
        "disasters": f"{v:.0f}", "finance_per_1000": f"{v:.1f}", "young_share": f"{v:.1f}%",
    }[key]


def plot_style(fig: go.Figure, height: int = 380) -> go.Figure:
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color=NAVY, size=13),
        margin=dict(l=10, r=10, t=50, b=10), legend=dict(orientation="h", y=-0.15),
    )
    fig.update_xaxes(gridcolor="rgba(12,45,79,.12)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(12,45,79,.12)", zeroline=False)
    return fig


@st.cache_data
def sound_wav(name: str, pad: int) -> bytes:
    """A sound from sounds.py as WAV bytes. `pad` adds that many silent samples so a
    repeat of the same sound is a new file and the browser plays it again."""
    return sounds.to_wav(np.concatenate([sounds.SOUNDS[name](), np.zeros(pad)]))


def play(name: str | None):
    """Play a sound once, with no player on screen (the player is hidden by CSS)."""
    if not name or not ss.get("sound_on", True):
        return
    ss.sound_n = ss.get("sound_n", 0) + 1
    st.audio(sound_wav(name, ss.sound_n % 50), format="audio/wav", autoplay=True)


def entered(page: str) -> bool:
    """True on the first render of a page after coming from another page."""
    first = ss.get("last_page") != page
    ss.last_page = page
    return first


def weights_table() -> pd.DataFrame:
    w = current_weights()
    return pd.DataFrame({
        "Factor": [f.name for f in FACTORS],
        "Your answer": [ss.answers[f.key] for f in FACTORS],
        "Points (0 to 4)": [IMPORTANCE[ss.answers[f.key]] for f in FACTORS],
        "Weight (% of fit score)": [round(w[f.key] * 100, 1) for f in FACTORS],
    })


# --------------------------------------------------------------- check-in
def flight_banner(prev_pct: float, pct: float, home_code: str, dest: str = "??? · YOUR NEXT HOME") -> str:
    left0, left1 = 4 + prev_pct * 0.86, 4 + pct * 0.86
    anim = f"fly{int(prev_pct)}to{int(pct)}"
    clouds = "".join(
        f'<div class="cloud" style="top:{t}px;width:{w}px;height:{w//3}px;'
        f'animation-duration:{d}s;animation-delay:-{dl}s"></div>'
        for t, w, d, dl in [(14, 120, 38, 5), (40, 80, 30, 18), (100, 150, 46, 30), (24, 60, 26, 9)]
    )
    return f"""
<style>@keyframes {anim} {{ from {{ left: {left0}%; }} to {{ left: {left1}%; }} }}</style>
<div class="sky">{clouds}
  <div class="route"></div>
  <div class="port" style="left:4%">{home_code} · HOME</div>
  <div class="port" style="right:4%">{dest}</div>
  <div class="plane" style="left:{left1}%;animation:{anim} 1.8s ease-in-out both">
    <div class="bob">{PLANE_SVG}</div></div>
</div>"""


def save_and_go(delta: int):
    k = STEPS[ss.step] if ss.step < N_STEPS else None
    if k and delta > 0:
        ss.answers[k] = ss[f"imp_{k}"]
        if k == "distance":
            ss.answers["home_fips"] = ss["home_county"]
        if k == "temp_gap":
            ss.answers["ideal"] = ss["ideal"]
    ss.prev_pct = ss.step / N_STEPS * 100
    old = ss.step
    ss.step = max(0, min(N_STEPS, ss.step + delta))
    if ss.step == N_STEPS:
        ss.checked_in = True
    # One sound per move: engines on the first leg, a pass-by for each answer, touchdown at the end.
    ss.pending_sound = ("touchdown" if ss.step == N_STEPS else "takeoff" if old == 0 and delta > 0
                        else "jet_whoosh" if delta > 0 else "cabin_chime")


def restart():
    ss.prev_pct = 100.0
    ss.step = 0
    ss.pending_sound = "cabin_chime"


def checkin_page():
    st.title("Next Departure")
    st.caption(f"Where should a finance graduate land? Answer {N_STEPS} check-in questions; "
               "your plane flies a little farther to your destination with each one.")
    pct = ss.step / N_STEPS * 100
    dest = (current_scores().iloc[0].label.upper().replace(" COUNTY", "") if ss.step == N_STEPS
            else "??? · YOUR NEXT HOME")
    st.html(flight_banner(ss.prev_pct, pct, home_row().state, dest))
    ss.prev_pct = pct
    entered("checkin")
    play(ss.pop("pending_sound", None))

    if ss.step < N_STEPS:
        f = FACTORS[ss.step]
        with st.container(border=False):
            st.markdown(f"#### Question {ss.step + 1} of {N_STEPS} · {f.name}")
            if f.key == "distance":
                states = sorted(counties.state.unique())
                h = home_row()
                c1, c2 = st.columns(2)
                state = c1.selectbox("Where's home? State", states, index=states.index(h.state))
                opts = counties[counties.state == state].sort_values("county")
                fips_list = opts.fips.tolist()
                c2.selectbox("County", fips_list,
                             index=fips_list.index(h.fips) if h.fips in fips_list else 0,
                             format_func=lambda x: opts.set_index("fips").county[x], key="home_county")
            if f.key == "temp_gap":
                st.slider("Your ideal temperature (°F, monthly average)", 40, 85,
                          value=int(ss.answers["ideal"]), key="ideal")
            st.radio(f.question, list(IMPORTANCE), horizontal=True,
                     index=list(IMPORTANCE).index(ss.answers[f.key]), key=f"imp_{f.key}")
            st.caption(f"Measured as: {f.measures.lower()} ({f.unit}); {f.better} is better.")
            b1, b2, _ = st.columns([1, 1.4, 4])
            b1.button("Back", on_click=save_and_go, args=(-1,), disabled=ss.step == 0,
                      width="stretch")
            last = ss.step == N_STEPS - 1
            b2.button("Land the plane" if last else "Next", type="primary",
                      on_click=save_and_go, args=(1,), width="stretch")
    else:
        top = current_scores().iloc[0]
        st.markdown(f"### You've arrived at: {top.label}")
        st.success(f"Your best fit is **{top.label}**, with a fit score of {top.fit:.1f} out of 100.")
        st.write("Your answers became these weights. Each factor's weight is its points "
                 "divided by the total points.")
        st.dataframe(weights_table(), hide_index=True, width="stretch")
        c1, c2, _ = st.columns([1.4, 1, 3])
        if c1.button("See the departures board", type="primary", width="stretch"):
            st.switch_page(PAGES["departures"])
        c2.button("Fly again", on_click=restart, width="stretch")


# ------------------------------------------------------------- departures
def board_html(top: pd.DataFrame) -> str:
    def flaps(text: str, delay0: int) -> str:
        return "".join(
            f'<span class="flap" style="animation-delay:{delay0 + i * 35}ms">{c if c != " " else "&nbsp;"}</span>'
            for i, c in enumerate(text)
        )
    rows = []
    for i, r in top.iterrows():
        status = "BOARDING" if i == 0 else "ON TIME"
        d = i * 160
        rows.append(
            f"<tr><td>{flaps(f'{r['rank']:>2}', d)}</td>"
            f"<td>{flaps(r.label.upper().replace(' COUNTY', '')[:24].ljust(24), d)}</td>"
            f"<td>{flaps(f'{r.fit:5.1f}', d + 300)}</td>"
            f"<td>{flaps(fmt('rent', r.rent).replace('/mo', ''), d + 400)}</td>"
            f"<td style='font-family:Bebas Neue;font-size:19px;letter-spacing:1.5px;"
            f"color:{'#F0997B' if i == 0 else '#B5D4F4'}'>{status}</td></tr>"
        )
    return (
        '<div class="board"><table><tr><th>Rank</th><th>Destination (county, state)</th>'
        "<th>Fit score (0-100)</th><th>Rent ($/month)</th><th>Status</th></tr>"
        + "".join(rows) + "</table></div>"
    )


def departures_page():
    st.title("Departures")
    if not ss.checked_in:
        st.info("You haven't checked in yet, so this board uses the default answers: home is "
                "Benton County, AR, every factor matters \"Somewhat\", and the ideal temperature is 68°F.")
        if st.button("Check in now", type="primary"):
            st.switch_page(PAGES["checkin"])
    us = current_scores()
    h = home_row()
    # State filter: rank only one state's counties. Fit scores stay the same (they compare each
    # county with every scored county in the U.S.); only the rank is counted within the state.
    ss.setdefault("rank_state", ALL_STATES)
    options = [ALL_STATES] + sorted(us.state.unique(), key=lambda c: STATE_NAMES.get(c, c))
    if ss.rank_state not in options:
        ss.rank_state = ALL_STATES
    c0, _ = st.columns([1.3, 3])
    ss.rank_state = c0.selectbox(
        "Rank within", options, index=options.index(ss.rank_state),
        format_func=lambda c: c if c == ALL_STATES else f"{STATE_NAMES.get(c, c)} ({c})",
        help="Show the ranking for one state only. Fit scores don't change; the rank is counted within the state.")
    filtered = ss.rank_state != ALL_STATES
    if filtered:
        df = us[us.state == ss.rank_state].reset_index(drop=True)
        df.insert(1, "us_rank", df["rank"])
        df["rank"] = range(1, len(df) + 1)
        where = (f"{len(df):,} counties scored in {STATE_NAMES.get(ss.rank_state, ss.rank_state)} "
                 f"(of {len(us):,} in the U.S.)")
    else:
        df = us
        where = f"{len(df):,} counties scored"
    st.caption(f"{where} · flying from {h.county}, {h.state} · ideal temperature {ss.answers['ideal']}°F")
    st.html(board_html(df.head(10)))
    if entered("departures"):
        play("flap_clatter")

    c1, c2 = st.columns([1, 1.5])
    w = weights_table().sort_values("Weight (% of fit score)")
    fig = go.Figure(go.Bar(x=w["Weight (% of fit score)"], y=w["Factor"], orientation="h",
                           marker_color=ACCENT, text=w["Weight (% of fit score)"].map(lambda v: f"{v:.1f}%"),
                           textposition="outside"))
    fig.update_layout(title="Your weights (% of the fit score)", xaxis_title="Weight (%)")
    fig.update_xaxes(range=[0, max(w["Weight (% of fit score)"]) * 1.25])
    c1.plotly_chart(plot_style(fig), width="stretch")

    top = df.head(10)
    routes = go.Figure()
    for _, r in top.iterrows():
        routes.add_trace(go.Scattergeo(lon=[h.lon, r.lon], lat=[h.lat, r.lat], mode="lines",
                                       line=dict(width=1.6, color=ACCENT), hoverinfo="skip", showlegend=False))
    routes.add_trace(go.Scattergeo(
        lon=top.lon, lat=top.lat, mode="markers+text", text=top["rank"].astype(str), textposition="top center",
        marker=dict(size=10, color=ACCENT, line=dict(width=1, color="#FFFFFF")), name=f"Top {len(top)} destinations",
        customdata=np.stack([top.label, top.fit.round(1), top.distance.round(0)], axis=1),
        hovertemplate="%{customdata[0]}<br>Fit score %{customdata[1]} of 100<br>%{customdata[2]} miles from home<extra></extra>"))
    routes.add_trace(go.Scattergeo(lon=[h.lon], lat=[h.lat], mode="markers", name=f"Home: {h.county}, {h.state}",
                                   marker=dict(size=14, color=BLUE, symbol="star")))
    routes.update_geos(scope="usa", projection_type="albers usa", bgcolor="rgba(0,0,0,0)",
                       landcolor="#F7FBFE", subunitcolor="#9DB8D0", showlakes=False)
    routes.update_layout(title=f"Flight routes from home to your top {len(top)} (straight-line)"
                         + (f" in {STATE_NAMES.get(ss.rank_state)}" if filtered else ""))
    c2.plotly_chart(plot_style(routes), width="stretch")

    contrib = go.Figure()
    top_rev = top.iloc[::-1]
    for f in FACTORS:
        contrib.add_trace(go.Bar(y=top_rev.label, x=top_rev[f"pts_{f.key}"], orientation="h", name=f.name,
                                 hovertemplate=f"{f.name}: %{{x:.1f}} points<extra></extra>"))
    contrib.update_layout(barmode="stack", title=f"Where each top-{len(top)} fit score comes from",
                          xaxis_title="Fit score points (weight × factor score, 0-100)")
    st.plotly_chart(plot_style(contrib, 460), width="stretch")

    st.subheader("Full ranking" + (f" · {STATE_NAMES.get(ss.rank_state)}" if filtered else ""))
    n = st.slider("Counties to show", 10, len(df), min(25, len(df)), step=5) if len(df) > 10 else len(df)
    show = df.head(n)
    cols = ({"rank": f"Rank in {ss.rank_state}", "us_rank": "U.S. rank"} if filtered else {"rank": "Rank"}) \
        | {"label": "County", "fit": "Fit score (0-100)"}
    table = show[list(cols)].rename(columns=cols)
    for f in FACTORS:
        decimals = 0 if f.key in ("distance", "rent", "income", "disasters") else 1
        col = show[f.key].round(decimals)
        table[f"{f.name} ({f.unit})"] = col.astype("Int64") if decimals == 0 else col
    st.dataframe(
        table, hide_index=True, width="stretch",
        column_config={
            "Fit score (0-100)": st.column_config.ProgressColumn(format="%.1f", min_value=0, max_value=100),
            "Close to home (miles)": st.column_config.NumberColumn(format="localized"),
            "Low rent ($ per month)": st.column_config.NumberColumn(format="localized"),
            "High local income ($ per year)": st.column_config.NumberColumn(format="localized"),
            "Strong job market (% unemployed)": st.column_config.NumberColumn(format="%.1f"),
            "Where people are moving (net movers per 1,000 residents)": st.column_config.NumberColumn(format="%.1f"),
            "Your kind of weather (°F from your ideal)": st.column_config.NumberColumn(format="%.1f"),
        },
    )


# ---------------------------------------------------------------- compare
def boarding_pass(r: pd.Series, h: pd.Series) -> str:
    cells = "".join(
        f'<div><div class="lbl">{f.name}</div><b>{fmt(f.key, r[f.key])}</b></div>' for f in FACTORS
    )
    return f"""
<div class="pass"><div class="main">
  <div class="lbl">Boarding pass · from {h.county}, {h.state}</div>
  <div class="big">{r.label}</div>
  <div class="lbl" style="margin-top:4px">{r.metro_area if isinstance(r.metro_area, str) else 'Outside any metro or micro area'}
   · population {r.population:,.0f}</div>
  <div class="grid">{cells}</div></div>
  <div class="stub"><div class="lbl">Gate</div><div class="big">{r['rank']}</div>
  <div class="lbl" style="margin-top:8px">Fit score</div><div class="big">{r.fit:.1f}</div></div></div>"""


def compare_page():
    st.title("Compare two destinations")
    entered("compare")
    df = current_scores()
    labels = df.label.tolist()
    c1, c2 = st.columns(2)
    a = c1.selectbox("Destination A", labels, index=0)
    b = c2.selectbox("Destination B", labels, index=1)
    ra, rb = df[df.label == a].iloc[0], df[df.label == b].iloc[0]
    h = home_row()
    c1.html(boarding_pass(ra, h))
    c2.html(boarding_pass(rb, h))

    side = pd.DataFrame({
        "Factor": [f.name for f in FACTORS],
        "Unit": [f.unit for f in FACTORS],
        "Better when": [f.better for f in FACTORS],
        a: [fmt(f.key, ra[f.key]) for f in FACTORS],
        b: [fmt(f.key, rb[f.key]) for f in FACTORS],
        f"{a} score (0-100)": [round(ra[f"pct_{f.key}"], 1) for f in FACTORS],
        f"{b} score (0-100)": [round(rb[f"pct_{f.key}"], 1) for f in FACTORS],
    })
    st.dataframe(side, hide_index=True, width="stretch")

    g1, g2 = st.columns(2)
    bars = go.Figure()
    for r, color in ((ra, ACCENT), (rb, BLUE)):
        bars.add_trace(go.Bar(y=[f.name for f in FACTORS], x=[r[f"pct_{f.key}"] for f in FACTORS],
                              orientation="h", name=r.label, marker_color=color,
                              hovertemplate="%{y}: %{x:.1f} of 100<extra></extra>"))
    bars.update_layout(barmode="group", title="Factor scores side by side",
                       xaxis_title="Factor score (0-100, 100 = best of the scored counties)")
    bars.update_xaxes(range=[0, 100])
    g1.plotly_chart(plot_style(bars, 430), width="stretch")

    temps = go.Figure()
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for r, color in ((ra, ACCENT), (rb, BLUE)):
        temps.add_trace(go.Scatter(x=month_names, y=[r[m] for m in MONTHS], name=r.label,
                                   mode="lines+markers", line=dict(color=color, width=3)))
    temps.add_hline(y=ss.answers["ideal"], line_dash="dash", line_color=NAVY,
                    annotation_text=f"Your ideal, {ss.answers['ideal']}°F")
    temps.update_layout(title="Average monthly temperature, 2015-2024",
                        yaxis_title="Temperature (°F)", xaxis_title="Month")
    g2.plotly_chart(plot_style(temps, 430), width="stretch")


# ------------------------------------------------------------ methodology
def how_page():
    st.title("How this works")
    entered("how")
    all_n = len(counties)
    df = current_scores()
    noise_j = int((df.finance_noise == "J").sum())
    pop_share = df.population.sum() / counties.population.sum() * 100
    zero_fin = int((counties.finance_jobs == 0).sum())
    missing = {c: int(counties[c].isna().sum()) for c in ["rent", "income", "unemployment", "mig_per_1000",
                                                           "t_annual", "finance_per_1000", "young_share"]}

    st.markdown(f"""
### The data
The site starts from one table of all **{all_n:,} U.S. counties and county equivalents** (the Census
Bureau's 2025 county gazetteer, including Puerto Rico). Every source below was downloaded from the
publisher's own website and joined to that table by the five-digit county code (FIPS), kept as text so
that a code such as 05007 keeps its leading zero. NOAA numbers the states in its own order (Arkansas is
03 there and 05 at the Census Bureau), so NOAA's state numbers were translated to Census codes before
the join.
""")
    src = pd.DataFrame({
        "Factor": [f.name for f in FACTORS],
        "What it measures": [f.measures for f in FACTORS],
        "Unit": [f.unit for f in FACTORS],
        "Better when": [f.better for f in FACTORS],
        "Source": [f.source for f in FACTORS],
        "Date": [f.date for f in FACTORS],
    })
    st.dataframe(src, hide_index=True, width="stretch")

    st.markdown(f"""
### How your answers become weights
Each check-in question has five answers, worth points: Not at all = 0, A little = 1, Somewhat = 2,
A lot = 3, Must-have = 4. A factor's **weight** is its points divided by the total points over all {N_STEPS}
factors, so the weights always add up to 100%. If every answer is "Not at all", every factor gets an
equal weight (1/{N_STEPS}). Your current weights:
""")
    st.dataframe(weights_table(), hide_index=True, width="stretch")

    st.markdown(f"""
### How the fit score is computed
1. **Which counties are scored.** A county is scored when it has data for every factor you gave at
   least 1 point. A factor you answered "Not at all" (weight 0) never leaves a county out. With your
   current answers, **{len(df):,} counties** are scored. Answering "Not at all" for low rent, for example,
   adds the many counties Zillow has no rent for.
2. **Factor score.** For each factor, the scored counties that have a value are ranked, and each gets a
   percentile score from 0 to 100: the best county on that factor scores 100 and the worst scores 0
   (score = (rank - 1) / (number of counties - 1) × 100, ties share their average rank). "Better" follows
   the direction in the table above. A county with no value for a weight-0 factor shows "n/a" there.
3. **Two factors depend on you.** *Close to home* is the straight-line (great-circle) distance between
   the center of your home county and the center of each county. *Your kind of weather* is the average,
   over the 12 months, of the gap between that month's 2015-2024 mean temperature and your ideal
   temperature; a smaller gap is better.
4. **Fit score** = the sum over the {N_STEPS} factors of (weight × factor score). It runs from 0 to 100.
   A weight-0 factor adds 0 points. Counties are ranked by fit score; a tie is broken by the larger population.
5. **Ranking within a state.** The Departures page can show one state's counties only. Their fit scores
   do not change (each is still compared with every scored county in the U.S.); the rank is counted
   within the state, and the U.S. rank is shown beside it.

### Caveats
- **Counties left out.** A county is left out when it lacks data for a factor you gave weight to. With
  your current answers {len(df):,} of {all_n:,} counties are ranked, holding {pop_share:.0f}% of the U.S.
  population. With every factor weighted, the rent data is the limit (about 1,390 counties). Missing values:
  rent {missing['rent']:,} (Zillow publishes rents mainly for larger counties), income {missing['income']:,},
  finance jobs {missing['finance_per_1000']:,}, age {missing['young_share']:,},
  unemployment {missing['unemployment']:,}, migration {missing['mig_per_1000']:,}, temperature
  {missing['t_annual']:,}. When rent carries weight, small rural counties are mostly missing.
- **Puerto Rico** (78 municipios) has no population estimate in the Census file and no NOAA temperature.
- **Connecticut** switched from 8 counties to 9 planning regions in 2022. Zillow, the BLS unemployment
  data, and NOAA still use the old counties, so Connecticut's 9 regions are not scored.
- **The District of Columbia** has no NOAA county temperature, and NOAA reports Lexington city, Virginia,
  together with Rockbridge County, so neither is scored.
- **The years differ:** income 2022, unemployment 2023, migration 2024, rent October 2026, temperatures
  2015-2024 averages, disasters January 2015 to December 2026.
- **Disasters** count distinct federal disaster numbers that name the county since 2015. COVID-19
  declarations (incident type Biological) are excluded because they named every county. A count of
  declarations is not the same as risk: declarations depend on damage and on states requesting aid.
- **Rent** is Zillow's smoothed index, and Zillow revises recent months, so the value can change slightly
  between downloads.
- **Percentile scores are relative.** A county scoring 100 on rent is the cheapest of the scored counties,
  not "cheap" in any absolute sense, and a small difference in a raw value can be a large difference in
  score where many counties are bunched together.
- Distances are straight lines between county centers, not driving or flight distances.
- **Finance jobs** are counted where the business is, not where the worker lives, so a county next to a
  big finance center can score low even if many residents commute to finance jobs. County Business
  Patterns adds statistical noise to protect businesses; {noise_j:,} of the scored counties carry the
  "high noise" flag (J). {zero_fin} counties with no finance and insurance business in the file are
  counted as 0 jobs, not as missing.
- **Young professionals** is the share of all residents aged 25 to 34; it says nothing about their jobs
  or incomes, and college towns score high because of graduate students.

### Code and data
The data pipeline is in `scripts/build_county_table.py` and `scripts/build_site_data.py`; the scoring is
in `scoring.py`. The site reads `data_clean/site_counties.csv`. Every file was downloaded on the date
below; the size and SHA-256 fingerprint let anyone confirm they have the same file
([sources_manifest.csv]({REPO}/blob/main/data_clean/sources_manifest.csv), [code]({REPO})).
""")
    man = pd.read_csv(DATA.parent / "sources_manifest.csv")
    man = man[~man.file_name.str.startswith("hmda")]
    st.dataframe(
        man.rename(columns={"file_name": "File", "url": "Downloaded from", "pulled_at": "Downloaded at",
                            "size_bytes": "Size (bytes)", "sha256": "SHA-256", "row_count": "Rows"}),
        hide_index=True, width="stretch",
        column_config={"Downloaded from": st.column_config.LinkColumn(width="large")},
    )


PAGES = {
    "checkin": st.Page(checkin_page, title="Check-in", icon=":material/flight_takeoff:", default=True),
    "departures": st.Page(departures_page, title="Departures", icon=":material/departure_board:",
                          url_path="departures"),
    "compare": st.Page(compare_page, title="Compare", icon=":material/compare_arrows:", url_path="compare"),
    "how": st.Page(how_page, title="How this works", icon=":material/menu_book:", url_path="how-this-works"),
}
page = st.navigation(list(PAGES.values()), position="top")
_, tog = st.columns([6, 1])
tog.toggle("Sound", value=True, key="sound_on", help="Airport sounds: engines, chimes and the board's flaps")
page.run()
