import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER - CHAPTER NAHI LIKHA ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 10 • PHYSICS</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">🕰️ Simple Pendulum</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Dori lambi to jhoola slow, dori choti to jhoola tez. Wazan se koi farq nahi parta.</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Ek dhaage se latka hua wazan jab aage-peeche jhoolta hai to usko **Simple Pendulum** kehte hain. Ek taraf se dusri taraf aur wapis aana **1 Oscillation** hota hai. Usme lagne wala time **Time Period (T)** hota hai.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**⏱️ 1. Time Period (T)**\n\n1 jhoole me kitna time laga?\n\n`T = 2π × √(L / g)`")
    with c2:
        st.markdown("**📏 2. Length (L)**\n\nDori kitni lambi hai?\n\nLambi dori = Slow jhoola")
    with c3:
        st.markdown("**⚖️ 3. Mass**\n\nWazan kitna hai?\n\nWazan se T pe **koi farq nahi** parta")

    st.success("**Yaad Rakhne Wala Rule:**\n- **Lambi dori** = Time Period **zyada** = Jhoola **slow**\n- **Choti dori** = Time Period **kam** = Jhoola **tez**\n- **Wazan** badal do, Time Period **wahi** rahega\n- **g = 9.8 m/s²**")

    # ---------- 2 + 3. SLIDER AUR GRAPH SATH SATH ----------
    st.subheader("2. Slider + Graph - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf graph sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        L = st.slider("Length (L) - Dori Kitni Lambi Hai? (m)", 0.1, 3.0, 1.0)
        mass = st.slider("Mass - Wazan Kitna Hai? (kg)", 0.1, 5.0, 1.0)
        g = 9.8
        T = 2 * math.pi * math.sqrt(L / g)
        freq = 1 / T if T > 0 else 0
        m1, m2 = st.columns(2)
        m1.metric("Time Period (T)", f"{T:.2f} sec")
        m2.metric("Frequency", f"{freq:.2f} Hz")
        m3, m4 = st.columns(2)
        m3.metric("Length (L)", f"{L} m")
        m4.metric("Mass", f"{mass} kg")
        if L < 0.7:
            st.info(f"Dori choti hai ({L} m), isliye jhoola tez hai. T = {T:.2f} sec")
        elif L > 1.8:
            st.warning(f"Dori lambi hai ({L} m), isliye jhoola slow hai. T = {T:.2f} sec")
        else:
            st.success(f"Dori medium hai. T = {T:.2f} sec")
        st.caption("Mass badal ke dekho, T nahi badlega!")

    with right:
        st.caption("Ye leher hi pendulum ka jhoola hai. Oopar-neeche = Aage-peeche")
        t_vals = np.linspace(0, 4, 200)
        # Amplitude 1 se, Time Period T se
        y_vals = np.sin(2 * math.pi * t_vals / T) if T > 0 else np.zeros(200)
        fig, ax = plt.subplots(figsize=(4.5, 3.2))
        ax.plot(t_vals, y_vals, color="#2563EB", linewidth=3)
        ax.fill_between(t_vals, y_vals, color="#2563EB", alpha=0.08)
        ax.axhline(0, color="#94A3B8", linewidth=1)
        ax.set_xlabel("Time (sec)")
        ax.set_ylabel("Position")
        ax.set_title("Pendulum Ka Jhoola", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, 4)
        ax.set_ylim(-1.3, 1.3)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)

    # ---------- 4. ANIMATION ----------
    # ---------- 4. ANIMATION ----------
    st.subheader("3. Animation - Pendulum Hilao")
    st.caption("PLAY dabao. Pendulum jhoolega, lambi dori pe slow, choti dori pe tez.")
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:220px; background:linear-gradient(#DBEAFE,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; top:18px; left:50%; transform:translateX(-50%); width:44px; height:8px; background:#0A2540; border-radius:4px; z-index:2;"></div>
        <div id="pendulum" style="position:absolute; top:22px; left:50%; width:3px; height:130px; transform-origin:top center;">
          <div style="width:3px; height:110px; background:#0A2540; margin:auto;"></div>
          <div style="width:38px; height:38px; background:#DC2626; border-radius:50%; margin-left:-17px; margin-top:-2px; display:flex; align-items:center; justify-content:center; color:white; font-weight:bold; font-size:11px;">{mass:.1f}kg</div>
        </div>
        <div style="position:absolute; top:6px; left:0; right:0; font-weight:bold; font-size:12px;">L = {L} m • T = {T:.2f} sec • Mass = {mass} kg</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playPen()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="stopPen()" style="flex:1; background:#DC2626; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">⏹ STOP</button>
        <button onclick="resetPen()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="ptxt2" style="font-weight:bold;">Time Period = {T:.2f} sec</p>
    </div>
    <script>
      var ang=0; var playingPen=false; var timerPen=null; var dir=1;
      var Tval = {T};
      var speed = 1.2 / Tval;
      function drawPen(){{
        document.getElementById("pendulum").style.transform = "translateX(-50%) rotate(" + ang + "deg)";
      }}
      function playPen(){{ if(playingPen) return; playingPen=true; timerPen=setInterval(function(){{ ang += dir*speed*2; if(ang>28) dir=-1; if(ang<-28) dir=1; drawPen(); }},30); }}
      function stopPen(){{ playingPen=false; clearInterval(timerPen); }}
      function resetPen(){{ stopPen(); ang=0; drawPen(); }}
      drawPen();
    </script>
    """
    components.html(anim_html, height=330)

    # ---------- 5. NUMERICAL ----------
    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Agar dori ki lambai 1 m hai aur g = 10 m/s² hai, to Time Period kitna hoga?**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `T = 2π × √(L / g)`
        **Step 2 - Values:** L = 1 m, g = 10, π = 3.14
        **Step 3 - Hal:** `T = 2 × 3.14 × √(1 / 10) = 6.28 × 0.316`
        **Answer: T = 1.98 sec**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("5. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Dori lambi karo to Time Period kya hoga?", ["Kam hoga", "Zyada hoga", "Same rahega"], key="pen_q1")
    if st.button("Q1 Check Karo", key="pen_b1"):
        if q1 == "Zyada hoga":
            st.success("✅ Sahi! Lambi dori = Zyada Time Period = Slow jhoola.")
        else:
            st.error("❌ Galat. Sahi jawab: Zyada hoga")

    q2 = st.radio("Q2. Wazan barhane se Time Period pe kya farq parega?", ["Badh jayega", "Kam ho jayega", "Koi farq nahi parega"], key="pen_q2")
    if st.button("Q2 Check Karo", key="pen_b2"):
        if q2 == "Koi farq nahi parega":
            st.success("✅ Bilkul sahi! Mass se Time Period pe koi farq nahi parta.")
        else:
            st.error("❌ Galat. Mass se koi farq nahi parta.")

    q3 = st.radio("Q3. Time Period ka formula kya hai?", ["T = 2π √(L/g)", "T = 2π √(g/L)", "T = π √(L/g)"], key="pen_q3")
    if st.button("Q3 Check Karo", key="pen_b3"):
        if q3 == "T = 2π √(L/g)":
            st.success("✅ Perfect! T = 2π √(L/g) hota hai.")
        else:
            st.error("❌ Galat. Sahi formula: T = 2π √(L/g)")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Simple Pendulum mukammal kar liya.")