import streamlit as st

st.set_page_config(
    page_title="Get Started - Chefbot Pro",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==== 1. LOAD GLOBAL CSS ====
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Asumsikan styles.css berada di root folder yang sama dengan app.py
# Jika error, pastikan path-nya benar (misal: '../styles.css' jika pages/ ada di subfolder)
try:
    load_css('styles.css') 
except FileNotFoundError:
    st.error("File styles.css tidak ditemukan. Pastikan file tersebut ada di folder root.")


# ==== 2. LOCAL CSS (Hanya untuk elemen unik halaman ini) ====
st.markdown("""
<style>
    /* Mengatur ulang margin header agar tidak terlalu besar seperti di Home */
    .get-started-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E232F;
        margin-bottom: 25px;
        margin-left: 30px;
    }

    /* Styling khusus untuk 'Pills' resep di bawah (karena tidak ada di app.py) */
    .recipe-pill {
        background: white;
        padding: 14px 20px;
        border-radius: 14px;
        display: inline-flex;
        align-items: center;
        gap: 10px;
        font-weight: 600;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.06);
        margin-right: 12px;
        margin-bottom: 12px;
        font-size: 0.95rem;
        border: 1px solid #eee;
        color: #1E232F;
    }

    .recipe-icon-small {
        background: #FFF1E9;
        color: #FF7F50;
        width: 32px;
        height: 32px;
        font-size: 14px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    /* Input field container styling adjustments inside custom-card */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 1px solid #ddd;
        padding: 10px 15px;
        color: #1E232F !important; /* Warna teks input jadi hitam/gelap */
        background-color: #FFFFFF !important; /* Pastikan background putih */
        caret-color: #FF7F50; /* Warna kursor orange */
    }

    /* Styling khusus untuk Placeholder */
    .stTextInput > div > div > input::placeholder {
        color: #9CA3AF !important; /* Warna abu-abu untuk placeholder */
        opacity: 1;
    }
</style>
""", unsafe_allow_html=True)

# ==== PAGE HEADER ====
st.markdown("<div class='get-started-header'>What are we cooking today?</div>", unsafe_allow_html=True)



dish_name = st.text_input("Tell us what you want to cook",
                          placeholder="Enter a dish name (e.g., Nasi Goreng Special)...")

st.markdown(
    "<div style='text-align:right; font-size:0.85rem; color:#777; margin-top:6px; margin-right: 25px;'>💡 Tip: Be specific for better results</div>",
    unsafe_allow_html=True
)
st.markdown('</div>', unsafe_allow_html=True) # End Custom Card


# ==== CHOOSE MODE ====
st.markdown("""
<div class="card-title" style="font-size: 2rem; margin-bottom: 10px; margin-left: 25px;">
    Choose your Cooking Mode
</div>
<div class="card-desc" style="font-size: 1rem; margin-bottom: 25px; margin-left: 25px;">
    Select how you'd like to cook this dish
</div>
""", unsafe_allow_html=True)

c1, c2 = st.columns(2, gap="medium")

# Live Guided Cooking
with c1:
    # Menggunakan class .custom-card, .card-icon-box, .orange-icon dari styles.css
    st.markdown("""
    <div class='custom-card'>
        <div class='card-icon-box orange-icon'><i class="fa-solid fa-play"></i></div>
        <div class='card-title'>Live Guided Cooking</div>
        <div class='card-desc'>
            Interactive step-by-step guidance with real-time assistance. Best if you are ready to cook right now.
        </div>
    """, unsafe_allow_html=True)
    
    # Logic Button untuk Pindah Halaman
    st.markdown("<div class='primary-btn'>", unsafe_allow_html=True)
    if st.button("Start immediately ➜", key="live"):
        st.switch_page("pages/2_🍳_Live_Cooking.py")
        if dish_name:
            st.session_state['dish_name'] = dish_name # Simpan nama masakan ke session
            st.switch_page("pages/2_🍳_Live_Cooking.py") # Pindah ke halaman baru
        else:
            st.warning("Please tell us what you want to cook first!")
    st.markdown("</div></div>", unsafe_allow_html=True)


# Generate & Save
with c2:
    # Menggunakan class .custom-card, .card-icon-box, .dark-icon dari styles.css
    st.markdown("""
    <div class='custom-card'>
        <div class='card-icon-box dark-icon'><i class="fa-solid fa-bookmark"></i></div>
        <div class='card-title'>Generate & Save</div>
        <div class='card-desc'>
            Create the full recipe and save it to your Library to cook later when you're ready.
        </div>
    """, unsafe_allow_html=True)

    # Menggunakan class .secondary-btn dari styles.css
    st.markdown("<div class='secondary-btn'>", unsafe_allow_html=True)
    st.button("Save to Library ➜", key="save")
    st.markdown("</div></div>", unsafe_allow_html=True)

# ==== RECENT & POPULAR ====
st.markdown("""
<br>
<div class="card-title" style="font-size: 1.3rem; margin-bottom: 20px; margin-left: 25px;">Recent & Popular</div>
""", unsafe_allow_html=True)

popular = ["Pasta Carbonara", "Chicken Stir Fry", "Beef Tacos", "Salmon Teriyaki"]

# Menggunakan local CSS .recipe-pill yang kita definisikan di atas
row = ""
for recipe in popular:
    row += f"""
        <span class='recipe-pill'>
            <span class='recipe-icon-small'><i class="fa-solid fa-bowl-food"></i></span>
            {recipe}
        </span>
    """

st.markdown(row, unsafe_allow_html=True)