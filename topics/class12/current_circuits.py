import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components

def show():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 12 • PHYSICS • VIP TOPIC 🔒</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">🔌 Current & Circuits</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Battery dhakka degi, rukawat roke gi, current behey ga aur bulb jale ga.</div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** **Voltage (V)** battery ka dhakka hai. **Resistance (R)** wire ki rukawat hai. **Current (I)** wo flow hai jo is dhakke se behta hai. Circuit band ho to current behta hai, khula ho to ruk jata hai.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**🔋 1. Voltage (V)**\n\nBattery ka dhakka\n\n**V zyada = Current zyada**")
    with c2:
        st.markdown("**🚧 2. Resistance (R)**\n\nWire ki rukawat\n\n**R zyada = Current kam**")
    with c3:
        st.markdown("**📏 3. Formula**\n\nOhm's Law\n\n`V = I × R`  ya  `I = V / R`")

    st.success("**Yaad Rakhne Wala Rule:**\n- **I = V / R**, Current Ampere (A) me hota hai\n- **V double** karo to **I double**\n- **R double** karo to **I aadha**\n- **Power P = V × I**, is se pata chalta hai bulb kitna tez jale ga")

    st.subheader("2. Slider + Graph - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf graph sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        V = st.slider("Voltage (V) - Battery Ka Dhakka (Volt)", 1, 24, 12)
        R = st.slider("Resistance (R) - Rukawat (Ohm Ω)", 1, 20, 4)
        I = V / R
        P = V * I
        m1, m2 = st.columns(2)
        m1.metric("Current (I)", f"{I:.2f} A")
        m2.metric("Power (P)", f"{P:.1f} W")
        m3, m4 = st.columns(2)
        m3.metric("Voltage (V)", f"{V} V")
        m4.metric("Resistance (R)", f"{R} Ω")
        if I >= 3:
            st.warning(f"Current zyada hai {I:.2f} A - Bulb boht tez jale ga! 💡")
        elif I >= 1:
            st.success(f"Current theek hai {I:.2f} A - Bulb achi roshni de ga.")
        else:
            st.info(f"Current kam hai {I:.2f} A - Bulb halka jale ga.")

    with right:
        st.caption("Voltage barhao, line upar jayegi = Current barhe ga")
        V_vals = np.linspace(0, 24, 100)
        I_vals = V_vals / R
        fig, ax = plt.subplots(figsize=(4.5, 3.2))
        ax.plot(V_vals, I_vals, color="#F59E0B", linewidth=3)
        ax.fill_between(V_vals, I_vals, color="#F59E0B", alpha=0.12)
        ax.plot([V], [I], marker="o", color="#DC2626", markersize=9)
        ax.annotate(f"I = {I:.2f} A", xy=(V, I), xytext=(V+1, I+0.2), fontsize=10, color="#DC2626", weight="bold")
        ax.set_xlabel("Voltage (V) - Volt")
        ax.set_ylabel("Current (I) - Ampere")
        ax.set_title("Current vs Voltage (Ohm's Law)", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, 24)
        ax.set_ylim(0, max(I_vals)*1.2 if max(I_vals) > 0 else 1)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)

    st.subheader("3. Animation - Circuit Dekho")
    st.caption("PLAY dabao. Electrons slow slow wire me behte hue bulb tak jayenge.")
    bulb = "💡" if I >= 1 else "🔦"
    glow = "0 0 35px 12px #FDE68A" if I >= 3 else ("0 0 22px 7px #FDE68A" if I >= 1 else "0 0 8px 2px #E5E7EB")
    dots = ""
    for d in [0, 0.6, 1.2, 1.8, 2.4]:
        dots += f'<div class="electron" style="animation-delay:{d}s;">-</div>'
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <style>
        @keyframes flow {{ 0%{{left:14%;opacity:0;}} 10%{{opacity:1;}} 90%{{opacity:1;}} 100%{{left:78%;opacity:0;}} }}
        .electron {{ position:absolute; top:50%; left:14%; transform:translate(-50%,-50%); width:24px; height:24px; background:#2563EB; border-radius:50%; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:16px; animation-name:flow; animation-duration:3s; animation-timing-function:linear; animation-iteration-count:infinite; animation-play-state:paused; }}
      </style>
      <div style="position:relative; width:100%; max-width:440px; height:190px; background:linear-gradient(#FFFBEB,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:12px;">V = {V} V • R = {R} Ω • I = {I:.2f} A</div>
        <div style="position:absolute; top:50%; left:14%; right:16%; height:5px; background:#92400E; transform:translateY(-50%); border-radius:5px;"></div>
        {dots}
        <div style="position:absolute; top:50%; left:8%; transform:translate(-50%,-50%); font-size:34px;">🔋</div>
        <div style="position:absolute; top:50%; left:88%; transform:translate(-50%,-50%); width:56px; height:56px; background:#FFFBEB; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:34px; box-shadow:{glow};">{bulb}</div>
        <div style="position:absolute; bottom:8px; left:0; right:0; font-size:12px; font-weight:bold; color:#64748B;">Battery ➡️ Current behta hai ➡️ Bulb jalta hai</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playC()" style="flex:1; background:#F59E0B; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="resetC()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="ctxt" style="font-weight:bold;">PLAY dabao...</p>
    </div>
    <script>
      function playC(){{ document.querySelectorAll(".electron").forEach(function(d){{d.style.animationPlayState="running";}}); document.getElementById("ctxt").innerText="Slow slow electrons beh rahe hain... Current chal raha hai!"; }}
      function resetC(){{ document.querySelectorAll(".electron").forEach(function(d){{d.style.animationPlayState="paused";}}); document.getElementById("ctxt").innerText="PLAY dabao..."; }}
    </script>
    """
    components.html(anim_html, height=310)

    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Agar V = 12 V hai aur R = 4 Ω hai, to Current kitna hoga?**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `I = V / R`
        **Step 2 - Values:** V = 12, R = 4
        **Step 3 - Hal:** `I = 12 / 4 = 3`
        **Answer: I = 3 A**
        """)

    st.subheader("5. Apna Test Do - MCQs")
    q1 = st.radio("Q1. Ohm's Law ka formula kya hai?", ["V = IR", "F = ma", "E = kQ/r²"], key="cc_q1")
    if st.button("Q1 Check Karo", key="cc_b1", type="primary"):
        st.success("✅ Sahi! V = IR hota hai.") if q1 == "V = IR" else st.error("❌ Galat. V = IR hota hai.")

    q2 = st.radio("Q2. Resistance double karo to Current kya hoga?", ["Double", "Aadha", "Same rahega"], key="cc_q2")
    if st.button("Q2 Check Karo", key="cc_b2", type="primary"):
        st.success("✅ Bilkul sahi! R double, I aadha.") if q2 == "Aadha" else st.error("❌ Galat. Current aadha ho jata hai.")

    q3 = st.radio("Q3. Voltage barhao to Current kya hoga?", ["Barhe ga", "Kam hoga", "Ruk jayega"], key="cc_q3")
    if st.button("Q3 Check Karo", key="cc_b3", type="primary"):
        st.success("✅ Perfect! V zyada, I zyada.") if q3 == "Barhe ga" else st.error("❌ Galat. Current barhe ga.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Current & Circuits mukammal kar liya.")