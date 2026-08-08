import streamlit as st
from utils.helper import init_session_state, inject_styles

# Page configurations
st.set_page_config(
    page_title="About Project - SmartTrip AI",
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

st.markdown("<h1 class='app-title'>About the Capstone Project ✈️</h1>", unsafe_allow_html=True)
st.markdown("<p class='app-subtitle'>Technical documentation, system architecture, core algorithms, and project scope.</p>", unsafe_allow_html=True)

col_left, col_right = st.columns([1.2, 1])

with col_left:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 📝 Project Overview")
    st.markdown(
        """
        **SmartTrip AI** is an intelligent tourism recommendation and automated scheduling system designed as a university-level final capstone project. 
        It demonstrates the application of AI and Semantic Search in the hospitality and travel industries.
        
        Travelers face significant choice overload when planning trips. Traditional platforms rely on rigid keyword searches or basic category filters. 
        **SmartTrip AI** bridges this gap by enabling natural language interest expressions, mapping user queries to a vector space containing thousands of tourist destinations.
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 🧠 Neural Recommendation Engine & Mathematical Formulation")
    st.markdown(
        r"""
        #### 1. Semantic Embedding Space
        We utilize the state-of-the-art **`all-MiniLM-L6-v2`** model from Hugging Face. The model maps variable-length user queries and text blocks (e.g., place details and categories) into a dense **384-dimensional vector space**:
        
        $$f(\text{Text}) = \mathbf{v} \in \mathbb{R}^{384}$$
        
        #### 2. Cosine Similarity Measurement
        To find the most relevant destinations matching the user's travel interest query, we compute the cosine similarity between the query embedding $\mathbf{q}$ and each destination embedding $\mathbf{d}_i$:
        
        $$\text{Cosine Similarity}(\mathbf{q}, \mathbf{d}_i) = \frac{\mathbf{q} \cdot \mathbf{d}_i}{\|\mathbf{q}\| \|\mathbf{d}_i\|} = \frac{\sum_{k=1}^{384} q_k d_{i,k}}{\sqrt{\sum_{k=1}^{384} q_k^2} \sqrt{\sum_{k=1}^{384} d_{i,k}^2}}$$
        
        #### 3. Composite Tourist Match Score
        To prevent recommendations based solely on text description matching, the engine calculates a weighted composite **Tourist Match Score** incorporating user preferences and attraction metrics:
        
        $$\text{Match Score} = 0.40 \cdot S_{\text{Similarity}} + 0.20 \cdot B_{\text{Budget}} + 0.20 \cdot R_{\text{Rating}} + 0.20 \cdot P_{\text{Popularity}}$$
        
        *   **$S_{\text{Similarity}}$**: Normalized Cosine Similarity scaled to $[0, 100]$.
        *   **$B_{\text{Budget}}$**: Score matching attraction entry fee & travel cost against daily allowance.
        *   **$R_{\text{Rating}}$**: Normalized destination rating from $[3.5, 4.9]$ scaled to $[0, 100]$.
        *   **$P_{\text{Popularity}}$**: Normalized popularity score from $[50.0, 100.0]$ scaled to $[0, 100]$.
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

with col_right:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### ⚙️ System Architecture Flowchart")
    
    # Styled Architecture Flowchart in HTML
    st.markdown(
        """
        <div style='background-color: rgba(15, 23, 42, 0.6); padding: 15px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.05);'>
            <div style='display: flex; flex-direction: column; align-items: center; gap: 8px;'>
                <div style='background: #2dd4bf; color: #0f172a; padding: 6px 12px; border-radius: 4px; font-weight: bold; font-size: 0.85rem;'>USER INPUT (Interests, Budget, Days, Style)</div>
                <div style='color: #64748b;'>↓</div>
                <div style='background: #1e293b; border: 1px solid #2dd4bf; color: #2dd4bf; padding: 6px 12px; border-radius: 4px; font-weight: bold; font-size: 0.85rem;'>SENTENCE TRANSFORMERS EMBEDDER</div>
                <div style='color: #64748b;'>↓</div>
                <div style='background: #1e293b; border: 1px solid #2dd4bf; color: #2dd4bf; padding: 6px 12px; border-radius: 4px; font-weight: bold; font-size: 0.85rem;'>COSINE SIMILARITY ENGINE</div>
                <div style='color: #64748b;'>↓</div>
                <div style='background: #1e293b; border: 1px solid #2dd4bf; color: #2dd4bf; padding: 6px 12px; border-radius: 4px; font-weight: bold; font-size: 0.85rem;'>MULTI-FACTOR RANKING (Match Score)</div>
                <div style='color: #64748b;'>↓</div>
                <div style='display: flex; gap: 10px; width: 100%; justify-content: center;'>
                    <div style='background: rgba(99, 102, 241, 0.15); border: 1px solid #6366f1; color: #f8fafc; padding: 6px; border-radius: 4px; font-size: 0.75rem; text-align: center; flex: 1;'>Trip Planner & Itinerary</div>
                    <div style='background: rgba(236, 72, 153, 0.15); border: 1px solid #ec4899; color: #f8fafc; padding: 6px; border-radius: 4px; font-size: 0.75rem; text-align: center; flex: 1;'>Hotels Matcher</div>
                    <div style='background: rgba(245, 158, 11, 0.15); border: 1px solid #f59e0b; color: #f8fafc; padding: 6px; border-radius: 4px; font-size: 0.75rem; text-align: center; flex: 1;'>Nearby Attractions</div>
                </div>
                <div style='color: #64748b;'>↓</div>
                <div style='background: #1e293b; border: 1px solid #10b981; color: #10b981; padding: 6px 12px; border-radius: 4px; font-weight: bold; font-size: 0.85rem;'>BUDGET CALCULATOR</div>
                <div style='color: #64748b;'>↓</div>
                <div style='background: #10b981; color: #0f172a; padding: 6px 12px; border-radius: 4px; font-weight: bold; font-size: 0.85rem;'>STREAMLIT DASHBOARD VISUALS</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 💻 Technologies & Frameworks")
    st.markdown(
        """
        - **Frontend & Navigation**: Streamlit Multi-page Framework
        - **Vector Embeddings**: Hugging Face SentenceTransformers (`all-MiniLM-L6-v2`)
        - **Mathematical Similarity**: Scikit-Learn Cosine Similarity
        - **Geographical Rendering**: PyDeck WebGL Mapping
        - **Dynamic Charting**: Plotly Express & Plotly Graph Objects
        - **Data Processing**: Pandas & NumPy Vectorized Operations
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.write("### 🚀 Future Roadmap & Scope")
    st.markdown(
        """
        1. **Multi-City Route Optimization**: Implementing traveling salesperson algorithm logic (using coordinates) for multi-city travel.
        2. **Real-time Weather Overlay**: Integration with OpenWeather API to adapt schedules based on rainfall or excessive temperature.
        3. **Dynamic Budget Booking**: Connecting API hooks to local flight and train APIs for real-time ticket price parsing.
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)
