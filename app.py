import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Chefbot Pro",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Load Custom CSS from External File
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css('styles.css')

# 3. Main Hero Section
st.markdown("""
    <div class='title-text'>
        <i class="fa-solid fa-robot" style="color: #FF7F50; margin-bottom: 0px; margin-top:100px;"></i><br>
        Chefbot <span class='title-pro'>Pro</span>
    </div>
    <div class='subtitle-text'>Your AI Powered Smart Cooking Assistant</div>
    
    <div class='badge-container'>
        <span class='badge-item'><i class="fa-solid fa-fire badge-icon"></i>AI-Powered</span>
        <span class='badge-item'><i class="fa-solid fa-utensils badge-icon"></i>Smart Recipes</span>
        <span class='badge-item'><i class="fa-solid fa-camera badge-icon"></i>Vision Evaluation</span>
    </div>
""", unsafe_allow_html=True)

# 4. Main Actions (Start Cooking & Recipe Library)
col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown("""
        <div class="main-action-card">
            <div class="card-icon-box orange-icon">
                <i class="fa-solid fa-fire"></i>
            </div>
            <div class="card-title">Start Cooking</div>
            <div class="card-desc">
                Let AI create a personalized recipe for you with step-by-step guidance and beautiful illustrations.
            </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="primary-btn">', unsafe_allow_html=True)
    if st.button("Get Started ➜", key="btn_start"):
        st.switch_page("pages/1_🔥_Get_Started.py")
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="main-action-card">
            <div class="card-icon-box dark-icon"><i class="fa-solid fa-book"></i></div>
            <div class="card-title">Recipe Library</div>
            <div class="card-desc">
                Access your history of created recipes, favorites, and cooking achievements with all the details and images.
            </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="secondary-btn">', unsafe_allow_html=True)
    if st.button("View Library ➜", key="btn_library"):
        st.write("Opening Spreadsheet Database...") # Placeholder for future logic
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# 5. Features Section (Fitur Unggulan)
st.markdown("""
    <div class="section-header">
        <div class="section-title">Fitur Unggulan</div>
        <div class="section-subtitle">Discover the powerful features that make cooking smarter and easier</div>
    </div>
""", unsafe_allow_html=True)

f1, f2, f3 = st.columns([2,2,2])

with f1:
    st.markdown("""
        <div class="custom-card">
            <div class="card-icon-box orange-icon"><i class="fa-solid fa-brain"></i></div>
            <div class="card-title">AI-Powered</div>
            <div class="card-desc">
                Generate automatic recipes complete with step-by-step instructions and beautiful cooking illustrations tailored to your preferences.
            </div>
        </div>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
        <div class="custom-card">
            <div class="card-icon-box orange-icon"><i class="fa-solid fa-camera"></i></div>
            <div class="card-title">Vision Evaluation</div>
            <div class="card-desc">
                Upload your food photo and let our AI evaluate and grade your cooking skills with detailed feedback and improvement tips to make you a better cook.
            </div>
        </div>
    """, unsafe_allow_html=True)

with f3:
    st.markdown("""
        <div class="custom-card">
            <div class="card-icon-box orange-icon"><i class="fa-solid fa-cart-shopping"></i></div>
            <div class="card-title">Smart Shopping</div>
            <div class="card-desc">
                Get direct ingredient purchase links to Tokopedia and Shopee with the best prices and fastest delivery options available.
            </div>
        </div>
    """, unsafe_allow_html=True)

# 6. Footer
st.markdown("""
    <div class="footer-section">
        <div style="font-size: 1.5rem; font-weight: bold; margin-bottom: 10px; color: #000000">
            <i class="fa-solid fa-robot" style="color: #FF7F50;"></i> Chefbot Pro
        </div>
        <div style="color: #888; font-size: 0.9rem;">
            AI Cooking Assistant • © 2025 Chefbot Pro. All rights reserved.<br>
            Made with ❤️ for food lovers.
        </div>
    </div>
""", unsafe_allow_html=True)