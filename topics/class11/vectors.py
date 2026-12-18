import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 11 • PHYSICS • CHAPTER 2</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">➡️ Vectors</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Sirf kitna nahi, kidhar bhi batana zaroori hai. Yehi Vector hai.</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** **Scalar** sirf **kitna** batata hai - jaise 5 kg, 20 sec. **Vector** **kitna + kidhar** dono batata hai - jaise 5 N dain taraf, 20 m/s upar. Vector ke paas **Magnitude (taqat)** aur **Direction (disha)** dono hoti hain.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**📏 1. Magnitude**\n\nVector kitna bara hai?\n\n`A = √(Ax² + Ay²)`")
    with c2:
        st.markdown("**🧭 2. Direction (θ)**\n\nVector kidhar ja raha hai?\n\n`θ = tan⁻¹(Ay / Ax)`")
    with c3:
        st.markdown("**🧩 3. Components**\n\nVector ko 2 hisson me todo:\n\n`Ax = A × cosθ , Ay = A × sinθ`")

    st.success("**Yaad Rakhne Wala Rule:**\n- Vector ko **teer (arrow)** se dikhate hain - lambi teer = bara vector\n- **Ax** hamesha **X-axis** pe, **Ay** hamesha **Y-axis** pe hota hai\n- Dono vector **same direction** me hon to **jama** hote hain, **opposite** hon to **ghata**")

    # ---------- 2. SLIDERS ----------
    st.subheader("2. Khud Khel Ke Seekho - Slider Hilao")
    st.caption("Magnitude ya Angle hilao, Ax, Ay aur Direction khud badal jayegi.")

    col1, col2 = st.columns([1, 1])
    with col1:
        A = st.slider("Magnitude (A) - Vector Kitna Bara Hai?", 0, 100, 20)
        angle = st.slider("Angle (θ) - Kis Direction Me Hai? (Degree)", 0, 360, 30)
        st.caption("Angle 0° = Dain, 90° = Upar, 180° = Bain, 270° = Neeche")

    rad = math.radians(angle)
    Ax = A * math.cos(rad)
    Ay = A * math.sin(rad)

    with col2:
        m1, m2 = st.columns(2)
        m1.metric("Ax (X-Component)", f"{Ax:.1f}")
        m2.metric("Ay (Y-Component)", f"{Ay:.1f}")
        m3, m4 = st.columns(2)
        m3.metric("Magnitude (A)", f"{A}")
        m4.metric("Angle (θ)", f"{angle}°")
        if angle == 0:
            st.info("0° hai - Vector bilkul dain taraf ja raha hai.")
        elif angle == 90:
            st.success("90° hai - Vector bilkul upar ja raha hai.")
        elif angle == 180:
            st.info("180° hai - Vector bilkul bain taraf ja raha hai.")
        elif angle == 270:
            st.warning("270° hai - Vector bilkul neeche ja raha hai.")
        else:
            st.info(f"Angle {angle}° hai. Vector teerha ja raha hai.")

    # ---------- 3. GRAPH ----------
    st.subheader("3. Graph - Aankhon Se Dekho")
    st.caption("Ye teer hi Vector hai. Lambi teer = bara vector, jidhar teer ka munh = udhar direction.")
    fig, ax = plt.subplots(figsize=(6, 3.2))
    ax.quiver(0, 0, Ax, Ay, angles='xy', scale_units='xy', scale=1, color="#2563EB", width=0.012)
    ax.plot([0, Ax], [0, 0], color="#DC2626", linestyle="--", linewidth=1.5, label=f"Ax = {Ax:.1f}")
    ax.plot([Ax, Ax], [0, Ay], color="#16A34A", linestyle="--", linewidth=1.5, label=f"Ay = {Ay:.1f}")
    ax.plot([0], [0], marker="o", color="#0A2540", markersize=7)
    ax.annotate(f"A = {A}, θ = {angle}°", xy=(Ax/2, Ay/2), xytext=(5, 12), textcoords="offset points", fontsize=10, color="#0A2540", weight="bold")
    ax.set_xlabel("X-Axis")
    ax.set_ylabel("Y-Axis")
    ax.set_title("Vector Aur Uske Components", color="#0A2540", weight="bold", fontsize=12)
    ax.grid(True, alpha=0.3)
    lim = max(abs(A)*1.3, 10)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect('equal')
    ax.legend()
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)

    # ---------- 4. ANIMATION ----------
    st.subheader("4. Animation - Vector Dekho")
    st.caption("PLAY dabao. Vector banega aur uske Ax, Ay alag-alag nazar ayenge.")
    import json
    pts_json = json.dumps([[0, 0], [float(Ax), float(Ay)]])
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:180px; background:linear-gradient(#DBEAFE,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; bottom:90px; left:0; right:0; height:1px; background:#9CA3AF;"></div>
        <div style="position:absolute; top:90px; bottom:0; left:220px; width:1px; background:#9CA3AF;"></div>
        <div id="vline" style="position:absolute; left:220px; bottom:90px; width:3px; height:0px; background:#2563EB; transform-origin:bottom left; border-radius:4px;"></div>
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:13px;">A = {A} • Angle {angle}° • Ax = {Ax:.1f} • Ay = {Ay:.1f}</div>
        <div style="position:absolute; bottom:6px; right:8px; font-size:12px; font-weight:bold;">X-Axis →</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playV()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="resetV()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="vtxt" style="font-weight:bold;">Vector ban raha hai...</p>
    </div>
    <script>
      var Ax = {Ax}; var Ay = {Ay}; var A = {A}; var ang = {angle};
      var len = Math.min(Math.abs(A)*4, 110);
      function playV(){{
        var el = document.getElementById("vline");
        el.style.height = len+"px";
        el.style.transform = "rotate(" + (-ang) + "deg)";
        document.getElementById("vtxt").innerText = "Ax = "+Ax.toFixed(1)+" | Ay = "+Ay.toFixed(1)+" | Angle = "+ang+"°";
      }}
      function resetV(){{
        var el = document.getElementById("vline");
        el.style.height = "0px";
        document.getElementById("vtxt").innerText = "Vector ban raha hai...";
      }}
    </script>
    """
    components.html(anim_html, height=290)

    # ---------- 5. NUMERICAL ----------
    st.subheader("5. Numerical - Board Wala Sawal")
    st.markdown("**Q: Ek vector ki Magnitude 10 hai aur Angle 60° hai. Uska Ax aur Ay kitna hoga?**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `Ax = A × cosθ` , `Ay = A × sinθ`
        **Step 2 - Values:** A = 10, θ = 60°, cos 60° = 0.5, sin 60° = 0.866
        **Step 3 - Hal:** `Ax = 10 × 0.5 = 5`
        **Step 4 - Hal:** `Ay = 10 × 0.866 = 8.66`
        **Answer: Ax = 5 , Ay = 8.66**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("6. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Vector kis cheez ko batata hai?", ["Sirf Kitna", "Kitna + Kidhar", "Sirf Kidhar"], key="vec_q1")
    if st.button("Q1 Check Karo", key="vec_b1"):
        if q1 == "Kitna + Kidhar":
            st.success("✅ Sahi! Vector me Magnitude + Direction dono hoti hain.")
        else:
            st.error("❌ Galat. Sahi jawab: Kitna + Kidhar")

    q2 = st.radio("Q2. Kaunsi cheez Vector hai?", ["Mass (5 kg)", "Velocity (20 m/s Upar)", "Time (10 sec)"], key="vec_q2")
    if st.button("Q2 Check Karo", key="vec_b2"):
        if q2 == "Velocity (20 m/s Upar)":
            st.success("✅ Bilkul sahi! Velocity me direction hoti hai, isliye Vector hai.")
        else:
            st.error("❌ Galat. Velocity Vector hai, Mass aur Time Scalar hain.")

    q3 = st.radio("Q3. Ax ka formula kya hai?", ["A × sinθ", "A × cosθ", "A × tanθ"], key="vec_q3")
    if st.button("Q3 Check Karo", key="vec_b3"):
        if q3 == "A × cosθ":
            st.success("✅ Perfect! Ax = A × cosθ hota hai.")
        else:
            st.error("❌ Galat. Ax = A × cosθ hota hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Vectors ka concept, graph, animation aur MCQs mukammal kar liye.")