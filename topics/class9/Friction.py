import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER - SAME AS WORK & ENERGY ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px; color:white;">
        <div style="font-size:13px; opacity:0.8;">CLASS 9 • PHYSICS • CHAPTER 2</div>
        <h1 style="margin:4px 0 4px 0; color:white; font-size:32px;">🧱 Friction</h1>
        <p style="margin:0;color:white ! important; opacity:1; font-size:15px;font-weight:500;">Cheez kyun ruk jati hai? Zameen kyun rokta hai? Aaj Friction pakka kar lo.</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Jab koi cheez zameen pe phisalti hai, to zameen usko **ulta dhakka** deti hai. Usi ulte dhakke ko **Friction** kehte hain. Isi wajah se chalta hua ball khud ruk jata hai.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**🧲 1. Friction Kya Hai?**\n\n`Friction = μ × N`\n\nμ = Mu (khurdurapan), N = Normal Force")
    with c2:
        st.markdown("**⚡ 2. Static vs Kinetic**\n\n`Static = Ruki hui cheez`\n\n`Kinetic = Chalti hui cheez`\n\nStatic hamesha zyada hota hai.")
    with c3:
        st.markdown("**🔥 3. Normal Force Kya Hai?**\n\n`N = m × g`\n\nJitni bhari cheez, utni zyada Friction.")

    st.success("**Yaad Rakhne Wala Rule:**\n- Zameen khurduri → Friction zyada → Cheez jaldi rukegi\n- Zameen chikni (barf) → Friction kam → Cheez door tak jayegi\n- Friction hamesha harkat ke khilaaf lagti hai")

    # ---------- 2 + 3. SLIDER + GRAPH - EK HI VIEW ME SATH SATH ----------
    st.subheader("2. Khud Khel Ke Seekho - Slider + Graph Sath Sath")
    st.caption("Left se slider hilao, Right me graph foran badlega.")

    left, right = st.columns([1, 1.2])

    with left:
        m = st.slider("Mass (m) - Kitni Bhari? (kg)", 1, 20, 10)
        mu = st.slider("Mu (μ) - Zameen Kitni Khurduri Hai?", 0.0, 1.0, 0.4, step=0.05)
        F = st.slider("Tumhari Force (F) (N)", 0, 100, 50)
        t = st.slider("Time (t) (Second)", 1, 10, 5)

        g = 10
        N = m * g
        friction_force = mu * N
        net = max(0, F - friction_force)
        accel = net / m if m > 0 else 0
        dist = 0.5 * accel * t**2

        m1, m2 = st.columns(2)
        m1.metric("Normal Force (N)", f"{N:.1f} N")
        m2.metric("Friction Force", f"{friction_force:.1f} N")
        m3, m4 = st.columns(2)
        m3.metric("Net Force", f"{net:.1f} N")
        m4.metric("Acceleration", f"{accel:.2f} m/s²")
        if F <= friction_force:
            st.warning("Force Friction se kam hai, cheez hilegi hi nahi. Pehle zyada zor lagao.")
        else:
            st.success(f"Friction = {mu} × {N:.0f} = {friction_force:.1f} N, Net = {F} - {friction_force:.1f} = {net:.1f} N")

    with right:
        st.write("**📈 Graph - Aankhon Se Dekho**")
        masses = np.linspace(1, 20, 100)
        frictions = mu * masses * g
        fig, ax = plt.subplots(figsize=(6, 3.4))
        ax.plot(masses, frictions, color="#2563EB", linewidth=3)
        ax.fill_between(masses, frictions, color="#2563EB", alpha=0.08)
        ax.scatter([m], [friction_force], color="#FF6B00", s=140, zorder=5)
        ax.set_xlabel("Mass (kg)")
        ax.set_ylabel("Friction Force (N)")
        ax.set_title(f"Friction vs Mass (Mu = {mu})", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, 21)
        ax.set_ylim(0, max(max(frictions)*1.1, 5))
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        st.caption("Line seedhi upar ja rahi hai. Mass barhao, Friction barhegi.")

    # ---------- 4. ANIMATION - SLOW MOTION ----------
    st.subheader("4. Animation - Box Ko Dhakelo, Friction Rokega")
    st.caption("PLAY dabao. Mu zyada hoga to box jaldi rukega, Mu kam hoga to door tak jayega.")
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:120px; background:#F3F4F6; border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div id="block" style="position:absolute; bottom:20px; left:10px; width:52px; height:52px; background:#2563EB; border-radius:10px; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:24px;">📦</div>
        <div style="position:absolute; bottom:18px; left:0; right:0; height:2px; background:#9CA3AF;"></div>
        <div style="position:absolute; top:10px; left:0; right:0; font-weight:bold; font-size:13px;">Force {F} N • Friction {friction_force:.1f} N • Mu {mu}</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playB()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="stopB()" style="flex:1; background:#DC2626; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">⏹ STOP</button>
        <button onclick="resetB()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="wtxt" style="font-weight:bold;">Distance = 0.0 m | Friction = {friction_force:.1f} N</p>
    </div>
    <script>
      var pos=10; var playingB=false; var timerB=null; var maxPos=360;
      var fric={friction_force}; var muv={mu};
      function drawB(){{
        document.getElementById("block").style.left = pos+"px";
        var dist = (pos-10)/350*20;
        document.getElementById("wtxt").innerText = "Distance = "+dist.toFixed(1)+" m | Friction = "+fric.toFixed(1)+" N";
      }}
      function playB(){{ if(playingB) return; playingB=true; timerB=setInterval(function(){{ pos+=0.6; if(pos>=maxPos){{ pos=10; }} drawB(); }},40); }}
      function stopB(){{ playingB=false; clearInterval(timerB); }}
      function resetB(){{ stopB(); pos=10; drawB(); }}
      drawB();
    </script>
    """
    components.html(anim_html, height=260)

    # ---------- 5. NUMERICAL ----------
    st.subheader("5. Numerical - Board Wala Sawal")
    st.markdown("**Q: 10 kg ke box ka Mu = 0.4 hai. Friction Force kitni hogi? (g = 10)**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `N = m × g, Friction = μ × N`
        **Step 2 - Values:** m = 10 kg, g = 10, μ = 0.4
        **Step 3 - Normal Force:** `N = 10 × 10 = 100 N`
        **Step 4 - Hal:** `Friction = 0.4 × 100 = 40 N`
        **Answer: 40 N**
        """)

    # ---------- 6. MCQs - BLUE BUTTON ----------
    st.subheader("6. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Friction ka formula kya hai?", ["Friction = μ × N", "Friction = m × a", "Friction = F / d"], key="fr_q1")
    if st.button("Q1 Check Karo", key="fr_b1", type="primary"):
        if q1 == "Friction = μ × N":
            st.success("✅ Sahi! Tumhe formula aa gaya.")
        else:
            st.error("❌ Galat. Sahi jawab: Friction = μ × N")

    q2 = st.radio("Q2. Barf pe Friction kaisa hota hai?", ["Bohat zyada", "Bohat kam", "Same"], key="fr_q2")
    if st.button("Q2 Check Karo", key="fr_b2", type="primary"):
        if q2 == "Bohat kam":
            st.success("✅ Bilkul sahi! Barf chikni hoti hai, isliye phisalte hain.")
        else:
            st.error("❌ Galat. Barf pe Friction kam hota hai.")

    q3 = st.radio("Q3. Friction kis taraf lagti hai?", ["Harkat ki taraf", "Harkat ke khilaaf (Opposite)", "Neeche ki taraf"], key="fr_q3")
    if st.button("Q3 Check Karo", key="fr_b3", type="primary"):
        if q3 == "Harkat ke khilaaf (Opposite)":
            st.success("✅ Perfect! Friction hamesha rokta hai.")
        else:
            st.error("❌ Galat. Sahi jawab: Friction hamesha harkat ke khilaaf lagti hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Friction ka concept, graph, animation aur MCQs mukammal kar liye.")