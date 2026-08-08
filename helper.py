import os
import pickle
import urllib.parse
import numpy as np
import pandas as pd
import streamlit as st
from sentence_transformers import SentenceTransformer

def has_valid_image_url(row):
    """Checks if Image_URL exists and is valid (not empty, not NaN, and starts with http) in a row."""
    if row is None:
        return False
    url = None
    try:
        if isinstance(row, dict):
            url = row.get("Image_URL")
        else:
            if hasattr(row, "index") and "Image_URL" in row.index:
                url = row["Image_URL"]
            elif hasattr(row, "columns") and "Image_URL" in row.columns:
                url = row["Image_URL"]
            elif hasattr(row, "get"):
                url = row.get("Image_URL")
            elif "Image_URL" in row:
                url = row["Image_URL"]
    except Exception:
        pass
    if pd.isna(url) or not url or not isinstance(url, str) or not url.strip().startswith("http"):
        return False
    return True

def get_image_url(row):
    """Safely extracts Image_URL from a row (Series, dict, or object). Returns a fallback if missing or empty."""
    default_fallback = "https://images.unsplash.com/photo-1469854523086-cc02fe5d8800?auto=format&fit=crop&w=800&q=80"
    
    if row is None:
        return default_fallback
        
    url = None
    try:
        if isinstance(row, dict):
            url = row.get("Image_URL")
        else:
            # Check if 'Image_URL' in index/columns of Series/DataFrame
            if hasattr(row, "index") and "Image_URL" in row.index:
                url = row["Image_URL"]
            elif hasattr(row, "columns") and "Image_URL" in row.columns:
                url = row["Image_URL"]
            elif hasattr(row, "get"):
                url = row.get("Image_URL")
            elif "Image_URL" in row:
                url = row["Image_URL"]
    except Exception:
        pass
                
    if pd.isna(url) or not url or not isinstance(url, str) or not url.strip().startswith("http"):
        # If missing or invalid, try to generate a dynamic placeholder based on place & city
        place_name = "India"
        city_name = "Tourism"
        if isinstance(row, dict):
            place_name = row.get("Place", "India")
            city_name = row.get("City", "Tourism")
        else:
            try:
                if hasattr(row, "index") and "Place" in row.index:
                    place_name = row["Place"]
                elif hasattr(row, "get"):
                    place_name = row.get("Place", "India")
                elif "Place" in row:
                    place_name = row["Place"]
            except Exception:
                pass
                
            try:
                if hasattr(row, "index") and "City" in row.index:
                    city_name = row["City"]
                elif hasattr(row, "get"):
                    city_name = row.get("City", "Tourism")
                elif "City" in row:
                    city_name = row["City"]
            except Exception:
                pass
                
        if place_name:
            query_place = urllib.parse.quote(str(place_name))
            query_city = urllib.parse.quote(str(city_name))
            return f"https://images.unsplash.com/photo-1469854523086-cc02fe5d8800?auto=format&fit=crop&w=800&q=80&q=tourism,{query_place},{query_city}"
        return default_fallback
        
    return url.strip()

def get_google_images_link(place_name, city_name=""):
    """Generates a Google Images search URL for the given place name and city name."""
    query_str = f"{place_name}"
    if city_name:
        query_str += f" {city_name}"
    query_str += " tourism"
    query = urllib.parse.quote(query_str)
    return f"https://www.google.com/search?tbm=isch&q={query}"

def get_local_food_recommendations(state_name):
    """Returns local food specialties based on the state name."""
    state_foods = {
        "Rajasthan": ["Dal Baati Churma", "Gatte ki Sabzi", "Pyaz Kachori", "Laal Maas"],
        "Goa": ["Goan Fish Curry", "Bebinca", "Pork Vindaloo", "Goan Fish Recheado"],
        "Maharashtra": ["Vada Pav", "Pav Bhaji", "Misal Pav", "Puran Poli"],
        "Karnataka": ["Bisi Bele Bath", "Mysore Pak", "Ragi Mudde", "Coorg Pandi Curry"],
        "Kerala": ["Appam with Stew", "Karimeen Pollichathu", "Malabar Parotta", "Kerala Sadya"],
        "Tamil Nadu": ["Dosa", "Idli & Sambar", "Chettinad Chicken", "Filter Coffee"],
        "Delhi": ["Chole Bhature", "Butter Chicken", "Aloo Chaat", "Paranthas"],
        "Uttar Pradesh": ["Tunday Kababi", "Agra Peta", "Malai Yo", "Kachori Sabzi"],
        "Jammu & Kashmir": ["Rogan Josh", "Kahwa Tea", "Yakhni", "Matsgand"],
        "Ladakh": ["Thukpa", "Skyu", "Momos", "Butter Tea"],
        "West Bengal": ["Roshogolla", "Machher Jhol", "Luchi Alur Dom", "Sandesh"],
        "Himachal Pradesh": ["Siddu", "Madra", "Dhaam", "Tudkiya Bhath"],
        "Uttarakhand": ["Kafuli", "Aloo ke Gutke", "Bal Mithai", "Dubuk"],
        "Telangana": ["Hyderabadi Biryani", "Haleem", "Double ka Meetha", "Qubani ka Meetha"],
        "Gujarat": ["Dhokla", "Thepla", "Khandvi", "Undhiyu"],
        "Punjab": ["Sarson ka Saag & Makki ki Roti", "Amritsari Kulcha", "Lassi"],
        "Odisha": ["Chhena Poda", "Dalma", "Rasabali", "Pakhala Bhata"],
        "Assam": ["Masor Tenga", "Khaar", "Duck Meat Curry", "Pitha"],
        "Sikkim": ["Momos", "Thukpa", "Phagshapa", "Gundruk"]
    }
    return state_foods.get(state_name, ["Butter Chicken", "Masala Dosa", "Paneer Tikka", "Gulab Jamun"])

def get_packing_checklist(categories):
    """Generates a packing checklist based on the category types in the trip."""
    checklist = ["Comfortable footwear", "ID card & copies", "First-aid kit", "Mobile charger & power bank"]
    cats = {c.lower() for c in categories}
    if "nature" in cats or "adventure" in cats:
        checklist.extend(["Trekking shoes", "Insect repellent", "Reusable water bottle", "Sunscreen & sunglasses", "Rain jacket or umbrella"])
    if "historical" in cats or "cultural" in cats:
        checklist.extend(["Camera", "Hat/Cap", "Guidebooks/Maps", "Modest clothing for heritage sites"])
    if "religious" in cats:
        checklist.extend(["Modest/Conservative clothing", "Slip-on shoes", "Headscarf or handkerchief"])
    if "shopping" in cats or "food" in cats:
        checklist.extend(["Eco-friendly shopping bags", "Hand sanitizer", "Tissues/Wet wipes", "Small cash denominations"])
    return list(dict.fromkeys(checklist)) # Remove duplicates

def get_emergency_info():
    """Returns emergency contact details."""
    return {
        "National Emergency Number": "112",
        "Police Helpline": "100 / 112",
        "Ambulance / Medical": "108 / 102",
        "Tourist Helpline (Ministry of Tourism)": "1363 (24/7 toll-free, multi-lingual)",
        "Women Helpline": "1091"
    }


# Upgraded custom CSS for modern, premium, colorful tourism-themed UI
CUSTOM_CSS = """
<style>
    /* Global Styles & Animations */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Smooth page fade-in animation */
    .stApp {
        background: radial-gradient(circle at top right, #1e293b, #0b0f19);
        animation: fadeIn 0.8s ease-out;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Header Style */
    .app-title {
        font-size: 3.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #2dd4bf 0%, #06b6d4 50%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        letter-spacing: -0.02em;
    }
    .app-subtitle {
        font-size: 1.2rem;
        color: #94a3b8;
        margin-bottom: 2.2rem;
        font-weight: 300;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0b0f19 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    section[data-testid="stSidebar"] div[class*="stSidebarUserContent"] {
        padding-top: 2rem;
    }
    
    /* Premium Travel Cards */
    .travel-card {
        background: rgba(17, 24, 39, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        overflow: hidden;
        margin-bottom: 24px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        display: flex;
        flex-direction: column;
    }
    .travel-card:hover {
        transform: translateY(-5px) scale(1.01);
        border-color: rgba(45, 212, 191, 0.4);
        box-shadow: 0 15px 35px rgba(20, 184, 166, 0.15);
    }
    .travel-card-img {
        width: 100%;
        height: 180px;
        object-fit: cover;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }
    .travel-card-body {
        padding: 20px;
        flex-grow: 1;
    }
    .travel-card-title {
        font-size: 1.35rem;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 8px;
        line-height: 1.3;
    }
    
    /* Glassmorphic Cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 18px;
        padding: 24px;
        margin-bottom: 24px;
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .glass-card:hover {
        border-color: rgba(20, 184, 166, 0.3);
        box-shadow: 0 10px 30px rgba(20, 184, 166, 0.05);
    }
    
    /* Timeline styles for itinerary */
    .timeline-card {
        background: rgba(17, 24, 39, 0.4);
        border-left: 4px solid #14b8a6;
        border-radius: 0 16px 16px 0;
        padding: 16px 20px;
        margin-bottom: 16px;
        border-top: 1px solid rgba(255, 255, 255, 0.03);
        border-right: 1px solid rgba(255, 255, 255, 0.03);
        border-bottom: 1px solid rgba(255, 255, 255, 0.03);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
        transition: transform 0.2s ease;
    }
    .timeline-card:hover {
        transform: translateX(4px);
        background: rgba(17, 24, 39, 0.5);
    }
    
    .timeline-time-col {
        font-weight: 800;
        color: #2dd4bf;
        font-size: 0.95rem;
        letter-spacing: 0.05em;
        min-width: 90px;
    }
    
    /* Custom Tags */
    .custom-tag {
        display: inline-block;
        background: rgba(45, 212, 191, 0.12);
        color: #2dd4bf;
        border: 1px solid rgba(45, 212, 191, 0.25);
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 8px;
        margin-bottom: 8px;
    }
    .custom-tag-sec {
        display: inline-block;
        background: rgba(249, 115, 22, 0.12);
        color: #ffedd5;
        border: 1px solid rgba(249, 115, 22, 0.25);
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 8px;
        margin-bottom: 8px;
    }
    
    /* Metrics Box */
    .metric-value {
        font-size: 2.3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff 0%, #cbd5e1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .metric-label {
        color: #94a3b8;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
        margin-bottom: 4px;
    }
    
    /* Interactive Streamlit Tabs Custom Styling */
    div[data-testid="stTabs"] button[data-baseweb="tab"] {
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        color: #94a3b8 !important;
        background-color: transparent !important;
        border: none !important;
        padding: 14px 28px !important;
        transition: all 0.3s ease !important;
        border-bottom: 2px solid transparent !important;
    }
    div[data-testid="stTabs"] button[data-baseweb="tab"]:hover {
        color: #2dd4bf !important;
    }
    div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {
        color: #2dd4bf !important;
        border-bottom: 2px solid #2dd4bf !important;
        background-color: rgba(45, 212, 191, 0.05) !important;
        border-radius: 8px 8px 0 0 !important;
    }
    
    /* Divider Layout */
    .gradient-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(45, 212, 191, 0.4), transparent);
        margin: 28px 0;
    }
</style>
"""

def init_session_state():
    """Initializes the Streamlit session state fields to default values."""
    defaults = {
        "interests": "",
        "travel_style": "Solo",
        "number_of_people": 1,
        "budget": 30000.0,
        "days": 3,
        "city": "All Cities",
        "plan_generated": False,
        "recommended_destinations": None,
        "itinerary": None,
        "selected_hotel": None,
        "hotel_recommendations": None,
        "nearby_attractions": None,
        "budget_breakdown": None,
        "match_scores": None
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

def inject_styles():
    """Injects custom CSS styles into the Streamlit page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

@st.cache_data
def load_tourism_data():
    """Loads the tourism dataset."""
    return pd.read_csv("data/tourism_dataset.csv")

@st.cache_data
def load_hotel_data():
    """Loads the hotel dataset."""
    return pd.read_csv("data/hotel_dataset.csv")

@st.cache_data
def load_nearby_attractions():
    """Loads the nearby attractions dataset."""
    return pd.read_csv("data/nearby_attractions.csv")

@st.cache_resource
def load_embeddings_and_metadata():
    """Loads precomputed embeddings and metadata."""
    embeddings = np.load("data/tourism_embeddings.npy")
    with open("data/tourism_metadata.pkl", "rb") as f:
        metadata_df = pickle.load(f)
    return embeddings, metadata_df

@st.cache_resource
def load_embedding_model():
    """Loads the SentenceTransformers model."""
    return SentenceTransformer("all-MiniLM-L6-v2")

def check_data_files():
    """Checks if all required data files exist."""
    required_files = [
        "data/tourism_dataset.csv",
        "data/hotel_dataset.csv",
        "data/nearby_attractions.csv",
        "data/tourism_embeddings.npy",
        "data/tourism_metadata.pkl"
    ]
    return all(os.path.exists(f) for f in required_files)
