import streamlit as st
import time
# Import Agent dari file baru
from agents.planner import PlannerAgent
from agents.nutritionist import NutritionistAgent
from agents.consultant import ConsultantAgent

# ... (Konfigurasi halaman & CSS tetap sama) ...

# ==== 1. BACKEND AGENTS INITIALIZATION ====
# Tidak ada lagi definisi class di sini, langsung inisialisasi
if 'agents_loaded' not in st.session_state:
    st.session_state['planner'] = PlannerAgent()
    st.session_state['nutritionist'] = NutritionistAgent()
    st.session_state['consultant'] = ConsultantAgent()
    st.session_state['agents_loaded'] = True

planner = st.session_state['planner']
nutritionist = st.session_state['nutritionist']
consultant = st.session_state['consultant']

# ... (Sisa kode UI ke bawah TETAP SAMA persis) ...
# ... (Bagian st.session_state['recipe_data'] = planner.generate_plan(dish_name) akan otomatis memanggil Ollama) ...

# ==== 2. CSS STYLING (MATCHING DESIGN & FORCE LIGHT MODE) ====
st.markdown("""
<style>
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css');
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

    /* Force Light Mode – ignore Chrome/OS dark mode */
    @media (prefers-color-scheme: dark) {
        html, body, .stApp, .main, .block-container {
            background-color: #F8F9FA !important;
            color: #1E232F !important;
        }
    }

    /* General override to stay light */
    html, body, .stApp, .main, .block-container, [class*="css"] {
        font-family: 'Poppins', sans-serif !important;
        background-color: #F8F9FA !important;
        color: #1E232F !important;
    }
    
    /* Fix Chat Input Text Color in Force Light Mode */
    .stChatInput textarea {
        color: #1E232F !important;
        background-color: white !important;
    }
    
    /* Fix Tab Colors */
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        color: #1E232F !important;
    }

    /* Progress Bar Color */
    .stProgress > div > div > div > div {
        background-color: #FF7F50;
    }

    /* Back Button */
    .back-btn {
        text-decoration: none;
        color: #666;
        font-weight: 500;
        display: flex;
        align-items: center;
        gap: 5px;
        margin-bottom: 10px;
        cursor: pointer;
    }

    /* Main Step Card */
    .step-card {
        background: white !important;
        border-radius: 20px;
        border: 1px solid #E5E7EB;
        padding: 30px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }

    .step-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1E232F;
        margin-bottom: 20px;
    }
    
    .active-badge {
        background-color: #FFF1E9 !important;
        color: #FF7F50 !important;
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        float: right;
    }

    .step-instruction {
        font-size: 1.1rem;
        color: #4B5563;
        line-height: 1.6;
        margin-top: 20px;
    }

    /* Sidebar Cards (Ingredients, Timer) */
    .side-card {
        background: white !important;
        border-radius: 15px;
        border: 1px solid #E5E7EB;
        padding: 20px;
        margin-bottom: 20px;
    }

    .shop-btn {
        display: inline-flex;
        align-items: center;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.7rem;
        font-weight: 600;
        margin-left: 5px;
        text-decoration: none;
        color: white !important;
    }
    .tokopedia { background-color: #42B549 !important; }
    .shopee { background-color: #EE4D2D !important; }

    /* Timer */
    .timer-display {
        font-size: 2.5rem;
        font-weight: 700;
        color: #FF7F50;
        text-align: center;
        margin: 10px 0;
    }

    /* Chat Section */
    .chat-container {
        border-top: 1px solid #E5E7EB;
        padding-top: 20px;
        margin-top: 30px;
    }
    
    /* Customizing Streamlit Expander */
    .streamlit-expanderHeader {
        background-color: white !important;
        border-radius: 10px;
        font-weight: 600;
        color: #1E232F !important;
    }
    
    /* Nutrition Grid */
    .macro-item {
        text-align: center;
        background: #F9FAFB !important;
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 10px;
        border: 1px solid #eee;
    }
    .macro-val { font-weight: 700; color: #1E232F; font-size: 1.1rem; }
    .macro-label { font-size: 0.8rem; color: #6B7280; }

</style>
""", unsafe_allow_html=True)

# ==== 3. STATE MANAGEMENT ====

# Ambil nama masakan dari halaman sebelumnya
if 'dish_name' not in st.session_state:
    st.session_state['dish_name'] = "Nasi Goreng" # Default fallback

dish_name = st.session_state['dish_name']

# Inisialisasi Data Resep (Hanya sekali load dari Planner Agent)
if 'recipe_data' not in st.session_state:
    with st.spinner('Planner Agent is crafting your recipe...'):
        time.sleep(1) # Simulasi loading
        st.session_state['recipe_data'] = planner.generate_plan(dish_name)
        st.session_state['macro_data'] = nutritionist.calculate_macros(dish_name)
        st.session_state['current_step_idx'] = 0
        st.session_state['timer_running'] = False
        st.session_state['time_left'] = 0

recipe = st.session_state['recipe_data']
macros = st.session_state['macro_data']
current_idx = st.session_state['current_step_idx']
current_step = recipe['steps'][current_idx]

# ==== 4. HEADER UI ====

# Back Button Logic
c_back, c_title = st.columns([1, 20])
with c_back:
    if st.button("⬅", key="back_nav"):
        st.switch_page("pages/1_🔥_Get_Started.py")

st.markdown(f"""
    <div style="display: flex; justify-content: space-between; align-items: flex-end;">
        <div>
            <div style="font-size: 1.8rem; font-weight: 700; color: #1E232F;">{recipe['title']}</div>
            <div style="color: #6B7280; font-size: 0.9rem;">
                Step {current_idx + 1} of {recipe['total_steps']} • {recipe['cook_time']} remaining
            </div>
        </div>
        <div style="text-align: right;">
            <i class="fa-regular fa-bookmark" style="font-size: 1.2rem; color: #6B7280; cursor: pointer;"></i>
            <i class="fa-solid fa-share" style="font-size: 1.2rem; color: #6B7280; margin-left: 15px; cursor: pointer;"></i>
        </div>
    </div>
""", unsafe_allow_html=True)

# Progress Bar
progress_val = (current_idx + 1) / recipe['total_steps']
st.progress(progress_val)
st.markdown(f"<div style='text-align: right; font-size: 0.8rem; color: #6B7280; margin-top: -15px;'>{int(progress_val*100)}%</div>", unsafe_allow_html=True)
st.write("") # Spacer

# ==== 5. MAIN LAYOUT ====
col_sidebar, col_main = st.columns([1, 2.2], gap="large")

# --- SIDEBAR (Ingredients & Nutrition & Timer) ---
with col_sidebar:
    # Tabs
    tab1, tab2 = st.tabs(["📝 Ingredients", "🍎 Nutrition"])
    
    with tab1:
        st.markdown("<div class='side-card'>", unsafe_allow_html=True)
        st.markdown("<div style='font-weight:700; margin-bottom:15px; color:#1E232F;'>Ingredient Checklist</div>", unsafe_allow_html=True)
        
        for i, ing in enumerate(recipe['ingredients']):
            cols = st.columns([0.1, 0.9])
            # Checkbox
            checked = cols[0].checkbox("", value=ing['checked'], key=f"ing_{i}")
            
            # Label + Shop Buttons
            shop_html = ""
            if ing['shop']:
                for shop in ing['shop']:
                    cls = "tokopedia" if shop == "Tokopedia" else "shopee"
                    shop_html += f"<a href='#' class='shop-btn {cls}'><i class='fa-solid fa-cart-shopping'></i> {shop}</a>"
            
            style_text = "text-decoration: line-through; color: #9CA3AF;" if checked else "color: #374151;"
            cols[1].markdown(f"<span style='{style_text}'>{ing['item']}</span> {shop_html}", unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown("<div class='side-card'>", unsafe_allow_html=True)
        mc1, mc2 = st.columns(2)
        mc1.markdown(f"<div class='macro-item'><div class='macro-val'>{macros['calories']}</div><div class='macro-label'>Calories</div></div>", unsafe_allow_html=True)
        mc2.markdown(f"<div class='macro-item'><div class='macro-val'>{macros['health_score']}</div><div class='macro-label'>Health Score</div></div>", unsafe_allow_html=True)
        
        mc3, mc4, mc5 = st.columns(3)
        mc3.markdown(f"<div class='macro-item'><div class='macro-val'>{macros['protein']}</div><div class='macro-label'>Prot</div></div>", unsafe_allow_html=True)
        mc4.markdown(f"<div class='macro-item'><div class='macro-val'>{macros['carbs']}</div><div class='macro-label'>Carbs</div></div>", unsafe_allow_html=True)
        mc5.markdown(f"<div class='macro-item'><div class='macro-val'>{macros['fat']}</div><div class='macro-label'>Fat</div></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Timer Card
    st.markdown("<div class='side-card'>", unsafe_allow_html=True)
    st.markdown("<div style='font-weight:700; color:#1E232F;'>Timer</div>", unsafe_allow_html=True)
    
    # Logic Simple Timer
    default_time = current_step['timer']
    
    if st.session_state['time_left'] == 0:
         st.session_state['time_left'] = default_time

    # Format MM:SS
    mins, secs = divmod(st.session_state['time_left'], 60)
    timer_fmt = '{:02d}:{:02d}'.format(mins, secs)
    
    st.markdown(f"<div class='timer-display'>{timer_fmt}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='text-align:center; color:#666; font-size:0.9rem; margin-bottom:15px;'>{current_step['title']}</div>", unsafe_allow_html=True)
    
    bt1, bt2 = st.columns(2)
    if bt1.button("Start/Pause", use_container_width=True):
        st.toast("Timer feature active (Simulation)")
    if bt2.button("Reset", use_container_width=True):
        st.session_state['time_left'] = default_time
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


# --- MAIN CONTENT (Step Card) ---
with col_main:
    st.markdown(f"""
    <div class='step-card'>
        <div style='margin-bottom: 15px;'>
            <span class='step-title'>Step {current_idx + 1}: {current_step['title']}</span>
            <span class='active-badge'>Active</span>
        </div>
    """, unsafe_allow_html=True)
    
    # Image Display
    st.image(current_step['image'], use_column_width=True)
    
    st.markdown(f"""
        <div class='step-instruction'>
            {current_step['instruction']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Navigation Buttons
    col_prev, col_next = st.columns([1, 1])
    
    with col_prev:
        if current_idx > 0:
            if st.button("⬅ Previous Step"):
                st.session_state['current_step_idx'] -= 1
                st.rerun()
                
    with col_next:
        if current_idx < recipe['total_steps'] - 1:
            if st.button("Next Step ➡", type="primary"):
                st.session_state['current_step_idx'] += 1
                st.session_state['time_left'] = 0 # Reset timer for next step
                st.rerun()
        else:
            if st.button("Finish Cooking 🎉", type="primary"):
                st.balloons()
                st.success("Meal Completed!")

# ==== 6. FOOTER (CONSULTANT AGENT CHAT) ====

st.markdown("<br>", unsafe_allow_html=True)

# Menggunakan Expander agar mirip dropdown "Ask Chefbot..."
with st.expander("💬 Ask Chefbot about this specific step", expanded=True):
    
    # Container chat history
    if 'chat_history' not in st.session_state:
        st.session_state['chat_history'] = []

    # Display Chat
    for chat in st.session_state['chat_history']:
        with st.chat_message(chat["role"], avatar="🧑‍🍳" if chat["role"] == "assistant" else "👤"):
            st.write(chat["content"])

    # Input User
    user_query = st.chat_input("E.g., How high should the fire be?")
    
    if user_query:
        # 1. Tampilkan pertanyaan user
        st.session_state['chat_history'].append({"role": "user", "content": user_query})
        with st.chat_message("user", avatar="👤"):
            st.write(user_query)

        # 2. Panggil Consultant Agent
        with st.chat_message("assistant", avatar="🧑‍🍳"):
            with st.spinner("Chefbot is thinking..."):
                time.sleep(1) # Delay biar terasa mikir
                # Agent menjawab berdasarkan step saat ini
                answer = consultant.answer(user_query, current_step)
                st.write(answer)
                st.session_state['chat_history'].append({"role": "assistant", "content": answer})