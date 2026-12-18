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

    st.success("**Yaad Rakhne Wala Rule:**\n- Vector ko **teer (arrow)** se dikhate hain - lambi teer = bara vector\n- **Ax** hamesha **X-axis** pe, **Ay** hamesha **Y-axis** pe hota hai\n- Dono vector **same direction** me hon to **jama (plus)** hote hain, **opposite** hon to **minus (kami)** hoti hai")

    # ---------- 2 + 3. SLIDER AUR GRAPH SATH SATH ----------
    st.subheader("2. Slider + Graph - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf graph sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        A = st.slider("Magnitude (A) - Vector Kitna Bara Hai?", 0, 100, 20)
        angle = st.slider("Angle (θ) - Kis Direction Me Hai? (Degree)", 0, 360, 30)
        st.caption("Angle 0° = Dain, 90° = Upar, 180° = Bain, 270° = Neeche")
        rad = math.radians(angle)
        Ax = A * math.cos(rad)
        Ay = A * math.sin(rad)
        m1, m2 = st.columns(2)
        m1.metric("Ax", f"{Ax:.1f}")
        m2.metric("Ay", f"{Ay:.1f}")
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

    with right:
        st.caption("Neeli teer = Pura Vector, Laal = Ax, Hari = Ay")
        fig, ax = plt.subplots(figsize=(4.5, 3.2))
        ax.axhline(0, color="#94A3B8", linewidth=1)
        ax.axvline(0, color="#94A3B8", linewidth=1)
        ax.plot([0, Ax], [0, 0], color="#DC2626", linestyle="--", linewidth=2, label=f"Ax = {Ax:.1f}")
        ax.plot([Ax, Ax], [0, Ay], color="#16A34A", linestyle="--", linewidth=2, label=f"Ay = {Ay:.1f}")
        if A > 0:
            ax.annotate("", xy=(Ax, Ay), xytext=(0, 0),
                        arrowprops=dict(facecolor="#2563EB", edgecolor="#2563EB", arrowstyle="->", lw=3))
        ax.plot([0], [0], marker="o", color="#0A2540", markersize=6)
        ax.text(Ax*0.5, Ay*0.5 + 2, f"A = {A}", fontsize=10, color="#0A2540", weight="bold", ha="center")
        ax.set_xlabel("X-Axis")
        ax.set_ylabel("Y-Axis")
        ax.grid(True, alpha=0.2)
        ax.set_xlim(-30, 30)
        ax.set_ylim(-30, 30)
        ax.set_aspect('equal')
        ax.legend(fontsize=9, loc="upper left")
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)

    # ---------- 4. ANIMATION - NAYI MAZEDAR WALI ----------
    st.subheader("3. Animation - Vector Kaise Banta Hai?")
    st.caption("PLAY dabao. Pehle Ax banega (dain), phir Ay banega (upar), phir dono mil ke Vector banega.")
    import json
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:200px; background:#F8FAFC; border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; bottom:100px; left:0; right:0; height:1px; background:#CBD5E1;"></div>
        <div style="position:absolute; top:0; bottom:0; left:220px; width:1px; background:#CBD5E1;"></div>
        <div style="position:absolute; bottom:6px; right:8px; font-size:11px; font-weight:bold; color:#64748B;">X →</div>
        <div style="position:absolute; top:6px; left:8px; font-size:11px; font-weight:bold; color:#64748B;">Y ↑</div>
        <div id="axLine" style="position:absolute; left:220px; bottom:100px; height:3px; width:0px; background:#DC2626; border-radius:4px;"></div>
        <div id="ayLine" style="position:absolute; left:220px; bottom:100px; width:3px; height:0px; background:#16A34A; border-radius:4px;"></div>
        <div id="vLine" style="position:absolute; left:220px; bottom:100px; width:0px; height:4px; background:#2563EB; transform-origin:left center; border-radius:4px;"></div>
        <div style="position:absolute; left:212px; bottom:92px; width:16px; height:16px; background:#0A2540; border-radius:50%; color:white; font-size:10px; display:flex; align-items:center; justify-content:center;">●</div>
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:12px;">A = {A} • Angle {angle}°</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playV2()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY - Vector Banao</button>
        <button onclick="resetV2()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="vtxt2" style="font-weight:bold; font-size:14px; color:#0A2540;">PLAY dabao...</p>
    </div>
    <script>
      var Ax = {Ax}; var Ay = {Ay}; var A = {A}; var ang = {angle};
      var axW = Math.min(Math.abs(Ax)*2.5, 130);
      var ayH = Math.min(Math.abs(Ay)*2.5, 70);
      var vLen = Math.min(A*2.5, 140);
      function playV2(){{
        resetV2();
        var axEl = document.getElementById("axLine");
        var ayEl = document.getElementById("ayLine");
        var vEl = document.getElementById("vLine");
        document.getElementById("vtxt2").innerText = "Step 1: Ax ban raha hai... Laal line = " + Ax.toFixed(1);
        setTimeout(function(){{
          axEl.style.width = axW+"px";
          if(Ax < 0) axEl.style.left = (220-axW)+"px";
          document.getElementById("vtxt2").innerText = "Step 1 Ho Gaya! Ax = " + Ax.toFixed(1);
        }}, 400);
        setTimeout(function(){{
          document.getElementById("vtxt2").innerText = "Step 2: Ay ban raha hai... Hari line = " + Ay.toFixed(1);
          ayEl.style.left = (220 + (Ax>=0? axW : -axW))+"px";
          ayEl.style.bottom = "100px";
          ayEl.style.height = ayH+"px";
          if(Ay < 0) ayEl.style.bottom = (100-ayH)+"px";
        }}, 1200);
        setTimeout(function(){{
          document.getElementById("vtxt2").innerText = "Step 3: Dono mil gaye! Neeli teer = Pura Vector A = " + A;
          vEl.style.width = vLen+"px";
          vEl.style.transform = "rotate(" + (-ang) + "deg)";
        }}, 2000);
      }}
      function resetV2(){{
        document.getElementById("axLine").style.width = "0px";
        document.getElementById("axLine").style.left = "220px";
        document.getElementById("ayLine").style.height = "0px";
        document.getElementById("ayLine").style.left = "220px";
        document.getElementById("ayLine").style.bottom = "100px";
        document.getElementById("vLine").style.width = "0px";
        document.getElementById("vtxt2").innerText = "PLAY dabao...";
      }}
    </script>
    """
    components.html(anim_html, height=310)

    # ---------- 5. NUMERICAL ----------
    st.subheader("4. Numerical - Board Wala Sawal")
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
    st.subheader("5. Apna Test Do - MCQs")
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