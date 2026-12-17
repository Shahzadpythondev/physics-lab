import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 11 • PHYSICS • CHAPTER 3</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">🚀 Projectile Motion</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Ball phenko to wo seedha kyun nahi jata? Gol raasta kyun banata hai? Aaj pakka kar lo.</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Jab tum ball ko **teerha phenkte** ho, to us pe 2 harkatein ek sath hoti hain - **Aage** jaana aur **Neeche** girna. Dono mil ke **Gol Raasta (Parabola)** banati hain. Isi ko Projectile kehte hain.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**🎯 1. Range (R) Kya Hai?**\n\nBall kitni door ja ke giri?\n\n`R = v² × sin 2θ / g`")
    with c2:
        st.markdown("**⬆️ 2. Max Height (H) Kya Hai?**\n\nBall sab se upar kitni gayi?\n\n`H = v² × sin²θ / 2g`")
    with c3:
        st.markdown("**⏱️ 3. Time of Flight (T)**\n\nBall hawa me kitni dair rahi?\n\n`T = 2 × v × sinθ / g`")

    st.success("**Yaad Rakhne Wala Rule:**\n- Angle **45°** pe Range **sab se zyada** hoti hai\n- Angle **90°** pe ball seedha upar jati hai, Range = 0\n- Angle **30° aur 60°** pe Range **barabar** hoti hai\n- g = 9.8 m/s² hamesha neeche kheenchta hai")

    # ---------- 2. SLIDERS ----------
    st.subheader("2. Khud Khel Ke Seekho - Slider Hilao")
    st.caption("Velocity ya Angle hilao, neeche ke number khud badal jayenge.")

    col1, col2 = st.columns([1, 1])
    with col1:
        v = st.slider("Velocity (v) - Kitni Taqat Se Phenka? (m/s)", 0, 100, 20)
        angle = st.slider("Angle (θ) - Kis Angle Pe Phenka? (Degree)", 0, 90, 45)
        g = 9.8

    # Calculations
    rad = math.radians(angle)
    R = (v**2 * math.sin(2*rad)) / g if g > 0 else 0
    H = (v**2 * (math.sin(rad)**2)) / (2*g) if g > 0 else 0
    T = (2 * v * math.sin(rad)) / g if g > 0 else 0

    with col2:
        m1, m2 = st.columns(2)
        m1.metric("Range (R)", f"{R:.1f} m")
        m2.metric("Max Height (H)", f"{H:.1f} m")
        m3, m4 = st.columns(2)
        m3.metric("Time in Air (T)", f"{T:.1f} sec")
        m4.metric("Velocity (v)", f"{v} m/s")
        if angle == 45:
            st.success("45° hai! Range sab se zyada hai. Best angle!")
        elif angle == 90:
            st.warning("90° hai isliye ball seedha upar jayegi, Range = 0.")
        elif angle < 45:
            st.info(f"Angle {angle}° hai. Ball neeche-neeche, door tak jayegi.")
        else:
            st.info(f"Angle {angle}° hai. Ball upar zyada jayegi, door kam jayegi.")

    # ---------- 3. GRAPH ----------
    st.subheader("3. Graph - Aankhon Se Dekho")
    st.caption("Ye gol line hi Projectile ka raasta hai. Upar jati hai, phir neeche aati hai.")
    t_vals = np.linspace(0, max(T, 0.1), 200)
    x = v * math.cos(rad) * t_vals
    y = v * math.sin(rad) * t_vals - 0.5 * g * t_vals**2
    y = np.maximum(y, 0)

    fig, ax = plt.subplots(figsize=(6, 2.8))
    ax.plot(x, y, color="#2563EB", linewidth=3)
    ax.fill_between(x, y, color="#2563EB", alpha=0.08)
    ax.plot([R], [0], marker="o", color="#DC2626", markersize=8)
    ax.annotate(f"Range = {R:.1f} m", xy=(R, 0), xytext=(R*0.6, max(H*0.6, 2)), fontsize=9, color="#DC2626", weight="bold")
    ax.set_xlabel("Distance (m) - Kitni Door Gaya")
    ax.set_ylabel("Height (m) - Kitna Upar Gaya")
    ax.set_title("Projectile Path - Ball Ka Raasta", color="#0A2540", weight="bold", fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, max(R*1.1, 5))
    ax.set_ylim(0, max(H*1.3, 5))
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)

    # ---------- 4. ANIMATION ----------
    st.subheader("4. Animation - Ball Phenko")
    st.caption("PLAY dabao. Ball gol raaste pe jayegi, bilkul asli jesi.")
    # Points for JS
    pts = []
    for i in range(0, 101):
        tt = T * i / 100 if T > 0 else 0
        xx = v * math.cos(rad) * tt
        yy = v * math.sin(rad) * tt - 0.5 * g * tt**2
        pts.append([float(xx), float(max(yy, 0))])
    import json
    pts_json = json.dumps(pts)

    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:180px; background:linear-gradient(#DBEAFE,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; bottom:18px; left:0; right:0; height:2px; background:#16A34A;"></div>
        <div style="position:absolute; bottom:6px; left:8px; font-size:18px;">🧍</div>
        <div id="ball" style="position:absolute; bottom:20px; left:20px; width:20px; height:20px; background:#DC2626; border-radius:50%;"></div>
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:13px;">Velocity {v} m/s • Angle {angle}° • Range {R:.1f} m</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playP()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="stopP()" style="flex:1; background:#DC2626; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">⏹ STOP</button>
        <button onclick="resetP()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="ptxt" style="font-weight:bold;">Height = 0.0 m | Distance = 0.0 m</p>
    </div>
    <script>
      var pts = {pts_json};
      var idx=0; var playingP=false; var timerP=null;
      var maxR = {max(R, 1)}; var maxH = {max(H, 1)};
      function drawP(){{
        var p = pts[idx];
        var left = 20 + (p[0]/maxR)*380;
        var bottom = 20 + (p[1]/maxH)*130;
        if(maxH < 1) bottom = 20;
        var b = document.getElementById("ball");
        b.style.left = left+"px"; b.style.bottom = bottom+"px";
        document.getElementById("ptxt").innerText = "Height = "+p[1].toFixed(1)+" m | Distance = "+p[0].toFixed(1)+" m";
      }}
      function playP(){{ if(playingP) return; playingP=true; timerP=setInterval(function(){{ idx++; if(idx>=pts.length){{ idx=0; }} drawP(); }},30); }}
      function stopP(){{ playingP=false; clearInterval(timerP); }}
      function resetP(){{ stopP(); idx=0; drawP(); }}
      drawP();
    </script>
    """
    components.html(anim_html, height=290)

    # ---------- 5. NUMERICAL ----------
    st.subheader("5. Numerical - Board Wala Sawal")
    st.markdown("**Q: Ball ko 20 m/s se 45° ke angle pe phenka gaya. Range kitni hogi? (g = 9.8)**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `R = v² × sin 2θ / g`
        **Step 2 - Values:** v = 20, θ = 45°, g = 9.8
        **Step 3 - sin 2θ = sin 90° = 1**
        **Step 4 - Hal:** `R = 20² × 1 / 9.8 = 400 / 9.8 = 40.8 m`
        **Answer: 40.8 Meter**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("6. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Range sab se zyada kis angle pe hoti hai?", ["30°", "45°", "90°"], key="proj_q1")
    if st.button("Q1 Check Karo", key="proj_b1"):
        if q1 == "45°":
            st.success("✅ Sahi! 45° pe Range sab se zyada hoti hai.")
        else:
            st.error("❌ Galat. Sahi jawab: 45°")

    q2 = st.radio("Q2. Projectile ka raasta kesa hota hai?", ["Seedha", "Gol (Parabola)", "Circle"], key="proj_q2")
    if st.button("Q2 Check Karo", key="proj_b2"):
        if q2 == "Gol (Parabola)":
            st.success("✅ Bilkul sahi! Raasta Parabola hota hai.")
        else:
            st.error("❌ Galat. Raasta Gol (Parabola) hota hai.")

    q3 = st.radio("Q3. Angle 90° ho to Range kitni hogi?", ["Sab se zyada", "Zero", "40 m"], key="proj_q3")
    if st.button("Q3 Check Karo", key="proj_b3"):
        if q3 == "Zero":
            st.success("✅ Perfect! 90° pe ball seedha upar jati hai, Range 0.")
        else:
            st.error("❌ Galat. 90° pe Range 0 hoti hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Projectile Motion ka concept, graph, animation aur MCQs mukammal kar liye.")