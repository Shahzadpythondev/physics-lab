import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components

def show():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 12 • PHYSICS • VIP TOPIC 🔒</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">🔀 Kirchhoff's Law</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Junction pe current ghayab nahi hota, jitna aya utna hi gaya.</div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Jahan 2-3 wires milti hain usay **Junction** kehte hain. Wahan current rukta nahi, bant jata hai ya mil jata hai. **Andar ane wala Current = Bahar jane wala Current.**")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**➡️ 1. KCL - Current Law**\n\nJunction pe\n\n**Current In = Current Out**")
    with c2:
        st.markdown("**🔋 2. KVL - Voltage Law**\n\nBand loop me\n\n**Sab Voltage ka sum = 0**")
    with c3:
        st.markdown("**📏 3. Formula**\n\nIs topic ka main formula\n\n`I3 = I1 + I2`")

    st.success("**Yaad Rakhne Wala Rule:**\n- **KCL:** Junction pe charge jama nahi hota\n- **I1 + I2 andar** aye to **I3 = I1 + I2 bahar** jayega\n- **KVL:** Poora chakkar laga ke wapis ao to Voltage ka total **0**\n- Ye law bare circuits hal karne ke kaam ata hai, jahan Ohm's Law akela kaafi nahi hota")

    st.subheader("2. Slider + Graph - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf graph sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        I1 = st.slider("Current 1 (I1) - Pehli Wire Se Ane Wala (A)", 1, 10, 3)
        I2 = st.slider("Current 2 (I2) - Dusri Wire Se Ane Wala (A)", 1, 10, 2)
        I3 = I1 + I2
        m1, m2 = st.columns(2)
        m1.metric("Andar Aya (I1+I2)", f"{I3} A")
        m2.metric("Bahar Gaya (I3)", f"{I3} A")
        m3, m4 = st.columns(2)
        m3.metric("I1", f"{I1} A")
        m4.metric("I2", f"{I2} A")
        st.success(f"✅ Hisab barabar hai! {I1} + {I2} = {I3} A andar, {I3} A bahar. Current ghayab nahi hua.")

    with right:
        st.caption("I3 hamesha I1 aur I2 ke barabar jama hoga")
        fig, ax = plt.subplots(figsize=(4.5, 3.2))
        labels = ["I1\nAndar", "I2\nAndar", "I3\nBahar"]
        values = [I1, I2, I3]
        colors = ["#2563EB", "#7C3AED", "#DC2626"]
        bars = ax.bar(labels, values, color=colors, width=0.55)
        for bar, val in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width()/2, val + 0.3, f"{val} A", ha="center", weight="bold", color="#0A2540")
        ax.set_ylabel("Current (A)")
        ax.set_title("Junction Pe Current: In = Out", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(axis="y", alpha=0.3)
        ax.set_ylim(0, max(values)*1.25)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)

    st.subheader("3. Animation - Junction Dekho")
    st.caption("PLAY dabao. 2 taraf se current slow slow ayega, mil ke ek taraf bahar jayega.")
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <style>
        @keyframes inLeft {{ 0%{{left:12%;opacity:0;}} 15%{{opacity:1;}} 100%{{left:47%;opacity:0;}} }}
        @keyframes inTop {{ 0%{{top:14%;opacity:0;}} 15%{{opacity:1;}} 100%{{top:47%;opacity:0;}} }}
        @keyframes outRight {{ 0%{{left:53%;opacity:0;}} 15%{{opacity:1;}} 100%{{left:88%;opacity:0;}} }}
        .dot {{ position:absolute; transform:translate(-50%,-50%); width:26px; height:26px; background:#2563EB; border-radius:50%; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:14px; animation-duration:2.8s; animation-timing-function:linear; animation-iteration-count:infinite; animation-play-state:paused; }}
      </style>
      <div style="position:relative; width:100%; max-width:440px; height:200px; background:linear-gradient(#EFF6FF,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:12px;">I1 = {I1} A &nbsp;+&nbsp; I2 = {I2} A &nbsp;=&nbsp; I3 = {I3} A</div>
        <div style="position:absolute; top:50%; left:8%; right:8%; height:5px; background:#92400E; transform:translateY(-50%);"></div>
        <div style="position:absolute; top:12%; bottom:50%; left:50%; width:5px; background:#92400E; transform:translateX(-50%);"></div>
        <div class="dot" style="top:50%; left:12%; animation-name:inLeft;">{I1}</div>
        <div class="dot" style="top:50%; left:12%; animation-name:inLeft; animation-delay:1.4s; background:#7C3AED;">{I1}</div>
        <div class="dot" style="top:14%; left:50%; animation-name:inTop; background:#7C3AED;">{I2}</div>
        <div class="dot" style="top:14%; left:50%; animation-name:inTop; animation-delay:1.4s;">{I2}</div>
        <div class="dot" style="top:50%; left:53%; width:34px; height:34px; background:#DC2626; animation-name:outRight;">{I3}</div>
        <div class="dot" style="top:50%; left:53%; width:34px; height:34px; background:#DC2626; animation-name:outRight; animation-delay:1.4s;">{I3}</div>
        <div style="position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); width:18px; height:18px; background:#0A2540; border-radius:50%; border:3px solid white; z-index:2;"></div>
        <div style="position:absolute; bottom:8px; left:0; right:0; font-size:12px; font-weight:bold; color:#64748B;">2 Current andar ➡️ Junction ➡️ 1 Bara Current bahar</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playK()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="resetK()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="ktxt" style="font-weight:bold;">PLAY dabao...</p>
    </div>
    <script>
      function playK(){{ document.querySelectorAll(".dot").forEach(function(d){{d.style.animationPlayState="running";}}); document.getElementById("ktxt").innerText="Slow slow current junction pe mil raha hai... In = Out!"; }}
      function resetK(){{ document.querySelectorAll(".dot").forEach(function(d){{d.style.animationPlayState="paused";}}); document.getElementById("ktxt").innerText="PLAY dabao..."; }}
    </script>
    """
    components.html(anim_html, height=320)

    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Junction pe I1 = 3 A aur I2 = 2 A andar aa rahe hain. Bahar jane wala I3 kitna hoga?**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula (KCL):** `Current In = Current Out`
        **Step 2 - Values:** I1 = 3 A, I2 = 2 A
        **Step 3 - Hal:** `I3 = I1 + I2 = 3 + 2 = 5`
        **Answer: I3 = 5 A**
        """)

    st.subheader("5. Apna Test Do - MCQs")
    q1 = st.radio("Q1. Junction pe kya barabar hota hai?", ["Current In = Current Out", "Voltage = Resistance", "Power = Current"], key="k_q1")
    if st.button("Q1 Check Karo", key="k_b1", type="primary"):
        st.success("✅ Sahi! KCL yahi kehta hai.") if q1 == "Current In = Current Out" else st.error("❌ Galat. Current In = Current Out hota hai.")

    q2 = st.radio("Q2. I1 = 4 A, I2 = 1 A andar aye to I3 kitna bahar jayega?", ["3 A", "5 A", "4 A"], key="k_q2")
    if st.button("Q2 Check Karo", key="k_b2", type="primary"):
        st.success("✅ Bilkul sahi! 4 + 1 = 5 A") if q2 == "5 A" else st.error("❌ Galat. I3 = 4 + 1 = 5 A hoga.")

    q3 = st.radio("Q3. KVL kis ke bare me hai?", ["Band loop me Voltage ka sum = 0", "Current ghayab ho jata hai", "Resistance hamesha 0 hoti hai"], key="k_q3")
    if st.button("Q3 Check Karo", key="k_b3", type="primary"):
        st.success("✅ Perfect! KVL yahi hai.") if q3 == "Band loop me Voltage ka sum = 0" else st.error("❌ Galat. KVL: Voltage ka sum = 0 hota hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Kirchhoff's Law mukammal kar liya.")