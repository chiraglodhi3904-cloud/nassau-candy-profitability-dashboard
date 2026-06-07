import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Executive Overview",
    page_icon="📊",
    layout="wide"
)

# Same Dark Theme CSS
st.markdown("""
<style>
.stApp{
    background-color:#0E1117;
}
section[data-testid="stSidebar"]{
    background-color:#1A1D29;
}
section[data-testid="stSidebar"] *{
    color:white !important;
}
</style>
""", unsafe_allow_html=True)

df = pd.read_csv(
    "data/feature_engineered_nassau.csv"
)

total_sales = df['Sales'].sum()

total_profit = df['Gross Profit'].sum()

avg_margin = (
    total_profit
    /
    total_sales
) * 100

products = df['Product Name'].nunique()

units = df['Units'].sum()

total_sales = df['Sales'].sum()

total_profit = df['Gross Profit'].sum()

avg_margin = (
    total_profit
    /
    total_sales
) * 100

products = df['Product Name'].nunique()

units = df['Units'].sum()

st.title("📊 Executive Overview")

c1,c2,c3,c4,c5 = st.columns(5)

c1.metric(
    "Revenue",
    f"${total_sales:,.0f}"
)

c2.metric(
    "Profit",
    f"${total_profit:,.0f}"
)

c3.metric(
    "Avg Margin",
    f"{avg_margin:.2f}%"
)

c4.metric(
    "Products",
    products
)

c5.metric(
    "Units Sold",
    f"{units:,.0f}"
)

st.markdown("---")

st.subheader(
    "🎯 Business Health Score"
)

health_score = 88

st.progress(
    health_score/100
)

st.success(
    f"Overall Business Health Score : {health_score}/100"
)

st.markdown("---")

col1,col2 = st.columns(2)

division = (
    df.groupby('Division')
    .agg({
        'Sales':'sum',
        'Gross Profit':'sum'
    })
    .reset_index()
)

fig = px.bar(
    division,
    x='Division',
    y=['Sales','Gross Profit'],
    barmode='group',
    title='Revenue vs Profit by Division'
)

with col1:
    st.plotly_chart(
        fig,
        use_container_width=True
    )

    region = (
    df.groupby('Region')
    ['Gross Profit']
    .sum()
    .reset_index()
)

fig = px.bar(
    region,
    x='Region',
    y='Gross Profit',
    title='Profit by Region'
)

with col2:
    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

st.subheader(
    "📋 Executive Insights"
)

st.info("""
🏆 Four products generate nearly 80% of total revenue.
""")

st.info("""
🍫 Chocolate Division dominates profitability.
""")

st.info("""
🌎 Pacific region contributes highest profit.
""")

st.warning("""
⚠️ Kazookles is the most severe margin risk product.
""")

st.success("""
💎 Hair Toffee and Everlasting Gobstopper are hidden opportunities.
""")

st.markdown("---")

with st.expander(
    "📂 Dataset Overview"
):

    st.write(
        f"Rows : {df.shape[0]}"
    )

    st.write(
        f"Columns : {df.shape[1]}"
    )

    st.write(
        f"Products : {df['Product Name'].nunique()}"
    )

    st.write(
        f"Regions : {df['Region'].nunique()}"
    )

    st.write(
        f"Divisions : {df['Division'].nunique()}"
    )