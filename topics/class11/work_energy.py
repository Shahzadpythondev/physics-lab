import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px; color:white;">
        <div style="font-size:13px; opacity:0.8;">CLASS 11 • PHYSICS • CHAPTER 4</div>
        <h1 style="margin:4px 0 4px 0; color:white; font-size:32px;">⚡ Work & Energy</h1>
        <p style="margin:0;color:white ! important; opacity:1; font-size:15px;font-weight:500;">Kaam kab hota hai? Energy kahan se aati hai? Aaj concept pakka kar lo.</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT - EASY URDU ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Jab tum kisi cheez ko **Force** laga ke **aage dhakelte** ho, to tum **Work** kar rahe ho. Agar cheez hili hi nahi, to Work = 0, chahe tum kitna bhi zor laga lo.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**🧲 1. Work Kya Hai?**\n\n`W = F × d × cos θ`\n\nF = Force, d = Distance, θ = Angle")
    with c2:
        st.markdown("**⚡ 2. Energy Kya Hai?**\n\nKaam karne ki taqat ko Energy kehte hain. Work karne se Energy transfer hoti hai.")
    with c3:
        st.markdown("**🔥 3. Work-Energy Theorem**\n\n`Work = Change in KE`\n\nJitna Work karoge, utni Kinetic Energy badhegi.")

    st.success("**Yaad Rakhne Wala Rule:**\n- Angle 0° → Full Work (cos 0 = 1)\n- Angle 90° → Zero Work (cos 90 = 0) - Jese bag uthake chalna\n- Angle 180° → Negative Work - Force ulta lag raha hai")

    # ---------- 2. SLIDERS ----------
    st.subheader("2. Khud Khel Ke Seekho - Slider Hilao")
    st.caption("Neeche slider hilao, upar ke number khud badal jayenge. Tumhe formula ratne ki zaroorat nahi padegi.")

    col1, col2 = st.columns([1, 1])
    with col1:
        F = st.slider("Force (F) - Kitna Zor Lagaya? (Newton)", 0, 100, 20)
        d = st.slider("Distance (d) - Kitna Aage Gaya? (Meter)", 0, 50, 10)
        angle = st.slider("Angle (θ) - Kis Angle Pe Dhakela? (Degree)", 0, 180, 0)
        t = st.slider("Time (t) - Kitni Dair Me? (Second)", 1, 10, 2)

    # Calculations
    cos_val = math.cos(math.radians(angle))
    work = F * d * cos_val
    max_work = F * d
    ke_gain = work
    power = work / t if t > 0 else 0

    with col2:
        m1, m2 = st.columns(2)
        m1.metric("Work Done (W)", f"{work:.1f} J")
        m2.metric("Max Work (0° pe)", f"{max_work:.1f} J")
        m3, m4 = st.columns(2)
        m3.metric("KE Me Izafa", f"{ke_gain:.1f} J")
        m4.metric("Power (P = W/t)", f"{power:.1f} Watt")
        if angle == 90:
            st.warning("Angle 90° hai isliye Work = 0. Force upar hai, cheez aage ja rahi hai.")
        elif angle > 90:
            st.error("Angle 90° se zyada hai isliye Work Negative hai. Force rok raha hai.")
        else:
            st.success(f"Angle {angle}° pe cos = {cos_val:.2f} hai, isliye Work = {F} × {d} × {cos_val:.2f} = {work:.1f} J")

    # ---------- 3. GRAPH ----------
    st.subheader("3. Graph - Aankhon Se Dekho")
    st.caption("Jitna zyada Distance, utna zyada Work. Line seedhi isliye hai kyunki Work aur Distance ka rishta seedha hai.")
    x = np.linspace(0, max(d, 1), 100)
    y = F * x * cos_val
    fig, ax = plt.subplots(figsize=(6, 2.8))
    ax.plot(x, y, color="#2563EB", linewidth=3)
    ax.fill_between(x, y, color="#2563EB", alpha=0.08)
    ax.set_xlabel("Distance (m)")
    ax.set_ylabel("Work Done (J)")
    ax.set_title("Work vs Distance", color="#0A2540", weight="bold", fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, max(d*1.1, 5))
    ax.set_ylim(0, max(abs(work)*1.3, 5))
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)

    # ---------- 4. ANIMATION ----------
    st.subheader("4. Animation - Block Ko Dhakelo")
    st.caption("PLAY dabao. Block aage jayega aur neeche Work barhta hua nazar ayega.")
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:120px; background:#F3F4F6; border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div id="block" style="position:absolute; bottom:20px; left:10px; width:52px; height:52px; background:#2563EB; border-radius:10px; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:24px;">📦</div>
        <div style="position:absolute; bottom:18px; left:0; right:0; height:2px; background:#9CA3AF;"></div>
        <div style="position:absolute; top:10px; left:0; right:0; font-weight:bold; font-size:13px;">Force {F} N • Angle {angle}° • Block Aage Ja Raha Hai</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playB()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="stopB()" style="flex:1; background:#DC2626; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">⏹ STOP</button>
        <button onclick="resetB()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="wtxt" style="font-weight:bold;">Work = 0.0 J | Distance = 0.0 m</p>
    </div>
    <script>
      var pos=10; var playingB=false; var timerB=null; var maxPos=360;
      var Fv={F}; var ang={angle}; var dmax={d};
      function drawB(){{
        document.getElementById("block").style.left = pos+"px";
        var dist = (pos-10)/350*dmax;
        var w = Fv*dist*Math.cos(ang*Math.PI/180);
        document.getElementById("wtxt").innerText = "Work = "+w.toFixed(1)+" J | Distance = "+dist.toFixed(1)+" m";
      }}
      function playB(){{ if(playingB) return; playingB=true; timerB=setInterval(function(){{ pos+=3; if(pos>=maxPos){{ pos=10; }} drawB(); }},30); }}
      function stopB(){{ playingB=false; clearInterval(timerB); }}
      function resetB(){{ stopB(); pos=10; drawB(); }}
      drawB();
    </script>
    """
    components.html(anim_html, height=260)

    # ---------- 5. NUMERICAL ----------
    st.subheader("5. Numerical - Board Wala Sawal")
    st.markdown("**Q: 20 N ki Force 10 m tak 60° ke angle pe lagayi gayi. Work kitna hoga?**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `W = F × d × cos θ`
        **Step 2 - Values:** F = 20 N, d = 10 m, θ = 60°
        **Step 3 - cos 60° = 0.5**
        **Step 4 - Hal:** `W = 20 × 10 × 0.5 = 100 J`
        **Answer: 100 Joule**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("6. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Work ka formula kya hai?", ["W = F × d × cos θ", "W = m × g", "W = F / d"], key="we_q1")
    if st.button("Q1 Check Karo", key="we_b1"):
        if q1 == "W = F × d × cos θ":
            st.success("✅ Sahi! Tumhe formula aa gaya.")
        else:
            st.error("❌ Galat. Sahi jawab: W = F × d × cos θ")

    q2 = st.radio("Q2. Angle 90° ho to Work kitna hoga?", ["Full Work", "Zero Work", "Negative Work"], key="we_q2")
    if st.button("Q2 Check Karo", key="we_b2"):
        if q2 == "Zero Work":
            st.success("✅ Bilkul sahi! cos 90 = 0, isliye Work = 0.")
        else:
            st.error("❌ Galat. 90° pe Work 0 hota hai. Jese bag uthake chalna.")

    q3 = st.radio("Q3. Work-Energy Theorem kya kehta hai?", ["Work = Change in KE", "Work = Change in Mass", "Work = Change in Time"], key="we_q3")
    if st.button("Q3 Check Karo", key="we_b3"):
        if q3 == "Work = Change in KE":
            st.success("✅ Perfect! Jitna Work, utni KE me change.")
        else:
            st.error("❌ Galat. Sahi jawab: Work = Change in KE")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Work & Energy ka concept, graph, animation aur MCQs mukammal kar liye.")