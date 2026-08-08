import streamlit as st
import pandas as pd
import plotly.express as px
from utils.helper import init_session_state, inject_styles, check_data_files, load_tourism_data, load_hotel_data, get_image_url, get_google_images_link

# Page configurations
st.set_page_config(
    page_title="SmartTrip AI - Intelligent Tourism Planner",
    page_icon="✈️",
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

# Main Page Layout
st.markdown("<h1 class='app-title'>SmartTrip AI 🗺️</h1>", unsafe_allow_html=True)
st.markdown("<p class='app-subtitle'>Your ultimate AI-powered companion for discovering travel destinations, hotels, and custom schedules.</p>", unsafe_allow_html=True)

# Safety check
if not check_data_files():
    st.warning("⏳ SmartTrip AI is initializing datasets and downloading neural models. This may take up to 2-3 minutes on the first startup. Please refresh in a moment...")
    st.info("System status: Generating synthetic datasets (2,000+ places, 3,000+ hotels, 5,000+ attractions) and precomputing SentenceTransformer embeddings...")
    st.stop()

# Data is ready, load it
try:
    tourism_df = load_tourism_data()
    hotel_df = load_hotel_data()
except Exception as e:
    st.error(f"Error loading datasets: {e}")
    st.stop()

# Welcome Banner Hero
st.markdown(
    f"""
    <div class='glass-card' style='background: linear-gradient(135deg, rgba(45, 212, 191, 0.18) 0%, rgba(6, 182, 212, 0.18) 100%); border-color: rgba(45, 212, 191, 0.3);'>
        <h2 style='color: #2dd4bf; margin-top: 0; font-weight: 700;'>Welcome to the Next Generation of Travel Planning!</h2>
        <p style='color: #cbd5e1; font-size: 1.1rem; line-height: 1.6;'>
            SmartTrip AI uses state-of-the-art Natural Language Processing (SentenceTransformers) to match your unique interests 
            with over <b>2,025 destinations</b>, recommends matching hotels from our <b>3,150+ property list</b>, schedules nearby 
            cafes and shopping areas from a <b>6,075+ attractions catalog</b>, and prepares optimized itineraries and budgets in seconds.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# Preview Carousel of beautiful Indian destinations
st.write("### 📸 Explore Popular Destinations")
col_img1, col_img2, col_img3 = st.columns(3)

# Select three diverse categories
nature_sample = tourism_df[tourism_df['Category'] == 'Nature'].iloc[0]
hist_sample = tourism_df[tourism_df['Category'] == 'Historical'].iloc[1]
rel_sample = tourism_df[tourism_df['Category'] == 'Religious'].iloc[2]

samples = [nature_sample, hist_sample, rel_sample]
cols = [col_img1, col_img2, col_img3]

for col, sample in zip(cols, samples):
    img_url = get_image_url(sample)
    g_link = get_google_images_link(sample.get('Place', 'tourism'))
    with col:
        st.markdown(
            f"""
            <div class='travel-card'>
                <img src='{img_url}' class='travel-card-img'>
                <div class='travel-card-body'>
                    <div class='travel-card-title'>{sample.get('Place', 'Destination')}</div>
                    <div style='color:#94a3b8; font-size:0.85rem; margin-bottom:8px;'>📍 {sample.get('City', 'City')}, {sample.get('State', 'State')}</div>
                    <div>
                        <span class='custom-tag'>{sample.get('Category', 'Travel')}</span>
                        <span class='custom-tag-sec'>⭐ {sample.get('Rating', '4.5')}</span>
                    </div>
                    <div style='margin-top: 12px; text-align: center;'>
                        <a href='{g_link}' target='_blank' style='color: #2dd4bf; text-decoration: none; font-size: 0.85rem; font-weight: 500; border: 1px solid rgba(45, 212, 191, 0.3); padding: 4px 12px; border-radius: 12px; background: rgba(45, 212, 191, 0.05); transition: background 0.2s;'>🖼️ View Photos</a>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


st.markdown("<div class='gradient-divider'></div>", unsafe_allow_html=True)

# Overview Metrics Grid
st.subheader("📊 System Architecture Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f"""
        <div class='glass-card' style='text-align: center; border-left: 4px solid #2dd4bf;'>
            <div class='metric-label'>Indexed Destinations</div>
            <div class='metric-value'>{len(tourism_df):,}</div>
            <div style='color: #10b981; font-size: 0.85rem; margin-top: 5px;'>↑ 100% Neural Indexed</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class='glass-card' style='text-align: center; border-left: 4px solid #3b82f6;'>
            <div class='metric-label'>Cities Covered</div>
            <div class='metric-value'>{tourism_df['City'].nunique()}</div>
            <div style='color: #10b981; font-size: 0.85rem; margin-top: 5px;'>Across 20 states</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class='glass-card' style='text-align: center; border-left: 4px solid #ff007f;'>
            <div class='metric-label'>Premium Lodging</div>
            <div class='metric-value'>{len(hotel_df):,}</div>
            <div style='color: #10b981; font-size: 0.85rem; margin-top: 5px;'>1-Star to 5-Star luxury</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        """
        <div class='glass-card' style='text-align: center; border-left: 4px solid #f59e0b;'>
            <div class='metric-label'>Local Points</div>
            <div class='metric-value'>6,075</div>
            <div style='color: #10b981; font-size: 0.85rem; margin-top: 5px;'>Dining, markets & transit</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Interactive Charts
st.markdown("<br>", unsafe_allow_html=True)
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 🏷️ Destinations by Category")
    category_counts = tourism_df['Category'].value_counts().reset_index()
    category_counts.columns = ['Category', 'Count']
    fig = px.bar(
        category_counts, 
        x='Category', 
        y='Count',
        color='Count',
        color_continuous_scale='Teal',
        template='plotly_dark'
    )
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)')
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with chart_col2:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 🏨 Hotel Ratings Distribution")
    fig = px.histogram(
        hotel_df, 
        x='Hotel_Rating', 
        nbins=20,
        color_discrete_sequence=['#06b6d4'],
        template='plotly_dark'
    )
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(title='Hotel Rating', showgrid=False),
        yaxis=dict(title='Count', showgrid=True, gridcolor='rgba(255,255,255,0.05)')
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Call to Action
st.markdown("<div class='gradient-divider'></div>", unsafe_allow_html=True)
st.markdown(
    """
    <div style='text-align: center; margin-top: 30px; margin-bottom: 40px;'>
        <h3 style='color: #f8fafc; font-weight: 600;'>Ready to build your personalized AI travel schedule?</h3>
        <p style='color: #94a3b8;'>Click below to open the planner tool and specify your interest, style, and budget.</p>
    </div>
    """,
    unsafe_allow_html=True
)

col_b1, col_b2, col_b3 = st.columns([1, 1.5, 1])
with col_b2:
    if st.button("✈️ Plan Your Trip Now!", use_container_width=True, type="primary"):
        st.switch_page("pages/1_Home.py")
