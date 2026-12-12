import io
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ----------------------------- Page setup ------------------------------------
st.set_page_config(
    page_title="Unilever PLC | Financial Analysis 2023–2025",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#073B5C"
BLUE = "#087EAB"
TEAL = "#00A6A6"
GREEN = "#55A630"
PALE = "#EAF5F7"
DARK = "#183642"

st.markdown(
    f"""
    <style>
      /* App background and default readable typography */
      .stApp {{ background: linear-gradient(180deg, #F5FAFC 0%, #FFFFFF 48%); }}
      [data-testid="stAppViewContainer"] {{ background: transparent; }}
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"],
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] p,
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] h1,
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] h2,
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] h3,
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] h4,
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] li,
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] strong,
      [data-testid="stAppViewContainer"] label {{
        color: {DARK} !important;
      }}
      [data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"],
      [data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"] p {{
        color: #49636D !important;
      }}

      /* Sidebar: keep all navigation and supporting text readable */
      [data-testid="stSidebar"] {{ background: {NAVY}; }}
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span,
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"],
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p,
      [data-testid="stSidebar"] label {{
        color: #FFFFFF !important;
      }}
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{
        color: #D5E8F0 !important;
      }}

      /* Hero banner: stronger selector overrides Streamlit markdown defaults */
      .hero {{
        padding: 1.45rem 1.7rem;
        border-radius: 18px;
        color: #FFFFFF;
        background: linear-gradient(115deg, {NAVY}, {BLUE}, {TEAL});
        margin-bottom: 1rem;
      }}
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] .hero h1 {{
        color: #FFFFFF !important;
        font-size: 2rem;
        margin: 0 0 .35rem 0;
      }}
      [data-testid="stAppViewContainer"] [data-testid="stMarkdownContainer"] .hero p {{
        color: #FFFFFF !important;
        margin: 0;
      }}
      .section-note {{ color: #49636D !important; font-size: .94rem; }}

      /* Streamlit info cards used for Course, Company and Study Period */
      [data-testid="stAlert"] {{
        background: #EAF5F7 !important;
        border: 1px solid #C8E2E8 !important;
        border-left: 4px solid {TEAL} !important;
        border-radius: 12px !important;
      }}
      [data-testid="stAlert"] [data-testid="stMarkdownContainer"],
      [data-testid="stAlert"] [data-testid="stMarkdownContainer"] p,
      [data-testid="stAlert"] [data-testid="stMarkdownContainer"] strong {{
        color: {DARK} !important;
      }}
      [data-testid="stAlert"] svg {{
        color: {BLUE} !important;
        fill: {BLUE} !important;
      }}

      /* KPI metric cards */
      div[data-testid="stMetric"] {{
        background: #FFFFFF;
        border: 1px solid #DCE9ED;
        border-radius: 14px;
        padding: 14px 16px;
        box-shadow: 0 2px 8px rgba(7,59,92,.05);
      }}
      div[data-testid="stMetric"] label,
      div[data-testid="stMetric"] [data-testid="stMetricLabel"],
      div[data-testid="stMetric"] [data-testid="stMetricValue"],
      div[data-testid="stMetric"] [data-testid="stMetricDelta"] {{
        color: {DARK} !important;
      }}

      /* Section headings */
      [data-testid="stAppViewContainer"] h1,
      [data-testid="stAppViewContainer"] h2,
      [data-testid="stAppViewContainer"] h3 {{
        color: {NAVY} !important;
      }}

      /* Group member cards */
      .member-card {{
        background: #FFFFFF;
        color: {DARK} !important;
        border-left: 4px solid {TEAL};
        border-radius: 9px;
        padding: 12px 14px;
        margin: 6px 0;
        border-top: 1px solid #E3EEF1;
        border-right: 1px solid #E3EEF1;
        border-bottom: 1px solid #E3EEF1;
      }}
      .member-card b {{ color: {DARK} !important; }}
      .member-card .small-muted {{ color: #49636D !important; font-size: .85rem; }}
    </style>
    """,
    unsafe_allow_html=True,
)


DATA_FILE = Path(__file__).with_name("unilever_financial_dataset.csv")

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)
    numeric = ["Revenue", "Operating Profit", "Net Profit", "Cost of Sales",
               "Selling & Administrative Expenses"]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="raise")
    df["Year"] = pd.to_numeric(df["Year"], errors="raise").astype(int)
    df = df.sort_values("Year").reset_index(drop=True)
    df["Operating Costs"] = df["Revenue"] - df["Operating Profit"]
    df["Operating Margin (%)"] = df["Operating Profit"] / df["Revenue"] * 100
    df["Net Profit Margin (%)"] = df["Net Profit"] / df["Revenue"] * 100
    for col in numeric + ["Operating Costs"]:
        df[f"{col} Growth (%)"] = df[col].pct_change() * 100
    return df

try:
    data = load_data()
except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.info("Keep unilever_financial_dataset.csv in the same folder as app.py.")
    st.stop()

latest = data.iloc[-1]
previous = data.iloc[-2] if len(data) > 1 else None
money_cols = ["Revenue", "Operating Profit", "Net Profit", "Cost of Sales",
              "Selling & Administrative Expenses", "Operating Costs"]

def euro_m(value):
    return f"€{value:,.0f}m"

def pct(value):
    return f"{value:.2f}%"

# ------------------------------- Sidebar ------------------------------------
st.sidebar.title("📊 Unilever Analysis")
st.sidebar.caption("Python in Business • 2023–2025")
section = st.sidebar.radio(
    "Navigate dashboard",
    ["Overview", "Financial performance", "Margins & growth", "Dataset",
     "Methodology & findings", "Limitations & references"],
)
st.sidebar.divider()
st.sidebar.caption("Amounts are in EUR million unless stated otherwise.")
st.sidebar.caption("Source data: figures supplied for this research project.")

# -------------------------------- Header ------------------------------------
st.markdown(
    """
    <div class="hero">
      <h1>An Analysis of Revenue, Operating Costs, and Net Profit Trends</h1>
      <p style="color:#FFFFFF !important;">Unilever PLC | 2023–2025 · Python in Business research project</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if section == "Overview":
    st.header("Project overview")
    st.write(
        "This dashboard examines the supplied three-year financial dataset for "
        "Unilever PLC. It presents revenue, operating costs, operating profit, "
        "net profit, and profitability margins to support a concise comparison "
        "of performance from 2023 to 2025."
    )
    st.markdown("**Project details**")
    def render_detail_card(label, value):
        card_html = f"""
        <div style="
            background-color: #EAF5F7;
            border: 1px solid #C8E2E8;
            border-left: 5px solid #00A6A6;
            border-radius: 12px;
            padding: 18px 20px;
            min-height: 112px;
            box-sizing: border-box;
            color: #183642;
        ">
            <div style="
                color: #087EAB;
                font-size: 0.92rem;
                font-weight: 700;
                margin-bottom: 12px;
            ">{label}</div>
            <div style="
                color: #183642;
                font-size: 1.12rem;
                font-weight: 600;
            ">{value}</div>
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        render_detail_card("Course", "Python in Business")
    with c2:
        render_detail_card("Company", "Unilever PLC")
    with c3:
        render_detail_card("Study period", "2023–2025")
    st.markdown("**Instructor**")
    st.write("Shadekul Islam Shovo, Lecturer")
    st.subheader("Group members")
    members = [
        ("Mahbubur Rahman Mahim", "252-58-037"),
        ("Isha Hossain", "252-58-022"),
        ("Rishad Rahman", "252-58-044"),
        ("Adiba Hossain", "252-58-019"),
    ]
    cols = st.columns(2)
    for i, (name, student_id) in enumerate(members):
        with cols[i % 2]:
            st.markdown(
                f'<div class="member-card"><b>{name}</b><br>'
                f'<span class="small-muted">Student ID: {student_id}</span></div>',
                unsafe_allow_html=True,
            )
    st.divider()
    st.subheader("Latest-year financial snapshot (2025)")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Revenue", euro_m(latest["Revenue"]))
    k2.metric("Operating profit", euro_m(latest["Operating Profit"]))
    k3.metric("Net profit", euro_m(latest["Net Profit"]))
    k4.metric("Operating costs*", euro_m(latest["Operating Costs"]))
    st.caption("*Operating costs are calculated as Revenue − Operating Profit.")
    st.markdown(
        '<p class="section-note">Use the navigation menu to explore trends, '
        'margins, growth rates, the source dataset, and the research approach.</p>',
        unsafe_allow_html=True,
    )

elif section == "Financial performance":
    st.header("Financial performance")
    st.write("Annual values in EUR million, using the supplied dataset and the stated operating-cost calculation.")
    fig = go.Figure()
    for col, color in [
        ("Revenue", BLUE), ("Operating Profit", TEAL), ("Net Profit", GREEN)
    ]:
        fig.add_trace(go.Bar(name=col, x=data["Year"].astype(str), y=data[col],
                             marker_color=color))
    fig.update_layout(
        barmode="group", template="plotly_white", height=430,
        xaxis_title="Year", yaxis_title="EUR million",
        legend_title="", margin=dict(l=10, r=10, t=30, b=10),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Operating cost and expense components")
    cost_fig = go.Figure()
    for col, color in [
        ("Operating Costs", NAVY),
        ("Cost of Sales", BLUE),
        ("Selling & Administrative Expenses", TEAL),
    ]:
        cost_fig.add_trace(go.Bar(name=col, x=data["Year"].astype(str),
                                  y=data[col], marker_color=color))
    cost_fig.update_layout(
        barmode="group", template="plotly_white", height=420,
        xaxis_title="Year", yaxis_title="EUR million", legend_title="",
        margin=dict(l=10, r=10, t=25, b=10),
    )
    st.plotly_chart(cost_fig, use_container_width=True)
    st.caption(
        "Operating Costs are a derived total (Revenue − Operating Profit). "
        "Cost of Sales and Selling & Administrative Expenses are displayed "
        "separately as supplied; they are not added to create Operating Costs."
    )

    st.subheader("Year-wise financial comparison")
    display = data[["Year"] + money_cols].copy()
    st.dataframe(display.style.format({c: "{:,.0f}" for c in money_cols}),
                 use_container_width=True, hide_index=True)

elif section == "Margins & growth":
    st.header("Profitability margins")
    margin_fig = go.Figure()
    margin_fig.add_trace(go.Scatter(
        x=data["Year"], y=data["Operating Margin (%)"], name="Operating margin",
        mode="lines+markers", line=dict(color=BLUE, width=3),
    ))
    margin_fig.add_trace(go.Scatter(
        x=data["Year"], y=data["Net Profit Margin (%)"], name="Net profit margin",
        mode="lines+markers", line=dict(color=GREEN, width=3),
    ))
    margin_fig.update_layout(
        template="plotly_white", height=420, xaxis_title="Year",
        yaxis_title="Margin (%)", hovermode="x unified",
        margin=dict(l=10, r=10, t=25, b=10),
    )
    st.plotly_chart(margin_fig, use_container_width=True)
    m1, m2 = st.columns(2)
    m1.metric("2025 operating margin", pct(latest["Operating Margin (%)"]))
    m2.metric("2025 net profit margin", pct(latest["Net Profit Margin (%)"]))
    st.caption("Operating margin = Operating Profit ÷ Revenue × 100. "
               "Net profit margin = Net Profit ÷ Revenue × 100.")

    st.subheader("Year-wise growth rates")
    growth_cols = [f"{c} Growth (%)" for c in
                   ["Revenue", "Operating Profit", "Net Profit", "Operating Costs"]]
    growth = data[["Year"] + growth_cols].copy()
    growth.columns = ["Year", "Revenue growth (%)", "Operating profit growth (%)",
                      "Net profit growth (%)", "Operating costs growth (%)"]
    st.dataframe(
        growth.style.format({c: "{:+.2f}%" for c in growth.columns if c != "Year"},
                            na_rep="—"),
        use_container_width=True, hide_index=True,
    )
    st.caption("Growth = (current-year value ÷ previous-year value − 1) × 100. "
               "2023 is shown as — because 2022 data was not provided.")

elif section == "Dataset":
    st.header("Source dataset")
    st.write("The table below contains the supplied figures plus calculated analytical fields.")
    show = st.toggle("Include calculated margins and growth rates", value=True)
    if show:
        table = data.copy()
    else:
        table = data[["Year", "Revenue", "Operating Profit", "Net Profit",
                      "Cost of Sales", "Selling & Administrative Expenses"]].copy()
    st.dataframe(table, use_container_width=True, hide_index=True)
    csv_bytes = data.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇ Download complete dataset (CSV)",
        data=csv_bytes,
        file_name="unilever_financial_analysis_2023_2025.csv",
        mime="text/csv",
        use_container_width=False,
    )
    st.caption("Original supplied data file: unilever_financial_dataset.csv")

elif section == "Methodology & findings":
    st.header("Research methodology")
    st.markdown("""
    1. **Data input:** use the three annual observations supplied for 2023, 2024, and 2025.
    2. **Data preparation:** load the CSV with Pandas, convert financial columns to numeric values, and sort by year.
    3. **Derived operating costs:** calculate Operating Costs = Revenue − Operating Profit.
    4. **Profitability ratios:** calculate Operating Margin = Operating Profit ÷ Revenue × 100 and Net Profit Margin = Net Profit ÷ Revenue × 100.
    5. **Growth analysis:** calculate year-on-year percentage change for financial measures. The first year has no prior-year comparison.
    6. **Presentation:** use Plotly charts and Streamlit components to make the comparisons interactive.
    """)
    st.header("Key findings from the supplied figures")
    rev_change = (data.iloc[-1]["Revenue"] / data.iloc[0]["Revenue"] - 1) * 100
    op_change = (data.iloc[-1]["Operating Profit"] / data.iloc[0]["Operating Profit"] - 1) * 100
    net_change = (data.iloc[-1]["Net Profit"] / data.iloc[0]["Net Profit"] - 1) * 100
    op_cost_change = (data.iloc[-1]["Operating Costs"] / data.iloc[0]["Operating Costs"] - 1) * 100
    st.markdown(f"""
    - Revenue changed by **{rev_change:+.2f}%** from 2023 to 2025.
    - Operating profit changed by **{op_change:+.2f}%** over the same period.
    - Net profit changed by **{net_change:+.2f}%** over the same period.
    - Derived operating costs changed by **{op_cost_change:+.2f}%** from 2023 to 2025.
    - Revenue reached its highest supplied value in **{int(data.loc[data['Revenue'].idxmax(), 'Year'])}**.
    - Operating profit reached its highest supplied value in **{int(data.loc[data['Operating Profit'].idxmax(), 'Year'])}**.
    """)
    st.markdown(
        """
        <div style="background:#EAF5F7; border:1px solid #C8E2E8; "
        "border-left:5px solid #00A6A6; border-radius:12px; "
        "padding:16px 18px; margin:12px 0 20px 0; "
        "color:#183642 !important;">
          <div style="font-weight:700; color:#087EAB !important; "
          "margin-bottom:6px;">Interpretation note</div>
          <div style="color:#183642 !important;">
            Interpretation should consider both the direction and scale of changes.
            The dataset alone does not explain the business reasons behind them.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.header("Conclusion")
    st.write(
        "Across 2023–2025, the supplied figures show that revenue, operating "
        "profit, and net profit did not move in identical ways. The margin and "
        "growth calculations provide a compact view of profitability and change. "
        "A fuller assessment would require additional years, cash-flow information, "
        "segment data, and contextual information from company disclosures."
    )

elif section == "Limitations & references":
    st.header("Limitations")
    st.markdown("""
    - The analysis covers only three annual observations, so it cannot establish a long-term trend.
    - Only the figures supplied for this project are used; the dashboard does not independently verify or amend them.
    - No 2022 figures are provided, so 2023 year-on-year growth is unavailable.
    - Operating Costs are defined for this project as Revenue minus Operating Profit. This is a derived measure and should not be assumed to match every company's reported expense classification.
    - The supplied Cost of Sales and Selling & Administrative Expenses are shown separately and are not assumed to reconcile to the derived Operating Costs.
    - Inflation, foreign-exchange movements, acquisitions, disposals, exceptional items, and segment-level performance are not analysed.
    """)
    st.header("Future research")
    st.markdown("""
    - Extend the dataset to a longer period and validate each figure against the relevant annual report.
    - Add cash flow, assets, liabilities, and return ratios.
    - Compare Unilever with selected competitors using consistently defined measures.
    - Analyse business groups, geographic markets, and the impact of exceptional items.
    """)
    st.header("References")
    st.markdown(
        "- Unilever PLC official website: [Annual reports and accounts](https://www.unilever.com/investors/annual-report-and-accounts/)\n"
        "- Financial dataset: figures supplied in the Python in Business research project (2023–2025)."
    )
    st.caption("The annual-report link is provided for source verification and further research; "
               "the dashboard's calculations use only the dataset supplied with this project.")

st.divider()
st.caption("Python in Business • Unilever PLC financial analysis • 2023–2025")
