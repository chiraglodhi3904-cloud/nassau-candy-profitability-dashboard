import streamlit as st

st.set_page_config(
    page_title="Nassau Candy Dashboard",
    page_icon="🍫",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background-color:#0E1117;
}

section[data-testid="stSidebar"] {
    background-color:#1A1D29;
}

section[data-testid="stSidebar"] * {
    color:white !important;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.title("🍫 Nassau Candy")

st.sidebar.info(
    "Product Line Profitability & Margin Performance Analysis"
)

st.title(
    "🍫 Nassau Candy Product Profitability Dashboard"
)

st.subheader(
    "Product Line Profitability & Margin Performance Analysis"
)

st.markdown("---")

col1,col2,col3 = st.columns(3)

with col1:
    st.info("""
📊 Executive Overview

• Business KPIs

• Division Performance

• Regional Insights
""")

with col2:
    st.info("""
🍫 Product Analytics

• Revenue Leaders

• Profit Leaders

• Hidden Opportunities
""")

with col3:
    st.info("""
📈 Pareto Analysis

• 80/20 Rule

• Revenue Concentration

• Profit Concentration
""")

st.markdown("---")

st.success(
    "This dashboard helps identify high-performing products, profitability drivers, margin risks and business opportunities within Nassau Candy's portfolio."
)

st.markdown("---")

st.caption(
    "Developed by Chirag Verma | Machine Learning Internship Project"
)