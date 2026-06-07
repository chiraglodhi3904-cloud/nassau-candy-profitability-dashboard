import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Division Analysis",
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

st.title("🏭 Division & Region Analysis")

st.markdown("""
Analyze profitability performance across divisions and regions.
""")

st.markdown("---")

division_summary = (
    df.groupby('Division')
    .agg({
        'Sales':'sum',
        'Gross Profit':'sum'
    })
    .reset_index()
)

col1, col2 = st.columns(2)

fig = px.bar(
    division_summary,
    x='Division',
    y='Sales',
    title='Revenue by Division',
    color='Division'
)

with col1:
    st.plotly_chart(
        fig,
        use_container_width=True
    )

    fig = px.bar(
    division_summary,
    x='Division',
    y='Gross Profit',
    title='Profit by Division',
    color='Division'
)

with col2:
    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

st.subheader("📊 Division Margin Comparison")

division_summary['Margin %'] = (
    division_summary['Gross Profit']
    /
    division_summary['Sales']
) * 100

fig = px.bar(
    division_summary,
    x='Division',
    y='Margin %',
    color='Division',
    title='Margin % by Division'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

st.subheader("🌎 Regional Profitability") 

region_summary = (
    df.groupby('Region')
    .agg({
        'Sales':'sum',
        'Gross Profit':'sum'
    })
    .reset_index()
)

fig = px.bar(
    region_summary,
    x='Region',
    y='Gross Profit',
    color='Region',
    title='Profit by Region'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

st.subheader("📋 Division Performance Table")

st.dataframe(
    division_summary.style.format({
        'Sales':'${:,.2f}',
        'Gross Profit':'${:,.2f}',
        'Margin %':'{:.2f}%'
    }),
    use_container_width=True
)

st.markdown("---")

st.subheader("🧠 Management Insights")

st.success("""
🍫 Chocolate division is the dominant revenue and profit driver.

📈 Chocolate division maintains strong margins while contributing the majority of company revenue.

🌎 Pacific region generates the highest profit contribution.

⚠️ Other division shows weaker financial efficiency compared to Chocolate.

🎯 Business profitability is highly concentrated in a limited set of products and divisions.
""")