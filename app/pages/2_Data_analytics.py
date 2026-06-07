import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Data Analytics",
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

st.title("🍫 Product Analytics")

product = st.selectbox(
    "Select Product",
    ["All"] +
    sorted(
        df['Product Name']
        .unique()
        .tolist()
    )
)

filtered_df = df.copy()

if product != "All":

    filtered_df = filtered_df[
        filtered_df['Product Name']
        == product
    ]
col1, col2 = st.columns(2)

# Revenue Leaders

revenue_leaders = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig = px.bar(
    revenue_leaders,
    orientation='h',
    title='Top Revenue Products'
)

with col1:
    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Profit Leaders

profit_leaders = (
    df.groupby('Product Name')['Gross Profit']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig = px.bar(
    profit_leaders,
    orientation='h',
    title='Top Profit Products'
)

with col2:
    st.plotly_chart(
        fig,
        use_container_width=True
    )
    product_summary = (
    df.groupby('Product Name')
    .agg({
        'Sales':'sum',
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
    x='Sales',
    y='Gross Profit',
    size='Margin %',
    color='Margin %',
    hover_name='Product Name',
    title='Revenue vs Profit Analysis'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader(
    "🏆 Product Leaderboard"
)

leaderboard = (
    product_summary
    .sort_values(
        'Gross Profit',
        ascending=False
    )
)

st.dataframe(
    leaderboard,
    use_container_width=True
)

st.subheader(
    "💎 Hidden Opportunities"
)

hidden = product_summary[
    (
        product_summary['Margin %']
        > 70
    )
]

st.dataframe(
    hidden,
    use_container_width=True
)

st.subheader(
    "📋 Key Findings"
)

st.success("""
🏆 Wonka product family dominates revenue generation.

📈 Highest revenue products are also the highest profit contributors.

💎 Hair Toffee and Everlasting Gobstopper have excellent margins but low sales.

⚠️ Several low-margin products dilute portfolio efficiency.

🎯 Product portfolio follows strong Pareto concentration behavior.
""")