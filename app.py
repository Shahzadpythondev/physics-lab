import streamlit as st
import urllib.parse
# --- ADDED: OPTION 1 DEVICE LOCK - SIRF YE 3 LINE ADD KI HAIN ---
import json
import os
import streamlit.components.v1 as components
# ===== TOPICS - SIRF YAHAN SE ADD KARO, BAAKI KHUD HO JAYEGA =====
TOPICS = {
    "Class 9": [
        "Speed, Velocity and Acceleration (FREE)",
        "Vernier Caliper (🔒 PAID)",
        "Screw Gauge (🔒 PAID)",
        "Forces (🔒 PAID)",
        "Friction (🔒 PAID)",
    ],
    "Class 10": [
        "Simple Pendulum (FREE)",
        "Mass Attached to Spring (🔒 PAID)",
        "Reflection of Light (🔒 PAID)",
    ],
    "Class 11": [
        "Projectile (FREE)",
        "Vectors (🔒 PAID)",
        "Work & Energy (🔒 PAID)",
    ],
    "Class 12": [
        "Coulomb's Law (FREE)",
        "Electric Field (🔒 PAID)",
        "Current & Circuits (🔒 PAID)",
        "Kirchoff's Law (🔒 PAID)",
    ],
}
# ===== TOPICS KHATAM =====

# --- ADMIN + STUDENT CODES - FILE ME SAVE HONGE, APP.PY NAHI CHHERNA PAREGA ---
ADMIN_PASSWORD = "phys19111@"  # Apna Admin Password yahan badal lo
CODE_FILE = "student_codes.json"
LOCK_FILE = "device_lock.json"
def load_codes():
    if os.path.exists(CODE_FILE):
        try:
            with open(CODE_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}
def save_codes(data):
    try:
        with open(CODE_FILE, "w") as f:
            json.dump(data, f)
    except:
        pass
def load_locks():
    if os.path.exists(LOCK_FILE):
        try:
            with open(LOCK_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}
def save_locks(data):
    try:
        with open(LOCK_FILE, "w") as f:
            json.dump(data, f)
    except:
        pass

st.set_page_config(page_title="Physics Lab - By Sir Shahzad", layout="wide", initial_sidebar_state="expanded")

# --- ADDED: DEVICE ID - HAR MOBILE KA ALAG ID - SHARE ROKEGA ---
import random, string
DEVICE_ID = st.query_params.get("device_id", "MOB-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8)))
locks = load_locks()
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False
    st.session_state.student_name = ""
    st.session_state.student_access = ""
    st.session_state.student_code = ""

# --- CODE CHECK - 1 CODE = 1 BACHA = 1 MOBILE ---
def check_code_unlock(need_class):
    # Agar pehle se unlock hai aur uski Class match karti hai to khol do
    if st.session_state.unlocked and (st.session_state.student_access == need_class or st.session_state.student_access == "Full Access"):
        st.success(f"✅ Welcome {st.session_state.student_name} - {need_class} Unlocked Hai | Device: {DEVICE_ID}")
        return True
    st.warning(f"This Topic is in {need_class} Package. Code dalo to hi khulega. Share karne pe dusre mobile pe chalega hi nahi.")
    st.caption(f"Tumhara Device ID: {DEVICE_ID}")
    code = st.text_input("🔑 VIP Code Dalo (WhatsApp pe mila hoga)", type="password", key=f"code_{need_class}_{st.session_state.get('target_topic','')}")
    if st.button("🔓 Unlock Karo", key=f"unlock_{need_class}_{st.session_state.get('target_topic','')}", type="primary"):
        c = code.strip().upper()
        # Codes file dobara load karo taake Admin Panel se bana naya Code foran kaam kare
        fresh_codes = load_codes()
        fresh_locks = load_locks()
        if c not in fresh_codes:
            st.error("❌ Galat Code. Pehle Payment karo, phir WhatsApp se Code lo.")
        elif fresh_codes[c]["access"] != need_class and fresh_codes[c]["access"] != "Full Access":
            st.error(f"❌ Ye Code {fresh_codes[c]['access']} ka hai, {need_class} ka nahi hai.")
        elif c in fresh_locks and fresh_locks[c] != DEVICE_ID:
            # Purani List wali lock ho to bhi check karo
            locked_val = fresh_locks[c]
            is_locked_other = False
            if isinstance(locked_val, list):
                if DEVICE_ID not in locked_val:
                    is_locked_other = True
            elif locked_val != DEVICE_ID:
                is_locked_other = True
            if is_locked_other:
                st.error("🚫 Ye Code pehle se kisi aur Mobile pe chal raha hai. Dusre Mobile pe nahi chalega. Naya Code ke liye WhatsApp karo.")
                return False
            else:
                st.session_state.unlocked = True
                st.session_state.student_name = fresh_codes[c]["name"]
                st.session_state.student_access = fresh_codes[c]["access"]
                st.session_state.student_code = c
                st.success(f"Welcome {fresh_codes[c]['name']}! VIP khul gaya. Ab ye Code sirf isi Mobile pe chalega.")
                st.rerun()
        else:
            if c not in fresh_locks:
                fresh_locks[c] = DEVICE_ID
                save_locks(fresh_locks)
            st.session_state.unlocked = True
            st.session_state.student_name = fresh_codes[c]["name"]
            st.session_state.student_access = fresh_codes[c]["access"]
            st.session_state.student_code = c
            st.success(f"Welcome {fresh_codes[c]['name']}! VIP khul gaya. Ab ye Code sirf isi Mobile pe chalega.")
            st.rerun()
    return False

st.markdown("""
<style>
div[data-testid="stButton"] > button {
    background-color: #0A2540 !important;
    color: white !important;
    font-weight: bold !important;
}
div[data-testid="stButton"] > button p {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# --- BUY SETUP - SIRF YAHAN NUMBER DALO ---
WHATSAPP_NUMBER = "923471885780"
EASYPAISA_NUMBER = "03471885780"
EASYPAISA_NAME = "Shahzad Khalil"
PRICES = {"Class 9": 550, "Class 10": 600, "Class 11": 700, "Class 12": 800, "Full Access": 1999}

def show_buy_box(package_name):
    price = PRICES[package_name]
    st.markdown(f"""<div class="buy-box"><h3>🛒 {package_name} - {price} Rs</h3><p><b>Step 1:</b> Neeche apna Naam aur WhatsApp Number likho<br><b>Step 2:</b> Payment bhejo - Easypaisa: {EASYPAISA_NUMBER} (Name: {EASYPAISA_NAME})<br><b>Step 3:</b> WhatsApp Button dabao, Sir ko message chala jayega</p></div>""", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        s_name = st.text_input("Apna Naam", placeholder="e.g. Ahmed Khan", key=f"name_{package_name}")
    with c2:
        s_phone = st.text_input("Apna WhatsApp Number", placeholder="e.g. 0300-1234567", key=f"phone_{package_name}")
    pay_method = "Easypaisa"
    st.info(f"Payment Method: Easypaisa - {EASYPAISA_NUMBER} (Name: {EASYPAISA_NAME})")
    if st.button(f"✅ WhatsApp pe Order Bhejo - {package_name} ({price} Rs)", key=f"wa_{package_name}", type="primary"):
        if not s_name or not s_phone:
            st.warning("Pehle Naam aur WhatsApp Number likho.")
        else:
            msg = f"Assalam-o-Alaikum Sir, Mujhe {package_name} Package chahiye.\n\nNaam: {s_name}\nWhatsApp: {s_phone}\nPackage: {package_name} - {price} Rs\nPayment Method: {pay_method}\n\nMaine Payment bhej di hai / bhejne laga hun. Please Access de dein."
            link = f"https://wa.me/{WHATSAPP_NUMBER}?text=" + urllib.parse.quote(msg)
            st.success("Neeche wale Button pe click karo, WhatsApp khul jayega.")
            st.link_button("🟢 WhatsApp Kholo aur Order Bhejo", link)
            st.info(f"Payment Bhejo: Easypaisa - {EASYPAISA_NUMBER} (Name: {EASYPAISA_NAME}) - Phir Screenshot WhatsApp pe bhejo.")

# --- PREMIUM DESIGN SYSTEM ---
st.markdown("""
<style>
    .main { background-color: #FFFFFF; }
    .block-container { padding-top: 3.5rem !important; padding-bottom: 1rem !important; max-width: 1150px !important; }
    header[data-testid="stHeader"] { background-color: #FFFFFF; }
    h1 { color: #0A2540; font-size: 32px; font-weight: 800; }
    h2 { color: #0A2540; font-size: 22px; font-weight: 800; border-bottom: 3px solid #2563EB; padding-bottom: 6px; margin-top: 22px !important; }
    h3 { color: #0A2540; font-size: 18px; font-weight: 700; }
    p, li, div { color: #1E293B; }
    .stButton>button { background-color: #0A2540; color: white; border-radius: 10px; font-weight: 700; padding: 10px 20px; border: none; width: 100%; }
    .stButton>button:hover { background-color: #2563EB; color: white; }
    div[data-testid="stMetric"] { background-color: #FFFFFF; border-radius: 14px; padding: 16px; border: 1px solid #E5EAF0; box-shadow: 0 2px 10px rgba(10,37,64,0.06); }
    section[data-testid="stSidebar"] { background-color: #0A2540 !important; padding-top: 1.5rem !important; }
    section[data-testid="stSidebar"] * { color: white !important; }
    section[data-testid="stSidebar"] .stSelectbox div, section[data-testid="stSidebar"] .stSelectbox div * { color: #1E293B !important; background-color: white !important; }
    .side-logo { display: flex; align-items: center; gap: 10px; }
    .side-logo-circle { background-color: #2563EB; color: white; min-width: 46px; width: 46px; height: 46px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 19px; font-weight: 800; }
    .side-logo-title { font-size: 19px; font-weight: 800; line-height: 1.1; white-space: nowrap; }
    .side-logo-tag { font-size: 12px; color: #94A3B8; white-space: nowrap; }
    .top-header { background-color: #F0F6FC; border: 1px solid #E5EAF0; border-radius: 14px; padding: 16px 20px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; }
    .top-title { color: #0A2540; font-size: 28px; font-weight: 800; line-height: 1.1; margin: 0; }
    .top-tag { color: #2563EB; font-size: 15px; font-weight: 700; margin: 4px 0 0 0; }
    .teacher-badge { background-color: #0A2540; color: white; padding: 10px 16px; border-radius: 10px; text-align: center; min-width: 150px; }
    .teacher-badge b { color: white; font-size: 15px; }
    .teacher-badge span { color: #CBD5E1; font-size: 12px; }
    .banner { background-color: #0A2540; padding: 28px 28px; border-radius: 14px; color: white; }
    .banner h1 { color: white !important; margin: 0; font-size: 30px; }
    .banner p { color: #CBD5E1 !important; font-size: 16px; margin-top: 6px; }
    .banner-btn { background-color: #2563EB; color: white; padding: 10px 18px; border-radius: 10px; font-weight: 700; display: inline-block; margin-top: 14px; }
    .learn-card { background-color: #FFFFFF; border: 1px solid #E5EAF0; border-radius: 14px; padding: 18px; box-shadow: 0 2px 10px rgba(10,37,64,0.05); height: 100%; }
    .learn-card h3 { margin: 8px 0 6px 0; }
    .learn-card p { color: #64748B; font-size: 14px; margin-bottom: 12px; }
    .learn-icon { font-size: 30px; }
    .learn-tag-free { background-color: #DCFCE7; color: #16A34A; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 20px; }
    .learn-tag-paid { background-color: #FEF3C7; color: #D97706; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 20px; }
    .price-card { background-color: #F0F6FC; border: 2px solid #2563EB; border-radius: 14px; padding: 18px; text-align: center; }
    .price-card h3 { font-size: 20px; }
    .price-big { font-size: 28px; font-weight: 800; color: #0A2540; }
    .buy-box { background-color: #F0F6FC; border: 2px solid #2563EB; border-radius: 14px; padding: 20px; margin-top: 16px; }
    div[data-testid="stAlert"] { border-radius: 12px; }
    @media (max-width: 768px) {
        .top-header { flex-direction: column; align-items: flex-start; gap: 12px; }
        .teacher-badge { width: 100%; }
        .top-title { font-size: 24px; }
        .banner h1 { font-size: 24px; }
        .block-container { padding-top: 3.5rem !important; }
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
st.sidebar.markdown("""
<div class="side-logo">
    <div class="side-logo-circle">PL</div>
    <div>
        <div class="side-logo-title">Physics Lab</div>
        <div class="side-logo-tag">Physics Dekho Aur Seekho</div>
    </div>
</div>
""", unsafe_allow_html=True)
st.sidebar.write("")
menu = st.sidebar.radio("Navigation", [
    "🏠 Dashboard",
    "🧪 Physics Simulations",
    "💰 Packages & Pricing",
    "🧮 Numerical Problems",
    "🔬 Interactive Experiments",
    "📊 Graphs & Visualizations",
    "📚 Learning Resources",
    "👨‍🏫 About Teacher",
    "🔐 Admin Panel"
], label_visibility="collapsed")
st.sidebar.markdown("---")
st.sidebar.markdown("**👨‍🏫 Teacher: Sir Shahzad**")
st.sidebar.write("Class 9 • 10 • 11 • 12")
st.sidebar.caption("Premium Learning Platform")
# --- ADDED: SIDEBAR ME LOGOUT - SIRF YE 3 LINE ADD KI ---
if st.session_state.unlocked:
    st.sidebar.success(f"✅ {st.session_state.student_name} - {st.session_state.student_access}")
    if st.sidebar.button("Logout"):
        st.session_state.unlocked = False
        st.session_state.student_name = ""
        st.rerun()

# --- TOP HEADER ---
st.markdown("""
<div class="top-header">
    <div>
        <p class="top-title">Physics Lab</p>
        <p class="top-tag">✦ Physics Dekho Aur Seekho</p>
    </div>
    <div class="teacher-badge">
        <b>👨‍🏫 Sir Shahzad</b><br><span>Physics Teacher</span>
    </div>
</div>
""", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FEF3C7; border:1px solid #F59E0B; color:#92400E; padding:10px 14px; border-radius:10px; text-align:center; font-weight:700; font-size:14px; margin-bottom:10px;">
⚠️ Please Turn OFF Your Mobile Dark Mode<br>
<span style="font-weight:500; font-size:13px;">Dark Mode ON ho to website sahi nazar nahi aati. Light Mode me kholo.</span>
</div>
""", unsafe_allow_html=True)
search = st.text_input("Search Topic", placeholder="🔍 Search... e.g. Pendulum", label_visibility="collapsed")

if "selected_package" not in st.session_state:
    st.session_state["selected_package"] = None
if "go_to" not in st.session_state:
    st.session_state["go_to"] = None
if "target_class" not in st.session_state:
    st.session_state["target_class"] = None
if "target_topic" not in st.session_state:
    st.session_state["target_topic"] = None

# --- CARD CLICK FIX: Agar card dabaya hai to menu ko Simulations pe le jao ---
if st.session_state.get("go_to") == "sim":
    menu = "🧪 Physics Simulations"

# --- DASHBOARD ---
if menu == "🏠 Dashboard":
    st.markdown("""
    <div class="banner">
        <h1>Welcome to Physics Lab</h1>
        <p>Explore Physics Through Interactive Simulations</p>
        <div class="banner-btn">▶ Start Learning - Free Topics Available</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    s1, s2, s3, s4 = st.columns(4)
    with s1: st.markdown("""<div style="background:linear-gradient(135deg,#DBEAFE,#EFF6FF);border:1px solid #BFDBFE;border-radius:14px;padding:18px;text-align:center;"><div style="font-size:32px;">👀</div><h3 style="color:#1E40AF;margin:8px 0 4px 0;">Visual Learning</h3><p style="color:#475569;font-size:14px;margin:0;">Har Topic Animation Aur Graph Se</p></div>""", unsafe_allow_html=True)
    with s2: st.markdown("""<div style="background:linear-gradient(135deg,#DCFCE7,#F0FDF4);border:1px solid #BBF7D0;border-radius:14px;padding:18px;text-align:center;"><div style="font-size:32px;">🎛️</div><h3 style="color:#166534;margin:8px 0 4px 0;">Slider + Graph</h3><p style="color:#475569;font-size:14px;margin:0;">Khud Values Badal Ke Seekho</p></div>""", unsafe_allow_html=True)
    with s3: st.markdown("""<div style="background:linear-gradient(135deg,#FEF3C7,#FFFBEB);border:1px solid #FDE68A;border-radius:14px;padding:18px;text-align:center;"><div style="font-size:32px;">📝</div><h3 style="color:#92400E;margin:8px 0 4px 0;">Step-by-Step Numerical</h3><p style="color:#475569;font-size:14px;margin:0;">Har Numerical Aasan Tareeqe Se</p></div>""", unsafe_allow_html=True)
    with s4: st.markdown("""<div style="background:linear-gradient(135deg,#EDE9FE,#F5F3FF);border:1px solid #DDD6FE;border-radius:14px;padding:18px;text-align:center;"><div style="font-size:32px;">🚀</div><h3 style="color:#5B21B6;margin:8px 0 4px 0;">Life-time Updates</h3><p style="color:#475569;font-size:14px;margin:0;">Naye Topics Free Me Milte Rahenge</p></div>""", unsafe_allow_html=True)

    st.subheader("Free Topics - Try Now")
    r1c1, r1c2, r1c3, r1c4 = st.columns(4)
    with r1c1:
        st.markdown("""<div class="learn-card"><div class="learn-icon">🚀</div><span class="learn-tag-free">Class 11 • FREE</span><h3>Projectile</h3><p>Range, Max Height and Time of Flight with live simulation.</p></div>""", unsafe_allow_html=True)
        if st.button("Explore Projectile →", key="c1"):
            st.session_state["go_to"] = "sim"; st.session_state["target_class"] = "Class 11"; st.session_state["target_topic"] = 0; st.rerun()
    with r1c2:
        st.markdown("""<div class="learn-card"><div class="learn-icon">⚖️</div><span class="learn-tag-free">Class 9 • FREE</span><h3>Speed, Velocity and Acceleration</h3><p>Speed, Velocity and Acceleration with V-T Graph.</p></div>""", unsafe_allow_html=True)
        if st.button("Explore Speed →", key="c2"):
            st.session_state["go_to"] = "sim"; st.session_state["target_class"] = "Class 9"; st.session_state["target_topic"] = 0; st.rerun()
    with r1c3:
        st.markdown("""<div class="learn-card"><div class="learn-icon">🕰️</div><span class="learn-tag-free">Class 10 • FREE</span><h3>Simple Pendulum</h3><p>Time Period depends on Length, not Mass.</p></div>""", unsafe_allow_html=True)
        if st.button("Explore Pendulum →", key="c3"):
            st.session_state["go_to"] = "sim"; st.session_state["target_class"] = "Class 10"; st.session_state["target_topic"] = 0; st.rerun()
    with r1c4:
        st.markdown("""<div class="learn-card"><div class="learn-icon">⚡</div><span class="learn-tag-free">Class 12 • FREE</span><h3>Coulomb's Law</h3><p>Same charges repel, Opposite charges attract.</p></div>""", unsafe_allow_html=True)
        if st.button("Explore Coulomb →", key="c4"):
            st.session_state["go_to"] = "sim"; st.session_state["target_class"] = "Class 12"; st.session_state["target_topic"] = 0; st.rerun()

    # PAID - SIRF CLASS KA NAAM, TOPIC KA NAAM NAHI
    st.subheader("Paid Packages - Apni Class Ka Package Lo")
    st.write("Har Class alag hai. Apni Class ka Package lo, poori Class unlock ho jayegi. Naye Topics saath saath add hote jayenge.")
    r2c1, r2c2, r2c3, r2c4 = st.columns(4)
    with r2c1:
        st.markdown("""<div class="learn-card"><div class="learn-icon">📚</div><span class="learn-tag-paid">Class 9 • Package</span><h3>Class 9 Package</h3><p>Class 9 All Topics, Simulations and Numericals included hain.</p><p><b>550 Rs</b> - Full Class Access</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 9 - 550 Rs", key="p1"): st.session_state["selected_package"] = "Class 9"; st.rerun()
    with r2c2:
        st.markdown("""<div class="learn-card"><div class="learn-icon">📚</div><span class="learn-tag-paid">Class 10 • Package</span><h3>Class 10 Package</h3><p>Class 10 All Topics, Simulations and Numericals included hain.</p><p><b>600 Rs</b> - Full Class Access</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 10 - 600 Rs", key="p2"): st.session_state["selected_package"] = "Class 10"; st.rerun()
    with r2c3:
        st.markdown("""<div class="learn-card"><div class="learn-icon">📚</div><span class="learn-tag-paid">Class 11 • Package</span><h3>Class 11 Package</h3><p>Class 11 All Topics, Simulations and Numericals included hain.</p><p><b>700 Rs</b> - Full Class Access</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 11 - 700 Rs", key="p3"): st.session_state["selected_package"] = "Class 11"; st.rerun()
    with r2c4:
        st.markdown("""<div class="learn-card"><div class="learn-icon">📚</div><span class="learn-tag-paid">Class 12 • Package</span><h3>Class 12 Package</h3><p>Class 12 All Topics, Simulations and Numericals included hain.</p><p><b>800 Rs</b> - Full Class Access</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 12 - 800 Rs", key="p4"): st.session_state["selected_package"] = "Class 12"; st.rerun()
    if st.session_state["selected_package"]:
        show_buy_box(st.session_state["selected_package"])
        if st.button("❌ Band Karo", key="close_buy"): st.session_state["selected_package"] = None; st.rerun()

    st.markdown("---")
    st.subheader("Why Students Love Physics Lab?")
    st.write("✅ **Visual Learning** - Har topic me Animation aur Graph hai  •  ✅ **Slider se Seekho** - Khud values badal ke dekho  •  ✅ **Step by Step Numerical** - Har Numerical aasan hai")

# --- SIMULATIONS ---
elif menu == "🧪 Physics Simulations" or st.session_state.get("go_to") == "sim":
    st.subheader("Physics Simulations - Workspace")
    st.write("Select Class and Topic.")
    _classes = ["Class 9", "Class 10", "Class 11", "Class 12"]
    _default_class_idx = _classes.index(st.session_state["target_class"]) if st.session_state.get("target_class") in _classes else 0
    my_class = st.selectbox("Select Class", _classes, index=_default_class_idx)
    _target_topic_idx = st.session_state.get("target_topic") if st.session_state.get("target_class") == my_class else 0
    if _target_topic_idx is None:
        _target_topic_idx = 0
    if my_class == "Class 11":
        topic = st.selectbox("Select Topic", TOPICS["Class 11"], index=_target_topic_idx)
        if topic == "Projectile (FREE)":
            from topics.class11.projectile import show; show()
        else:
            # --- ADDED: CODE + DEVICE CHECK - SIRF YAHAN BADLA ---
            if check_code_unlock("Class 11"):
                st.info("Topic khul gaya - Yahan Topic ka show() aayega.")
            else:
                if st.button("Buy Class 11 - 700 Rs", key="sim_buy11"): st.session_state["selected_package"] = "Class 11"; st.rerun()
                if st.session_state["selected_package"] == "Class 11": show_buy_box("Class 11")
    elif my_class == "Class 9":
        topic = st.selectbox("Select Topic", TOPICS["Class 9"], index=_target_topic_idx)
        if topic == "Speed, Velocity and Acceleration (FREE)":
            from topics.class9.speed_velocity_acceleration import show; show()
        else:
            # --- ADDED: CODE + DEVICE CHECK - SIRF YAHAN BADLA ---
            if check_code_unlock("Class 9"):
                if topic == "Vernier Caliper (🔒 PAID)":
                    from topics.class9.vernier_caliper import show; show()
                elif topic == "Screw Gauge (🔒 PAID)":
                    from topics.class9.screw_gauge import show; show()
                elif topic == "Forces (🔒 PAID)":
                    from topics.class9.Forces import show; show()
                elif topic == "Friction (🔒 PAID)":
                    from topics.class9.Friction import show; show()
                else:
                    st.info(f"{topic} - VIP Unlocked. Iska content jald add hoga.")
            else:
                if st.button("Buy Class 9 - 550 Rs", key="sim_buy9"): st.session_state["selected_package"] = "Class 9"; st.rerun()
                if st.session_state["selected_package"] == "Class 9": show_buy_box("Class 9")
    elif my_class == "Class 10":
        topic = st.selectbox("Select Topic", TOPICS["Class 10"], index=_target_topic_idx)
        if topic == "Simple Pendulum (FREE)":
            from topics.class10.simple_pendulum import show; show()
        else:
            # --- ADDED: CODE + DEVICE CHECK - SIRF YAHAN BADLA ---
            if check_code_unlock("Class 10"):
                st.info("Topic khul gaya - Yahan Topic ka show() aayega.")
            else:
                if st.button("Buy Class 10 - 600 Rs", key="sim_buy10"): st.session_state["selected_package"] = "Class 10"; st.rerun()
                if st.session_state["selected_package"] == "Class 10": show_buy_box("Class 10")
    elif my_class == "Class 12":
        topic = st.selectbox("Select Topic", TOPICS["Class 12"], index=_target_topic_idx)
        if topic == "Coulomb's Law (FREE)":
            from topics.class12.coulombslaw import show; show()
        else:
            # --- ADDED: CODE + DEVICE CHECK - SIRF YAHAN BADLA ---
            if check_code_unlock("Class 12"):
                if topic == "Electric Field (🔒 PAID)":
                    from topics.class12.electric_field import show; show()
                elif topic == "Current & Circuits (🔒 PAID)":
                    from topics.class12.current_circuits import show; show()
                elif topic == "Kirchhoff's Law (🔒 PAID)":
                    from topics.class12.kirchhoffs_law import show; show()        
                else:
                    st.info("Topic khul gaya - Yahan Topic ka show() aayega.")
            else:
                if st.button("Buy Class 12 - 800 Rs", key="sim_buy12"): st.session_state["selected_package"] = "Class 12"; st.rerun()
                if st.session_state["selected_package"] == "Class 12": show_buy_box("Class 12")
    st.markdown("---")
    if st.button("⬅ Back to Dashboard", key="back_dashboard"):
        st.session_state["go_to"] = None; st.session_state["target_class"] = None; st.session_state["target_topic"] = None; st.rerun()

# --- PACKAGES ---
elif menu == "💰 Packages & Pricing":
    st.subheader("Packages & Pricing - Har Class Alag")
    st.write("Apni Class select karo. 1 dafa Payment, poori Class unlock. Naye Topics saath saath add hote jayenge.")
    p1, p2, p3, p4 = st.columns(4)
    with p1:
        st.markdown("""<div class="price-card"><h3>Class 9</h3><div class="price-big">550 Rs</div><p>Saare Topics • All Simulations<br>All Numericals • New Topics Add Hote Rahenge</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 9", key="buy9"): st.session_state["selected_package"] = "Class 9"; st.rerun()
    with p2:
        st.markdown("""<div class="price-card"><h3>Class 10</h3><div class="price-big">600 Rs</div><p>Saare Topics • All Simulations<br>All Numericals • New Topics Add Hote Rahenge</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 10", key="buy10"): st.session_state["selected_package"] = "Class 10"; st.rerun()
    with p3:
        st.markdown("""<div class="price-card"><h3>Class 11</h3><div class="price-big">700 Rs</div><p>Saare Topics • All Simulations<br>All Numericals • New Topics Add Hote Rahenge</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 11", key="buy11"): st.session_state["selected_package"] = "Class 11"; st.rerun()
    with p4:
        st.markdown("""<div class="price-card"><h3>Class 12</h3><div class="price-big">800 Rs</div><p>Saare Topics • All Simulations<br>All Numericals • New Topics Add Hote Rahenge</p></div>""", unsafe_allow_html=True)
        if st.button("Buy Class 12", key="buy12"): st.session_state["selected_package"] = "Class 12"; st.rerun()
    st.write("")
    st.success("🔥 **Full Access - Sab 4 Classes - Sirf 1,999 Rs (Bachat 651 Rs)** - Alag alag lene pe 2,650 Rs bante hain.")
    if st.button("Buy Full Access - 1,999 Rs", key="buy_full"): st.session_state["selected_package"] = "Full Access"; st.rerun()
    if st.session_state["selected_package"]:
        show_buy_box(st.session_state["selected_package"])
    st.write("**Payment:** Easypaisa - 03471885780 (Name: Shahzad Khalil) - WhatsApp pe Screenshot bhejo, Access mil jayega.")

# --- ADMIN PANEL - SIRF SIR KE LIYE ---
elif menu == "🔐 Admin Panel":
    st.subheader("🔐 Admin Panel - Sirf Sir Shahzad Ke Liye")
    pwd = st.text_input("Admin Password Dalo", type="password")
    if pwd == ADMIN_PASSWORD:
        st.success("Welcome Sir! Yahan se Naya Code banao.")
        st.markdown("### ➕ Naya Student Code Banao")
        a1, a2 = st.columns(2)
        with a1:
            new_name = st.text_input("Bache Ka Naam", placeholder="e.g. Ali")
            new_phone = st.text_input("WhatsApp Number", placeholder="e.g. 03001234567")
        with a2:
            new_access = st.selectbox("Konsi Class Deni Hai?", ["Class 9", "Class 10", "Class 11", "Class 12", "Full Access"])
        if st.button("✨ Code Banao", type="primary"):
            if not new_name:
                st.warning("Pehle Naam likho.")
            else:
                base = ''.join([c for c in new_name.upper() if c.isalpha()])[:3]
                if len(base) < 3:
                    base = (base + "XXX")[:3]
                class_num = "FULL" if new_access == "Full Access" else new_access.split()[-1]
                new_code = f"{base}{class_num}-{random.randint(1000,9999)}"
                all_codes = load_codes()
                while new_code in all_codes:
                    new_code = f"{base}{class_num}-{random.randint(1000,9999)}"
                all_codes[new_code] = {"name": new_name, "phone": new_phone, "access": new_access}
                save_codes(all_codes)
                st.success(f"✅ Code Ban Gaya! Bache ko ye bhejo: {new_code}")
                st.code(new_code)
                st.info(f"WhatsApp Message: Assalam-o-Alaikum {new_name}, Tumhara Code hai: {new_code}. App me Vernier kholo aur ye Code dalo.")
        st.markdown("---")
        st.markdown("### 📋 Saare Bane Hue Codes")
        all_codes = load_codes()
        if not all_codes:
            st.info("Abhi koi Code nahi bana. Upar se pehla Code banao.")
        else:
            for code, info in all_codes.items():
                locked = "🔒 Locked: " + str(locks.get(code, "Abhi kisi Mobile pe nahi chala")) if code in locks else "🟢 Abhi Lock nahi hua"
                c1, c2, c3 = st.columns([2, 2, 1])
                with c1:
                    st.write(f"**{code}** - {info.get('name','')} - {info.get('access','')}")
                with c2:
                    st.caption(f"{info.get('phone','')} | {locked}")
                with c3:
                    if st.button("🗑️ Delete", key=f"del_{code}"):
                        all_codes.pop(code, None)
                        save_codes(all_codes)
                        if code in locks:
                            locks.pop(code, None)
                            save_locks(locks)
                        st.rerun()
    elif pwd != "":
        st.error("❌ Galat Password")

# --- OTHER PAGES ---
elif menu == "🧮 Numerical Problems":
    st.subheader("Numerical Problems")
    st.write("Har Simulation me Step by Step Numerical diya gaya hai. Kisi bhi Simulation ko kholo aur neeche Numerical dekho.")
    st.info("Example: Pendulum - If L = 1 m, g = 10, T = 1.98 s. Coulomb's Law - If q1 = q2 = 5 uC, r = 1 m, F = 0.225 N.")
elif menu == "🔬 Interactive Experiments":
    st.subheader("Interactive Experiments")
    st.write("Sab Experiments PLAY Button se chalte hain. Slider hilao, PLAY dabao, aur dekho kya hota hai.")
    st.success("Available Experiments: Projectile, Pendulum, Spring, Coulomb's Law")
elif menu == "📊 Graphs & Visualizations":
    st.subheader("Graphs & Visualizations")
    st.write("Har Topic me Graph Slider ke saath badalta hai. Slider aur Graph ek hi line me hain taake concept saaf nazar aaye.")
elif menu == "📚 Learning Resources":
    st.subheader("Learning Resources")
    st.write("**Formula Sheet:**")
    st.code("Projectile: R = v^2 sin2θ / g  |  Pendulum: T = 2pi sqrt(L/g)  |  Coulomb: F = k q1 q2 / r^2  |  Spring: F = -k x")
    st.write("**Tips:** Roz 1 Topic, 1 Simulation, 1 Numerical karo. Physics aasan ho jayegi.")
elif menu == "👨‍🏫 About Teacher":
    st.markdown("""<div style="background:linear-gradient(135deg,#0A2540,#2563EB);border-radius:16px;padding:28px;color:white;"><h1 style="color:white;margin:0;">👨‍🏫 Sir Shahzad</h1><p style="color:#BFDBFE;font-size:16px;margin:6px 0 0 0;">Physics Teacher • Class 9 • 10 • 11 • 12</p><p style="color:white;font-size:15px;margin-top:14px;">Physics ko aasan, visual aur mazedar banane ka mission hai. Har topic ko Slider, Graph aur Animation se samjhaya jata hai, taake ratta na lagana pare, concept samajh aa jaye.</p></div>""", unsafe_allow_html=True)
    st.write("")
    c1, c2, c3 = st.columns(3)
    with c1: st.markdown("""<div style="background:#EFF6FF;border:1px solid #BFDBFE;border-radius:14px;padding:16px;text-align:center;"><div style="font-size:28px;">🎯</div><h3 style="color:#1E40AF;">Concept First</h3><p style="font-size:14px;color:#475569;">Ratta Nahi, Samajh Ke Seekho</p></div>""", unsafe_allow_html=True)
    with c2: st.markdown("""<div style="background:#F0FDF4;border:1px solid #BBF7D0;border-radius:14px;padding:16px;text-align:center;"><div style="font-size:28px;">🧪</div><h3 style="color:#166534;">Learn By Doing</h3><p style="font-size:14px;color:#475569;">Khud Karke Dekho, Khud Seekho</p></div>""", unsafe_allow_html=True)
    with c3: st.markdown("""<div style="background:#FFFBEB;border:1px solid #FDE68A;border-radius:14px;padding:16px;text-align:center;"><div style="font-size:28px;">🏆</div><h3 style="color:#92400E;">Exam Ready</h3><p style="font-size:14px;color:#475569;">Numerical + Past Paper Tayyari</p></div>""", unsafe_allow_html=True)
    st.write("")
    st.write("**Mera Tareeka:** 1. Dekho - Simulation Dekho • 2. Karo - Slider Hilao • 3. Seekho - Numerical Khud Karo")
    st.write("**Tagline:** Physics Dekho Aur Seekho")

st.markdown("---")
st.caption("Made by Sir Shahzad  |  Physics Lab  |  Physics Dekho Aur Seekho")