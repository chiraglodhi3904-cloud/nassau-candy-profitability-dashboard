import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Margin Risk",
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

st.title("⚠️ Margin Risk Analysis")

st.markdown("""
Identify products that threaten overall profitability.
""")

st.markdown("---")

high_risk_count = (
    df['Margin Risk']
    .eq('High Risk')
    .sum()
)

safe_count = (
    df['Margin Risk']
    .eq('Safe')
    .sum()
)

avg_margin = (
    df['Gross Margin %']
    .mean()
)

col1,col2,col3 = st.columns(3)

with col1:
    st.metric(
        "High Risk Records",
        high_risk_count
    )

with col2:
    st.metric(
        "Safe Records",
        safe_count
    )

with col3:
    st.metric(
        "Average Margin %",
        f"{avg_margin:.2f}%"
    )

    st.markdown("---")

st.subheader(
    "💰 Cost vs Revenue Analysis"
)

product_summary = (
    df.groupby('Product Name')
    .agg({
        'Sales':'sum',
        'Cost':'sum',
        'Gross Profit':'sum'
    })
    .reset_index()
)

product_summary['Margin %'] = (
    product_summary['Gross Profit']
    /
    product_summary['Sales']
) * 100

fig = px.scatter(
    product_summary,
    x='Cost',
    y='Sales',
    color='Margin %',
    size='Gross Profit',
    hover_name='Product Name',
    title='Cost vs Revenue'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

st.subheader(
    "🚨 High Risk Products"
)

risk_products = (
    product_summary
    .sort_values(
        'Margin %'
    )
    .head(5)
)

st.dataframe(
    risk_products,
    use_container_width=True
)

st.markdown("---")

st.subheader(
    "📉 Lowest Margin Products"
)

fig = px.bar(
    risk_products,
    x='Product Name',
    y='Margin %',
    color='Margin %',
    title='Lowest Margin Products'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

st.subheader(
    "💵 Repricing Candidates"
)

repricing = product_summary[
    product_summary['Margin %']
    < 50
]

st.dataframe(
    repricing,
    use_container_width=True
)

st.markdown("---")

st.subheader(
    "🧠 Strategic Recommendations"
)

st.error("""
Kazookles requires immediate review due to extremely low margin performance.
""")

st.warning("""
Low-margin products should undergo pricing optimization analysis.
""")

st.info("""
Hidden high-margin products such as Hair Toffee should receive additional marketing support.
""")

st.success("""
Chocolate division products remain the strongest profitability drivers.
""")