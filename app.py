import streamlit as st
import pandas as pd
import mysql.connector
from sklearn.ensemble import RandomForestRegressor
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="PredictiStock AI", page_icon="📦", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
.stApp { background: #0b1120; }
.main { background: #0b1120; }
section[data-testid="stSidebar"] { background: #111827; border-right: 1px solid #1f2937; }
section[data-testid="stSidebar"] * { color: #e5e7eb; }
.main-title { font-size: 42px; font-weight: 800; color: #f8fafc; margin-bottom: 5px; }
.subtitle { color: #94a3b8; font-size: 16px; margin-bottom: 30px; }
.section-title { font-size: 23px; font-weight: 700; color: #f1f5f9; margin-top: 25px; margin-bottom: 15px; }
.kpi-card { background: linear-gradient(145deg, #111827, #172033); border: 1px solid #243047; border-radius: 18px; padding: 22px; min-height: 145px; box-shadow: 0 8px 25px rgba(0,0,0,0.20); }
.kpi-title { color: #94a3b8; font-size: 14px; font-weight: 600; margin-bottom: 12px; }
.kpi-value { color: #f8fafc; font-size: 32px; font-weight: 800; }
.kpi-icon { font-size: 24px; margin-bottom: 8px; }
.info-box { background: #111827; border: 1px solid #263449; border-radius: 16px; padding: 20px; margin-top: 15px; }
.prediction-box { background: linear-gradient(135deg, #064e3b, #065f46); border: 1px solid #10b981; border-radius: 20px; padding: 30px; text-align: center; min-height: 250px; display: flex; flex-direction: column; justify-content: center; box-shadow: 0 10px 30px rgba(16,185,129,0.15); }
.prediction-label { color: #a7f3d0; font-size: 15px; font-weight: 600; }
.prediction-number { color: #ffffff; font-size: 52px; font-weight: 900; margin: 8px 0; }
.prediction-text { color: #d1fae5; font-size: 14px; }
.alert-card-high { background: rgba(16, 185, 129, 0.1); border-left: 5px solid #10b981; padding: 15px; border-radius: 8px; margin-bottom: 10px; }
.alert-card-dead { background: rgba(239, 68, 68, 0.1); border-left: 5px solid #ef4444; padding: 15px; border-radius: 8px; margin-bottom: 10px; }
.alert-card-stable { background: rgba(59, 130, 246, 0.1); border-left: 5px solid #3b82f6; padding: 15px; border-radius: 8px; margin-bottom: 10px; }
div.stButton > button { width: 100%; border-radius: 12px; border: none; background: #10b981; color: white; font-size: 16px; font-weight: 700; padding: 12px; transition: 0.3s; }
div.stButton > button:hover { background: #059669; transform: translateY(-2px); box-shadow: 0 8px 20px rgba(16,185,129,0.25); }
div[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { background: transparent; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="predictistock")
        query = "SELECT total_amount AS units_sold, (total_amount * 2.5) AS required_stock FROM sales"
        df = pd.read_sql(query, conn)
        conn.close()
        return df
    except Exception:
        return pd.DataFrame({"units_sold": [10, 15, 20, 25, 30, 35, 40, 50, 60, 70, 80, 90, 100], "required_stock": [28, 42, 55, 75, 88, 100, 115, 140, 165, 190, 215, 240, 265]})

@st.cache_data
def load_product_insights():
    return pd.DataFrame({
        "Product": ["Samsung Galaxy", "Mechanical Keyboard", "HP ProBook", "Wired Mouse", "Smart Watch"],
        "Current_Sales": [180, 45, 120, 8, 85],
        "Trend_Percent": [35.5, -2.0, 15.0, -45.0, 5.0]
    })

df = load_data()
insights_df = load_product_insights()

st.markdown('<div class="main-title">📦 PredictiStock AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart inventory analytics, demand forecasting & stock health platform</div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ⚙️ Forecast Center")
    st.markdown("Configure your scenario and let the AI estimate the required inventory.")
    st.markdown("---")
    product_name = st.selectbox("📱 Product Category", ["Samsung Galaxy", "Mechanical Keyboard", "HP ProBook"])
    units_sold_input = st.number_input("📊 Current Units Sold", min_value=1, max_value=1000, value=50, step=1)
    st.markdown("")
    predict_button = st.button("🚀 Generate Forecast")
    st.markdown("---")
    st.markdown("### 🤖 Model Information")
    st.caption("Algorithm: Random Forest Regressor")
    st.caption("Purpose: Inventory Demand Prediction")

total_sales = df["units_sold"].sum()
avg_sales = df["units_sold"].mean()
max_sales = df["units_sold"].max()
records_count = len(df)

st.markdown('<div class="section-title">📊 Business Overview</div>', unsafe_allow_html=True)
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1: st.markdown(f'<div class="kpi-card"><div class="kpi-icon">💰</div><div class="kpi-title">TOTAL UNITS SOLD</div><div class="kpi-value">{total_sales:,}</div></div>', unsafe_allow_html=True)
with kpi2: st.markdown(f'<div class="kpi-card"><div class="kpi-icon">⚡</div><div class="kpi-title">AVERAGE SALES</div><div class="kpi-value">{avg_sales:.1f}</div></div>', unsafe_allow_html=True)
with kpi3: st.markdown(f'<div class="kpi-card"><div class="kpi-icon">🔥</div><div class="kpi-title">PEAK SALE</div><div class="kpi-value">{max_sales}</div></div>', unsafe_allow_html=True)
with kpi4: st.markdown(f'<div class="kpi-card"><div class="kpi-icon">📁</div><div class="kpi-title">DATA RECORDS</div><div class="kpi-value">{records_count}</div></div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">🧠 AI Inventory Insights & Alerts</div>', unsafe_allow_html=True)
insight_col1, insight_col2 = st.columns([1.5, 1])

with insight_col1:
    for _, row in insights_df.iterrows():
        if row['Trend_Percent'] > 20:
            st.markdown(f'<div class="alert-card-high"><h4 style="color:#10b981; margin:0;">🌟 High Demand: {row["Product"]}</h4><p style="color:#a7f3d0; margin:0;">Sales are up by {row["Trend_Percent"]}%. Consider scaling up inventory immediately.</p></div>', unsafe_allow_html=True)
        elif row['Trend_Percent'] < -20 or row['Current_Sales'] < 10:
            st.markdown(f'<div class="alert-card-dead"><h4 style="color:#ef4444; margin:0;">⚠️ Dead Stock Alert: {row["Product"]}</h4><p style="color:#fca5a5; margin:0;">Sales dropped by {row["Trend_Percent"]}%. Halt restocks and consider discounting.</p></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="alert-card-stable"><h4 style="color:#3b82f6; margin:0;">⚖️ Stable: {row["Product"]}</h4><p style="color:#bfdbfe; margin:0;">Consistent sales. Maintain standard inventory levels.</p></div>', unsafe_allow_html=True)

with insight_col2:
    fig_pie = px.pie(insights_df, values='Current_Sales', names='Product', title="Sales Distribution by Product", hole=0.4, color_discrete_sequence=px.colors.sequential.Tealgrn)
    fig_pie.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#e5e7eb", margin=dict(t=30, b=0, l=0, r=0))
    st.plotly_chart(fig_pie, use_container_width=True)

st.markdown('<div class="section-title">📈 Sales Intelligence</div>', unsafe_allow_html=True)
chart1, chart2 = st.columns(2)

with chart1:
    fig_bar = px.bar(df, y="units_sold", title="Sales Volume Distribution", labels={"units_sold": "Units Sold", "index": "Record"})
    fig_bar.update_layout(height=420, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#e5e7eb", title_font_size=20, xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#1f2937"))
    fig_bar.update_traces(marker_color='#10b981')
    st.plotly_chart(fig_bar, use_container_width=True)

with chart2:
    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(x=list(range(1, len(df) + 1)), y=df["units_sold"], mode="lines+markers", name="Sales", line=dict(width=3, color='#3b82f6'), marker=dict(size=7)))
    fig_line.update_layout(title="Sequential Sales Trend", height=420, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#e5e7eb", title_font_size=20, xaxis=dict(title="Sales Record", showgrid=False), yaxis=dict(title="Units Sold", gridcolor="#1f2937"), showlegend=False)
    st.plotly_chart(fig_line, use_container_width=True)

@st.cache_resource
def train_model(X_train, y_train):
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    return rf_model

X = df[["units_sold"]]
y = df["required_stock"]
model = train_model(X, y)

st.markdown('<div class="section-title">🤖 AI Demand Forecast</div>', unsafe_allow_html=True)
forecast_left, forecast_right = st.columns([1, 1])

with forecast_left:
    st.markdown('<div class="info-box"><h3 style="color:#f8fafc;">Inventory Scenario</h3><p style="color:#94a3b8;">The Random Forest model analyzes the relationship between sales volume and required inventory.</p></div>', unsafe_allow_html=True)
    st.write("")
    st.write(f"**Selected Product:** {product_name}")
    st.write(f"**Current Sales:** {units_sold_input} units")

with forecast_right:
    if predict_button:
        input_data = pd.DataFrame({"units_sold": [units_sold_input]})
        prediction = int(model.predict(input_data)[0])
        st.markdown(f'<div class="prediction-box"><div class="prediction-label">AI FORECAST</div><div class="prediction-number">{prediction}</div><div class="prediction-text">Estimated inventory for {product_name}</div></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="prediction-box"><div class="prediction-label">AI FORECAST</div><div class="prediction-number">—</div><div class="prediction-text">Configure your scenario and generate a forecast</div></div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">🗃️ Sales Dataset</div>', unsafe_allow_html=True)
with st.expander("View Raw Sales Data"):
    st.dataframe(df, use_container_width=True, hide_index=True)

st.markdown("---ا")
st.markdown('<div style="text-align:center; color:#64748b; padding:15px; font-size:13px;">PredictiStock AI • Inventory Intelligence Dashboard<br>Powered by Python • Streamlit • MySQL • Scikit-Learn</div>', unsafe_allow_html=True)
