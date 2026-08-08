import streamlit as st
import pandas as pd
import numpy as np
import pydeck as pdk
import hashlib
from utils.helper import init_session_state, inject_styles, load_nearby_attractions, get_image_url, get_google_images_link, has_valid_image_url

# Page configurations
st.set_page_config(
    page_title="Nearby Attractions - SmartTrip AI",
    page_icon="🗺️",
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

st.markdown("<h1 class='app-title'>Nearby Attractions Explorer 🔍</h1>", unsafe_allow_html=True)
st.markdown("<p class='app-subtitle'>Discover local dining, shopping spots, viewpoints, and transit points near your scheduled stops.</p>", unsafe_allow_html=True)

# Safety check
if not st.session_state["plan_generated"]:
    st.warning("⚠️ No trip plan has been generated yet. Please go to the Home page to specify your interests and generate a plan.")
    if st.button("✈️ Go to Home Page", type="primary"):
        st.switch_page("pages/1_Home.py")
    st.stop()

# Retrieve values
top_destinations = st.session_state["recommended_destinations"]
attractions_df = load_nearby_attractions()

selected_places = top_destinations["Place"].tolist()

# Dropdown selection for the attraction to inspect
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
place_choice = st.selectbox(
    "📍 Select Scheduled Place to Explore Surrounding Attractions",
    selected_places,
    help="Select a place from your itinerary to view local options within a 5 KM radius."
)
st.markdown("</div>", unsafe_allow_html=True)

# Filter attractions for selection
place_info = top_destinations[top_destinations["Place"] == place_choice].iloc[0]
local_attrs = attractions_df[attractions_df["Nearby_Place"] == place_choice]

if len(local_attrs) == 0:
    st.info("No recorded nearby attractions found for this destination.")
    st.stop()

# Split Layout
col_list, col_map = st.columns([1.2, 1])

# Color coding lookup for nearby categories
CATEGORY_COLORS = {
    "Food & Dining": [239, 68, 68],
    "Shopping": [236, 72, 153],
    "Local Market": [245, 158, 11],
    "Activity": [168, 85, 247],
    "Viewpoint": [34, 197, 94],
    "Transit": [100, 116, 139]
}

with col_list:
    st.write(f"### 📍 Surrounds of *{place_choice}*")
    st.markdown(f"**City:** {place_info['City']} | **State:** {place_info['State']} | **Category:** {place_info['Category']}")
    
    g_link = get_google_images_link(place_choice, place_info.get("City", ""))
    st.link_button("🖼️ View Photos", g_link, use_container_width=True)
    
    cats = local_attrs["Category"].unique()
    for cat in sorted(cats):
        cat_df = local_attrs[local_attrs["Category"] == cat].sort_values(by="Rating", ascending=False)
        st.write(f"#### {cat}")
        
        for idx, row in cat_df.iterrows():
            st.markdown(
                f"""
                <div class='timeline-card' style='border-left-color: #f59e0b; padding: 12px 18px;'>
                    <div style='display: flex; justify-content: space-between;'>
                        <strong style='color: #f8fafc;'>{row['Attraction_Name']}</strong>
                        <span style='color: #2dd4bf; font-weight: 600;'>⭐ {row['Rating']}</span>
                    </div>
                    <div style='display: flex; justify-content: space-between; font-size: 0.85rem; color: #94a3b8; margin-top: 4px;'>
                        <span>🏃 Distance: {row['Distance_KM']} KM</span>
                        <span class='custom-tag' style='margin: 0; background: rgba(20, 184, 166, 0.1);'>{row['Category']}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

with col_map:
    st.write("### 📍 Local Proximity Map")
    
    # Coordinates offsets
    map_rows = []
    map_rows.append({
        "Name": place_choice,
        "lat": place_info["Latitude"],
        "lon": place_info["Longitude"],
        "Category": "Primary Attraction",
        "Rating": place_info["Rating"],
        "r": 45,
        "g": 212,
        "b": 191,
        "size": 150
    })
    
    for idx, row in local_attrs.iterrows():
        hash_val = int(hashlib.md5(row["Attraction_Name"].encode('utf-8')).hexdigest(), 16)
        angle = (hash_val % 360) * (np.pi / 180.0)
        
        dist_km = row["Distance_KM"]
        lat_offset = (dist_km / 111.0) * np.cos(angle)
        lon_offset = (dist_km / (111.0 * np.cos(place_info["Latitude"] * np.pi / 180.0))) * np.sin(angle)
        
        attr_lat = place_info["Latitude"] + lat_offset
        attr_lon = place_info["Longitude"] + lon_offset
        
        cat_name = row["Category"]
        rgb = CATEGORY_COLORS.get(cat_name, [14, 184, 166])
        
        map_rows.append({
            "Name": row["Attraction_Name"],
            "lat": attr_lat,
            "lon": attr_lon,
            "Category": cat_name,
            "Rating": row["Rating"],
            "r": rgb[0],
            "g": rgb[1],
            "b": rgb[2],
            "size": 80
        })
        
    map_df = pd.DataFrame(map_rows)
    
    center_lat = place_info["Latitude"]
    center_lon = place_info["Longitude"]
    
    layer = pdk.Layer(
        "ScatterplotLayer",
        map_df,
        get_position=["lon", "lat"],
        get_color=["r", "g", "b", 220],
        get_radius="size",
        radius_scale=1.5,
        pickable=True,
        auto_highlight=True
    )
    
    view_state = pdk.ViewState(
        latitude=center_lat,
        longitude=center_lon,
        zoom=14.0,
        pitch=0
    )
    
    r = pdk.Deck(
        layers=[layer],
        initial_view_state=view_state,
        tooltip={
            "html": "<b>{Name}</b><br/>Category: {Category}<br/>Rating: ⭐ {Rating}",
            "style": {"backgroundColor": "#1e293b", "color": "#f8fafc", "border": "1px solid rgba(255,255,255,0.08)", "borderRadius": "8px"}
        }
    )
    
    st.pydeck_chart(r)
    
    # Legend
    st.markdown("#### 🗺️ Map Legend")
    legend_html = "<div style='display: flex; flex-wrap: wrap; gap: 15px; font-size: 0.85rem;'>"
    legend_html += f"<div style='display: flex; align-items: center;'><div style='width: 12px; height: 12px; border-radius: 50%; background-color: rgb(45, 212, 191); margin-right: 6px;'></div><span style='color:#f8fafc;'>Primary Destination</span></div>"
    for cat, rgb in CATEGORY_COLORS.items():
        legend_html += f"<div style='display: flex; align-items: center;'><div style='width: 12px; height: 12px; border-radius: 50%; background-color: rgb({rgb[0]},{rgb[1]},{rgb[2]}); margin-right: 6px;'></div><span style='color:#f8fafc;'>{cat}</span></div>"
    legend_html += "</div>"
    st.markdown(legend_html, unsafe_allow_html=True)
