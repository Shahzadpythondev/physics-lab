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
        <h1 style="margin:4px 0 4px 0; color:white; font-size:32px;">💪 Forces</h1>
        <p style="margin:0;color:white ! important; opacity:1; font-size:15px;font-weight:500;">Force lagao to cheez hilti hai, rok do to ruk jati hai. Aaj F = ma pakka kar lo.</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Jab tum kisi cheez ko **dhakka** dete ho ya **kheench**te ho, to tum **Force** laga rahe ho. Agar cheez hili hi nahi, to uska matlab Friction ne tumhari Force ko rok liya.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**🧲 1. Force Kya Hai?**\n\n`F = m × a`\n\nF = Force, m = Mass, a = Acceleration")
    with c2:
        st.markdown("**⚡ 2. Net Force Kya Hai?**\n\n`Net F = Lagai Hui Force - Friction`\n\nAsal me kaam Net Force hi karti hai.")
    with c3:
        st.markdown("**🔥 3. Friction Kya Hai?**\n\n`Friction = Rukawat`\n\nZameen hamesha cheez ko rokne ki koshish karti hai.")

    st.success("**Yaad Rakhne Wala Rule:**\n- Force zyada → Acceleration zyada\n- Mass zyada → Acceleration kam\n- Friction hamesha harkat ke khilaaf lagti hai")

    # ---------- 2 + 3. SLIDER + GRAPH - EK HI VIEW ME SATH SATH ----------
    st.subheader("2. Khud Khel Ke Seekho - Slider + Graph Sath Sath")
    st.caption("Left se slider hilao, Right me graph foran badlega.")

    # Pehle values ke liye slider - columns me
    left, right = st.columns([1, 1.2])

    with left:
        m = st.slider("Mass (m) - Kitni Bhari? (kg)", 1, 20, 5)
        F = st.slider("Tumhari Force (F) (N)", 0, 100, 50)
        fric = st.slider("Friction (N)", 0, 40, 10)
        t = st.slider("Time (t) (Second)", 1, 10, 5)

        net = max(0, F - fric)
        accel = net / m if m > 0 else 0
        dist = 0.5 * accel * t**2
        vel = accel * t

        m1, m2 = st.columns(2)
        m1.metric("Net Force", f"{net:.1f} N")
        m2.metric("Acceleration", f"{accel:.2f} m/s²")
        m3, m4 = st.columns(2)
        m3.metric("Distance", f"{dist:.1f} m")
        m4.metric("Velocity", f"{vel:.1f} m/s")
        if F <= fric:
            st.warning("Force Friction se kam hai, cheez hilegi hi nahi.")
        else:
            st.success(f"Net F = {F} - {fric} = {net} N, a = {net} / {m} = {accel:.2f} m/s²")

    with right:
        st.write("**📈 Graph - Aankhon Se Dekho**")
        x = np.linspace(0, 100, 100)
        y = x / m
        fig, ax = plt.subplots(figsize=(6, 3.4))
        ax.plot(x, y, color="#2563EB", linewidth=3)
        ax.fill_between(x, y, color="#2563EB", alpha=0.08)
        ax.scatter([F], [accel], color="#FF6B00", s=140, zorder=5)
        ax.set_xlabel("Force (N)")
        ax.set_ylabel("Acceleration (m/s²)")
        ax.set_title(f"Force vs Acceleration (Mass = {m} kg)", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, 105)
        ax.set_ylim(0, max(max(y)*1.1, 5))
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        st.caption("Line seedhi upar ja rahi hai. Force barhao, Acceleration barhegi.")

    # ---------- 4. ANIMATION - SLOW MOTION ----------
    st.subheader("4. Animation - Block Ko Dhakelo")
    st.caption("PLAY dabao. Block ab aahista aahista aage jayega.")
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:120px; background:#F3F4F6; border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div id="block" style="position:absolute; bottom:20px; left:10px; width:52px; height:52px; background:#2563EB; border-radius:10px; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:24px;">📦</div>
        <div style="position:absolute; bottom:18px; left:0; right:0; height:2px; background:#9CA3AF;"></div>
        <div style="position:absolute; top:10px; left:0; right:0; font-weight:bold; font-size:13px;">Force {F} N • Friction {fric} N • Net {net} N</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playB()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="stopB()" style="flex:1; background:#DC2626; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">⏹ STOP</button>
        <button onclick="resetB()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="wtxt" style="font-weight:bold;">Distance = 0.0 m | Acceleration = {accel:.2f} m/s²</p>
    </div>
    <script>
      var pos=10; var playingB=false; var timerB=null; var maxPos=360;
      var acc={accel};
      function drawB(){{
        document.getElementById("block").style.left = pos+"px";
        var dist = (pos-10)/350*20;
        document.getElementById("wtxt").innerText = "Distance = "+dist.toFixed(1)+" m | Acceleration = "+acc.toFixed(2)+" m/s²";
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
    st.markdown("**Q: 5 kg ki trolley pe 50 N force lagaya gaya, friction 10 N hai. Acceleration kitni hogi?**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `Net F = Applied - Friction, a = Net F / m`
        **Step 2 - Values:** Applied = 50 N, Friction = 10 N, m = 5 kg
        **Step 3 - Net Force:** `Net F = 50 - 10 = 40 N`
        **Step 4 - Hal:** `a = 40 / 5 = 8 m/s²`
        **Answer: 8 m/s²**
        """)

    # ---------- 6. MCQs - BLUE BUTTON JESA WORK & ENERGY ME ----------
    st.subheader("6. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Force ka formula kya hai?", ["F = m × a", "F = m / a", "F = m + a"], key="f_q1")
    if st.button("Q1 Check Karo", key="f_b1", type="primary"):
        if q1 == "F = m × a":
            st.success("✅ Sahi! Tumhe formula aa gaya.")
        else:
            st.error("❌ Galat. Sahi jawab: F = m × a")

    q2 = st.radio("Q2. Mass double kar do to Acceleration kya hogi? (Force same)", ["Double", "Aadhi (Half)", "Same"], key="f_q2")
    if st.button("Q2 Check Karo", key="f_b2", type="primary"):
        if q2 == "Aadhi (Half)":
            st.success("✅ Bilkul sahi! Mass zyada = Acceleration kam.")
        else:
            st.error("❌ Galat. a = F/m, m barha to a kam hoga.")

    q3 = st.radio("Q3. Friction kis taraf lagti hai?", ["Harkat ki taraf", "Harkat ke khilaaf (Opposite)", "Upar ki taraf"], key="f_q3")
    if st.button("Q3 Check Karo", key="f_b3", type="primary"):
        if q3 == "Harkat ke khilaaf (Opposite)":
            st.success("✅ Perfect! Friction hamesha rokta hai.")
        else:
            st.error("❌ Galat. Sahi jawab: Friction hamesha harkat ke khilaaf lagti hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Forces ka concept, graph, animation aur MCQs mukammal kar liye.")