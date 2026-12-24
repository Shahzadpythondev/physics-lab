import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components

def show():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 12 • PHYSICS • VIP TOPIC 🔒</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">🧲 Electric Field</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Charge ke aas paas wo taqat, jo dusre charge ko dhakelay ya kheenche.</div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Har charge apne aas paas ek **Electric Field** banata hai. Agar wahan ek chota sa **+ test charge** rakho, to wo kis taraf bhagega, wahi field ki direction hai.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**➕ 1. Positive Charge**\n\nField **bahar** nikalti hai\n\n**⬅️ ➕ ➡️**\n\nTest charge door bhagega")
    with c2:
        st.markdown("**➖ 2. Negative Charge**\n\nField **andar** jati hai\n\n**➡️ ➖ ⬅️**\n\nTest charge paas ayega")
    with c3:
        st.markdown("**📏 3. Formula**\n\nField kitni tez hai?\n\n`E = k × Q / r²`")

    st.success("**Yaad Rakhne Wala Rule:**\n- **k = 9 × 10⁹**, **Q** = bara charge, **r** = charge se faasla\n- **Paas jao** to Field **tez**, **door jao** to Field **kam**\n- **r double** karo to Field **4 guna kam**\n- **Q double** karo to Field **double**")

    st.subheader("2. Slider + Graph - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf graph sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        Q = st.slider("Charge (Q) - Bara Charge (µC)", 1, 20, 5)
        r = st.slider("Faasla (r) - Charge Se Kitni Door? (m)", 0.5, 5.0, 1.0)
        charge_type = st.radio("Charge Kesa Hai?", ["Positive (+) - Field Bahar", "Negative (-) - Field Andar"], key="ef_type")
        k = 9e9
        E = k * (Q * 1e-6) / (r**2)
        m1, m2 = st.columns(2)
        m1.metric("Electric Field (E)", f"{E:,.0f} N/C")
        m2.metric("Faasla (r)", f"{r} m")
        m3, m4 = st.columns(2)
        m3.metric("Q", f"{Q} µC")
        m4.metric("Direction", "Bahar ➡️" if "Positive" in charge_type else "Andar ⬅️")
        if "Positive" in charge_type:
            st.warning(f"Positive charge hai - Field bahar ki taraf hai! E = {E:,.0f} N/C")
        else:
            st.success(f"Negative charge hai - Field andar ki taraf hai! E = {E:,.0f} N/C")
        if r > 3:
            st.info("Door ho, isliye Field kam hai.")
        elif r < 1.2:
            st.info("Charge ke paas ho, isliye Field boht tez hai.")

    with right:
        st.caption("Faasla barhao, line neeche jayegi = Field kam hogi")
        r_vals = np.linspace(0.5, 5, 100)
        E_vals = k * (Q * 1e-6) / (r_vals**2)
        fig, ax = plt.subplots(figsize=(4.5, 3.2))
        ax.plot(r_vals, E_vals, color="#7C3AED", linewidth=3)
        ax.fill_between(r_vals, E_vals, color="#7C3AED", alpha=0.10)
        ax.plot([r], [E], marker="o", color="#DC2626", markersize=9)
        ax.annotate(f"E = {E:,.0f} N/C", xy=(r, E), xytext=(r+0.4, E*1.05), fontsize=10, color="#DC2626", weight="bold")
        ax.set_xlabel("Faasla (r) - m")
        ax.set_ylabel("Electric Field (E) - N/C")
        ax.set_title("Electric Field vs Faasla", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0.5, 5)
        ax.set_ylim(0, max(E_vals)*1.2)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)

    st.subheader("3. Animation - Field Dekho")
    st.caption("PLAY dabao. Positive ho to teer bahar jayenge, Negative ho to teer andar ayenge.")
    is_pos = "Positive" in charge_type
    sign = "+" if is_pos else "-"
    color = "#DC2626" if is_pos else "#2563EB"
    anim_name = "moveOut" if is_pos else "moveIn"
    dots = ""
    positions = [(120,0),(-120,0),(0,-62),(0,62),(85,-45),(-85,-45),(85,45),(-85,45)]
    for dx, dy in positions:
        dots += f'<div class="dot" style="--dx:{dx}px; --dy:{dy}px; animation-name:{anim_name};">+</div>'
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <style>
        @keyframes moveOut {{ 0%{{transform:translate(-50%,-50%) translate(0,0);opacity:1;}} 100%{{transform:translate(-50%,-50%) translate(var(--dx),var(--dy));opacity:0;}} }}
        @keyframes moveIn {{ 0%{{transform:translate(-50%,-50%) translate(var(--dx),var(--dy));opacity:1;}} 100%{{transform:translate(-50%,-50%) translate(0,0);opacity:0;}} }}
        .dot {{ position:absolute; top:50%; left:50%; width:26px; height:26px; background:#F59E0B; border-radius:50%; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:15px; animation-duration:2.8s; animation-timing-function:linear; animation-iteration-count:infinite; animation-play-state:paused; }}
      </style>
      <div style="position:relative; width:100%; max-width:440px; height:190px; background:linear-gradient(#EDE9FE,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:12px;">E = {E:,.0f} N/C • Faasla = {r} m</div>
        {dots}
        <div style="position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); width:58px; height:58px; background:{color}; border-radius:50%; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:18px; box-shadow:0 4px 14px rgba(0,0,0,.25); z-index:2;">{sign}{Q}</div>
        <div style="position:absolute; bottom:8px; left:0; right:0; font-size:12px; font-weight:bold; color:#64748B;">{'Positive = Charges BAHAR ja rahe hain ➡️' if is_pos else 'Negative = Charges ANDAR aa rahe hain ⬅️'}</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playE()" style="flex:1; background:#7C3AED; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="resetE()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="etxt" style="font-weight:bold;">PLAY dabao...</p>
    </div>
    <script>
      var isPos = {str(is_pos).lower()};
      function playE(){{ document.querySelectorAll(".dot").forEach(function(d){{d.style.animationPlayState="running";}}); document.getElementById("etxt").innerText = isPos ? "Slow slow charges bahar ja rahe hain... OUTWARD!" : "Slow slow charges andar aa rahe hain... INWARD!"; }}
      function resetE(){{ document.querySelectorAll(".dot").forEach(function(d){{d.style.animationPlayState="paused";}}); document.getElementById("etxt").innerText="PLAY dabao..."; }}
    </script>
    """
    components.html(anim_html, height=310)

    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Agar Q = 5 µC hai aur r = 1 m hai, to Electric Field kitni hogi? (k = 9 × 10⁹)**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `E = k × Q / r²`
        **Step 2 - Values:** k = 9 × 10⁹, Q = 5 × 10⁻⁶, r = 1
        **Step 3 - Hal:** `E = 9 × 10⁹ × 5 × 10⁻⁶ / 1 = 45 × 10³`
        **Answer: E = 45,000 N/C**
        """)

    st.subheader("5. Apna Test Do - MCQs")
    q1 = st.radio("Q1. Positive charge ki field kis taraf jati hai?", ["Andar", "Bahar", "Upar hi sirf"], key="ef_q1")
    if st.button("Q1 Check Karo", key="ef_b1",type="primary"):
        st.success("✅ Sahi! Positive se field bahar nikalti hai.") if q1 == "Bahar" else st.error("❌ Galat. Positive se field Bahar jati hai.")

    q2 = st.radio("Q2. Faasla double karo to Electric Field kya hogi?", ["Double", "4 guna kam", "Same rahegi"], key="ef_q2")
    if st.button("Q2 Check Karo", key="ef_b2",type="primary"):
        st.success("✅ Bilkul sahi! r² ki wajah se 4 guna kam.") if q2 == "4 guna kam" else st.error("❌ Galat. Field 4 guna kam ho jati hai.")

    q3 = st.radio("Q3. Electric Field ka formula kya hai?", ["E = kQ/r²", "F = ma", "V = IR"], key="ef_q3")
    if st.button("Q3 Check Karo", key="ef_b3",type="primary"):
        st.success("✅ Perfect! E = kQ/r²") if q3 == "E = kQ/r²" else st.error("❌ Galat. E = kQ/r² hota hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Electric Field mukammal kar liya.")