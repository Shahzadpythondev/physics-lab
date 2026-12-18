import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER - CHAPTER NAHI LIKHA ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 9 • PHYSICS</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">⚖️ Speed, Velocity & Acceleration</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Tez kitna? Kidhar? Aur tez raftaar barh rahi hai ya kam? Aaj pakka kar lo.</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** **Speed** sirf batati hai kitni tez ho - jaise 60 km/h. **Velocity** batati hai kitni tez + kidhar - jaise 60 km/h Lahore ki taraf. **Acceleration** batati hai raftaar kitni jaldi barh ya kam ho rahi hai.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**🏃 1. Speed**\n\nKitni tez ho? Disha nahi.\n\n`Speed = Distance / Time`")
    with c2:
        st.markdown("**🧭 2. Velocity**\n\nKitni tez + Kidhar?\n\n`Velocity = Displacement / Time`")
    with c3:
        st.markdown("**🚀 3. Acceleration**\n\nRaftaar kitni jaldi badli?\n\n`a = (v - u) / t`")

    st.success("**Yaad Rakhne Wala Rule:**\n- Speed me **sirf kitna**, Velocity me **kitna + kidhar**\n- Gaari tez ho to **+ Acceleration**, brake lage to **- Acceleration (Retardation)**\n- **u** = Shuru wali raftaar, **v** = Aakhri raftaar, **t** = Time")

    # ---------- 2 + 3. SLIDER AUR GRAPH SATH SATH ----------
    st.subheader("2. Slider + Graph - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf graph sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        distance = st.slider("Distance - Kitni Door Gaye? (m)", 0, 500, 100)
        time = st.slider("Time - Kitni Dair Lagi? (sec)", 1, 60, 10)
        u = st.slider("Shuru Wali Raftaar (u) (m/s)", 0, 50, 0)
        v_final = st.slider("Aakhri Raftaar (v) (m/s)", 0, 50, 20)
        speed = distance / time if time > 0 else 0
        accel = (v_final - u) / time if time > 0 else 0
        m1, m2 = st.columns(2)
        m1.metric("Speed", f"{speed:.1f} m/s")
        m2.metric("Velocity", f"{speed:.1f} m/s")
        m3, m4 = st.columns(2)
        m3.metric("Acceleration (a)", f"{accel:.1f} m/s²")
        m4.metric("Time (t)", f"{time} sec")
        if accel > 0:
            st.success(f"Acceleration +{accel:.1f} hai - Gaari tez ho rahi hai!")
        elif accel < 0:
            st.warning(f"Acceleration {accel:.1f} hai - Brake lag raha hai, gaari slow ho rahi hai!")
        else:
            st.info("Acceleration 0 hai - Raftaar ek jesi hai, na tez na slow.")

    with right:
        st.caption("Seedhi line upar jaye = Tez ho raha hai, Neeche jaye = Slow ho raha hai")
        t_vals = np.linspace(0, time, 100)
        v_vals = u + (v_final - u) * (t_vals / time if time > 0 else 0)
        fig, ax = plt.subplots(figsize=(4.5, 3.2))
        ax.plot(t_vals, v_vals, color="#2563EB", linewidth=3)
        ax.fill_between(t_vals, v_vals, color="#2563EB", alpha=0.08)
        ax.set_xlabel("Time (sec)")
        ax.set_ylabel("Velocity (m/s)")
        ax.set_title("Velocity - Time Graph", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, max(time, 5))
        ax.set_ylim(0, max(v_final, u, 10) * 1.2)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)

    # ---------- 4. ANIMATION ----------
    st.subheader("3. Animation - Gaari Chalao")
    st.caption("PLAY dabao. Gaari chalegi, speedometer me raftaar nazar ayegi.")
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:180px; background:linear-gradient(#DBEAFE,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; bottom:30px; left:0; right:0; height:3px; background:#0A2540;"></div>
        <div style="position:absolute; bottom:28px; left:0; right:0; height:8px; background:repeating-linear-gradient(90deg,#F59E0B 0 20px, transparent 20px 40px);"></div>
        <div id="car" style="position:absolute; bottom:38px; left:10px; font-size:38px; transition:left 0.1s;">🚗</div>
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:12px;">Speed {speed:.1f} m/s • Acceleration {accel:.1f} m/s²</div>
        <div id="flag" style="position:absolute; bottom:38px; right:10px; font-size:28px;">🏁</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playCar()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="stopCar()" style="flex:1; background:#DC2626; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">⏹ STOP</button>
        <button onclick="resetCar()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="ctxt" style="font-weight:bold;">Distance = {distance} m | Time = {time} sec</p>
    </div>
    <script>
      var pos=10; var playingC=false; var timerC=null;
      var spd = {speed}; var acc = {accel};
      function playCar(){{ if(playingC) return; playingC=true; timerC=setInterval(function(){{ pos += 2 + Math.abs(acc)*0.5; if(pos>360){{ pos=10; }} document.getElementById("car").style.left = pos+"px"; document.getElementById("ctxt").innerText = "Gaari chal rahi hai... Speed = "+spd.toFixed(1)+" m/s"; }},50); }}
      function stopCar(){{ playingC=false; clearInterval(timerC); document.getElementById("ctxt").innerText = "Gaari ruk gayi!"; }}
      function resetCar(){{ stopCar(); pos=10; document.getElementById("car").style.left = "10px"; document.getElementById("ctxt").innerText = "Distance = {distance} m | Time = {time} sec"; }}
    </script>
    """
    components.html(anim_html, height=300)

    # ---------- 5. NUMERICAL ----------
    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Ek gaari 100 m ka faasla 10 sec me tay karti hai. Speed kitni hogi?**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `Speed = Distance / Time`
        **Step 2 - Values:** Distance = 100 m, Time = 10 sec
        **Step 3 - Hal:** `Speed = 100 / 10 = 10 m/s`
        **Answer: 10 m/s**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("5. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Speed ka formula kya hai?", ["Distance / Time", "Distance × Time", "Time / Distance"], key="speed_q1")
    if st.button("Q1 Check Karo", key="speed_b1"):
        if q1 == "Distance / Time":
            st.success("✅ Sahi! Speed = Distance / Time hoti hai.")
        else:
            st.error("❌ Galat. Sahi jawab: Distance / Time")

    q2 = st.radio("Q2. Velocity aur Speed me kya farq hai?", ["Koi farq nahi", "Velocity me direction bhi hoti hai", "Speed me direction hoti hai"], key="speed_q2")
    if st.button("Q2 Check Karo", key="speed_b2"):
        if q2 == "Velocity me direction bhi hoti hai":
            st.success("✅ Bilkul sahi! Velocity me direction hoti hai.")
        else:
            st.error("❌ Galat. Velocity me direction bhi hoti hai.")

    q3 = st.radio("Q3. Gaari tez ho rahi hai to Acceleration kya hoga?", ["Zero", "Positive (+)", "Negative (-)"], key="speed_q3")
    if st.button("Q3 Check Karo", key="speed_b3"):
        if q3 == "Positive (+)":
            st.success("✅ Perfect! Tez hone pe Acceleration Positive hota hai.")
        else:
            st.error("❌ Galat. Tez hone pe Acceleration Positive (+) hota hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Speed, Velocity aur Acceleration mukammal kar liya.")