import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Pareto Analysis",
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

st.title("📈 Pareto Analysis")

st.markdown("""
Analyze business concentration using the 80/20 principle.
""")

st.markdown("---")

revenue_pareto = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(
        ascending=False
    )
    .reset_index()
)

revenue_pareto['Cum Revenue'] = (
    revenue_pareto['Sales']
    .cumsum()
)

revenue_pareto['Cum Revenue %'] = (
    revenue_pareto['Cum Revenue']
    /
    revenue_pareto['Sales'].sum()
) * 100

import plotly.graph_objects as go

fig = go.Figure()

fig.add_trace(
    go.Bar(
        x=revenue_pareto['Product Name'],
        y=revenue_pareto['Sales'],
        name='Revenue'
    )
)

fig.add_trace(
    go.Scatter(
        x=revenue_pareto['Product Name'],
        y=revenue_pareto['Cum Revenue %'],
        name='Cumulative %',
        yaxis='y2'
    )
)

fig.update_layout(
    title='Revenue Pareto Analysis',
    yaxis2=dict(
        overlaying='y',
        side='right'
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

revenue_80 = revenue_pareto[
    revenue_pareto['Cum Revenue %']
    <= 80
]

st.subheader(
    "💰 Products Generating 80% Revenue"
)

st.dataframe(
    revenue_80,
    use_container_width=True
)

profit_pareto = (
    df.groupby('Product Name')
    ['Gross Profit']
    .sum()
    .sort_values(
        ascending=False
    )
    .reset_index()
)

profit_pareto['Cum Profit'] = (
    profit_pareto['Gross Profit']
    .cumsum()
)

profit_pareto['Cum Profit %'] = (
    profit_pareto['Cum Profit']
    /
    profit_pareto['Gross Profit'].sum()
) * 100

fig = go.Figure()

fig.add_trace(
    go.Bar(
        x=profit_pareto['Product Name'],
        y=profit_pareto['Gross Profit'],
        name='Profit'
    )
)

fig.add_trace(
    go.Scatter(
        x=profit_pareto['Product Name'],
        y=profit_pareto['Cum Profit %'],
        name='Cumulative %',
        yaxis='y2'
    )
)

fig.update_layout(
    title='Profit Pareto Analysis',
    yaxis2=dict(
        overlaying='y',
        side='right'
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

profit_80 = profit_pareto[
    profit_pareto['Cum Profit %']
    <= 80
]

st.subheader(
    "🏆 Products Generating 80% Profit"
)

st.dataframe(
    profit_80,
    use_container_width=True
)

st.markdown("---")

st.subheader(
    "⚠️ Concentration Risk Assessment"
)

top_revenue_products = len(revenue_80)

top_profit_products = len(profit_80)

col1,col2 = st.columns(2)

with col1:
    st.metric(
        "Products Driving 80% Revenue",
        top_revenue_products
    )

with col2:
    st.metric(
        "Products Driving 80% Profit",
        top_profit_products
    )
    st.markdown("---")

st.subheader(
    "🧠 Strategic Insights"
)

st.warning("""
Only four products contribute approximately 80% of total revenue.

The business exhibits significant concentration risk.

A disruption in top-performing products could materially impact profitability.

Diversification opportunities should be explored.

Hidden high-margin products can reduce dependency on the core Wonka portfolio.
""")