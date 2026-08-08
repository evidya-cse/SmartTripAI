import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.helper import init_session_state, inject_styles

# Page configurations
st.set_page_config(
    page_title="Budget Estimator - SmartTrip AI",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize state and inject custom CSS
init_session_state()
inject_styles()

# Sidebar branding
st.sidebar.markdown(
    """
    <div style='text-align: center; margin-bottom: 20px;'>
        <h2 style='color: #2dd4bf; font-weight: 800; margin-bottom: 0;'>SmartTrip AI</h2>
        <span style='color: #64748b; font-size: 0.85rem;'>Intelligent Tourism Planner</span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<h1 class='app-title'>Budget Analyzer 💳</h1>", unsafe_allow_html=True)
st.markdown("<p class='app-subtitle'>Review the financial summary of your generated trip, including hotel fees, entrance cost, food, and emergency reserves.</p>", unsafe_allow_html=True)

# Safety check
if not st.session_state["plan_generated"]:
    st.warning("⚠️ No trip plan has been generated yet. Please go to the Home page to specify your interests and generate a plan.")
    if st.button("✈️ Go to Home Page", type="primary"):
        st.switch_page("pages/1_Home.py")
    st.stop()

# Retrieve state values
breakdown = st.session_state["budget_breakdown"]
user_budget_limit = st.session_state["budget"]
days = st.session_state["days"]
selected_hotel = st.session_state["selected_hotel"]

# Cost terms
hotel_cost = breakdown["Hotel_Cost"]
travel_cost = breakdown["Travel_Cost"]
entry_fees = breakdown["Entry_Fees"]
food_cost = breakdown["Food_Cost"]
misc_cost = breakdown["Misc_Cost"]
total_estimated = breakdown["Total_Estimated"]
within_budget = breakdown["Within_Budget"]

variance = user_budget_limit - total_estimated
abs_variance = abs(variance)

# Within vs Over Budget visual banner
if within_budget:
    st.markdown(
        f"""
        <div class='glass-card' style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(45, 212, 191, 0.15) 100%); border-color: rgba(16, 185, 129, 0.3);'>
            <h3 style='color: #34d399; margin-top: 0; display: flex; align-items: center;'>🎉 Within Budget!</h3>
            <p style='color: #cbd5e1; margin-bottom: 0;'>
                Fantastic! Your estimated trip cost is <b>₹{total_estimated:,.2f}</b>, which is <b>₹{abs_variance:,.2f}</b> under your set limit of ₹{user_budget_limit:,.2f}. 
                You are ready to proceed with your booking!
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.markdown(
        f"""
        <div class='glass-card' style='background: linear-gradient(135deg, rgba(239, 68, 68, 0.15) 0%, rgba(249, 115, 22, 0.15) 100%); border-color: rgba(239, 68, 68, 0.3);'>
            <h3 style='color: #f87171; margin-top: 0;'>⚠️ Over Budget!</h3>
            <p style='color: #cbd5e1;'>
                Your estimated trip cost of <b>₹{total_estimated:,.2f}</b> exceeds your target limit of ₹{user_budget_limit:,.2f} by <b>₹{abs_variance:,.2f}</b>.
            </p>
            <h4 style='color: #fdba74; margin-top: 10px; margin-bottom: 5px; font-size: 0.95rem;'>💡 Tips to reduce your cost:</h4>
            <ul style='color: #cbd5e1; margin-top: 0; font-size: 0.9rem; line-height: 1.5; padding-left: 20px;'>
                <li>Navigate to the <b>Hotels</b> tab and choose a lower-priced budget accommodation.</li>
                <li>Consider shortening your trip duration on the <b>Home</b> page.</li>
                <li>Substitute some premium/adventure attractions with free nature or cultural destinations.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# Metrics Grid
col_m1, col_m2, col_m3, col_m4 = st.columns(4)

number_of_people = breakdown.get("Number_Of_People", 1)

with col_m1:
    st.markdown(
        f"""
        <div class='glass-card' style='text-align: center; border-bottom: 3px solid #64748b;'>
            <div class='metric-label'>Your Target Limit</div>
            <div class='metric-value' style='color: #94a3b8;'>₹{user_budget_limit:,.2f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col_m2:
    st.markdown(
        f"""
        <div class='glass-card' style='text-align: center; border-bottom: 3px solid #64748b;'>
            <div class='metric-label'>Number of People</div>
            <div class='metric-value' style='color: #94a3b8;'>{number_of_people}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col_m3:
    st.markdown(
        f"""
        <div class='glass-card' style='text-align: center; border-bottom: 3px solid #64748b;'>
            <div class='metric-label'>Cost Per Person</div>
            <div class='metric-value' style='color: #94a3b8;'>₹{(total_estimated / number_of_people):,.2f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col_m4:
    color_val = "#2dd4bf" if within_budget else "#f87171"
    st.markdown(
        f"""
        <div class='glass-card' style='text-align: center; border-bottom: 3px solid {color_val};'>
            <div class='metric-label'>Estimated Total</div>
            <div class='metric-value' style='color: {color_val};'>₹{total_estimated:,.2f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Charts Section: Pie Chart & Gauge Chart
st.markdown("<br>", unsafe_allow_html=True)
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 🍰 Cost Allocation Breakdown")
    
    cost_data = pd.DataFrame({
        "Category": ["Lodging (Hotel)", "Transportation", "Attraction Fees", "Food & Meals", "Emergency Buffer (15%)"],
        "Cost": [hotel_cost, travel_cost, entry_fees, food_cost, misc_cost]
    })
    
    fig_pie = px.pie(
        cost_data, 
        values='Cost', 
        names='Category',
        color_discrete_sequence=['#2dd4bf', '#06b6d4', '#3b82f6', '#8b5cf6', '#64748b'],
        template='plotly_dark'
    )
    
    fig_pie.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=10, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5)
    )
    st.plotly_chart(fig_pie, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col_chart2:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 🧭 Budget Utilization Gauge")
    
    max_range = max(user_budget_limit, total_estimated) * 1.25
    
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=total_estimated,
        domain={'x': [0, 1], 'y': [0, 1]},
        gauge={
            'axis': {'range': [None, max_range], 'tickwidth': 1, 'tickcolor': "#f8fafc"},
            'bar': {'color': '#2dd4bf'},
            'bgcolor': 'rgba(0,0,0,0)',
            'borderwidth': 2,
            'bordercolor': '#475569',
            'steps': [
                {'range': [0, user_budget_limit * 0.8], 'color': 'rgba(16, 185, 129, 0.15)'},
                {'range': [user_budget_limit * 0.8, user_budget_limit], 'color': 'rgba(245, 158, 11, 0.15)'},
                {'range': [user_budget_limit, max_range], 'color': 'rgba(239, 68, 68, 0.15)'}
            ],
            'threshold': {
                'line': {'color': "#ef4444", 'width': 4},
                'thickness': 0.75,
                'value': user_budget_limit
            }
        }
    ))
    
    fig_gauge.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': "#f8fafc", 'family': "sans-serif"},
        margin=dict(l=10, r=10, t=10, b=10)
    )
    st.plotly_chart(fig_gauge, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
