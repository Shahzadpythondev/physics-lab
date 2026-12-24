import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER - CHAPTER NAHI LIKHA ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 12 • PHYSICS</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">⚡ Coulomb's Law</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Same charge door bhagega, opposite charge paas ayega. Faasla barha to force kam.</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** 2 charges ke beech me ek **force** lagti hai. Agar dono **same (+ + ya - -)** hon to **dhakka (repel)** lagta hai. Agar **opposite (+ -)** hon to **kheench (attract)** lagti hai. Faasla zyada ho to force **kam**, faasla kam ho to force **zyada**.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**➕➕ 1. Same Charges**\n\nDono + ya dono -\n\n**Repel - Door Bhagenge**")
    with c2:
        st.markdown("**➕➖ 2. Opposite Charges**\n\nEk + ek -\n\n**Attract - Paas Ayenge**")
    with c3:
        st.markdown("**📏 3. Formula**\n\nForce kitni lagegi?\n\n`F = k × q1 × q2 / r²`")

    st.success("**Yaad Rakhne Wala Rule:**\n- **k = 9 × 10⁹** hamesha same rehta hai\n- **q1, q2** = Dono charges, **r** = Dono ke beech ka faasla\n- **r double** karo to Force **4 guna kam** ho jayegi\n- **Charge double** karo to Force **double** ho jayegi")

    # ---------- 2 + 3. SLIDER AUR GRAPH SATH SATH ----------
    st.subheader("2. Slider + Graph - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf graph sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        q1 = st.slider("Charge 1 (q1) - Pehla Charge (µC)", 1, 20, 5)
        q2 = st.slider("Charge 2 (q2) - Dusra Charge (µC)", 1, 20, 5)
        r = st.slider("Faasla (r) - Dono Ke Beech Kitni Doori? (m)", 0.5, 5.0, 1.0)
        charge_type = st.radio("Charges Kese Hain?", ["Same (+ +) - Repel", "Opposite (+ -) - Attract"], key="coul_type")
        k = 9e9
        # q in microCoulomb to Coulomb
        F = k * (q1 * 1e-6) * (q2 * 1e-6) / (r**2) if r > 0 else 0
        m1, m2 = st.columns(2)
        m1.metric("Force (F)", f"{F:.3f} N")
        m2.metric("Faasla (r)", f"{r} m")
        m3, m4 = st.columns(2)
        m3.metric("q1", f"{q1} µC")
        m4.metric("q2", f"{q2} µC")
        if charge_type == "Same (+ +) - Repel":
            st.warning(f"Same charges hain - Dono door bhagenge! Force = {F:.3f} N")
        else:
            st.success(f"Opposite charges hain - Dono paas ayenge! Force = {F:.3f} N")
        if r > 3:
            st.info("Faasla zyada hai, isliye Force kam hai.")
        elif r < 1.2:
            st.info("Faasla kam hai, isliye Force zyada hai.")

    with right:
        st.caption("Faasla barhao, line neeche jayegi = Force kam hogi")
        r_vals = np.linspace(0.5, 5, 100)
        F_vals = k * (q1 * 1e-6) * (q2 * 1e-6) / (r_vals**2)
        fig, ax = plt.subplots(figsize=(4.5, 3.2))
        ax.plot(r_vals, F_vals, color="#2563EB", linewidth=3)
        ax.fill_between(r_vals, F_vals, color="#2563EB", alpha=0.08)
        ax.plot([r], [F], marker="o", color="#DC2626", markersize=9)
        ax.annotate(f"F = {F:.3f} N", xy=(r, F), xytext=(r+0.5, F+0.02), fontsize=10, color="#DC2626", weight="bold")
        ax.set_xlabel("Faasla (r) - m")
        ax.set_ylabel("Force (F) - N")
        ax.set_title("Force vs Faasla", color="#0A2540", weight="bold", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0.5, 5)
        ax.set_ylim(0, max(F_vals)*1.2 if max(F_vals) > 0 else 1)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)

    # ---------- 4. ANIMATION ----------
    st.subheader("3. Animation - Charges Dekho")
    st.caption("PLAY dabao. Same hon to door bhagenge, Opposite hon to paas ayenge.")
    is_same = "Same" in charge_type
    anim_html = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <div style="position:relative; width:100%; max-width:440px; height:180px; background:linear-gradient(#DBEAFE,#F3F4F6); border-radius:12px; margin:auto; overflow:hidden; border:1px solid #ddd;">
        <div id="ch1" style="position:absolute; bottom:70px; left:20%; transform:translateX(-50%); width:48px; height:48px; background:#DC2626; border-radius:50%; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:16px;">+{q1}</div>
        <div id="ch2" style="position:absolute; bottom:70px; left:80%; transform:translateX(-50%); width:48px; height:48px; background:#2563EB; border-radius:50%; color:white; font-weight:bold; display:flex; align-items:center; justify-content:center; font-size:16px;">{'+' if is_same else '-'}{q2}</div>
        <div id="arrow" style="position:absolute; bottom:45px; left:30%; right:30%; text-align:center; font-size:22px; font-weight:bold; color:#0A2540;">{'⬅️ ➡️' if is_same else '➡️ ⬅️'}</div>
        <div style="position:absolute; top:8px; left:0; right:0; font-weight:bold; font-size:12px;">Force = {F:.3f} N • Faasla = {r} m</div>
        <div style="position:absolute; bottom:8px; left:0; right:0; font-size:12px; font-weight:bold; color:#64748B;">{'Same Charges = REPEL - Door Bhagenge' if is_same else 'Opposite Charges = ATTRACT - Paas Ayenge'}</div>
      </div>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px; max-width:440px; margin-left:auto; margin-right:auto;">
        <button onclick="playC()" style="flex:1; background:#2563EB; color:white; font-weight:bold; border:none; padding:12px; border-radius:8px;">▶ PLAY</button>
        <button onclick="resetC()" style="flex:1; background:#F3F4F6; color:black; font-weight:bold; border:2px solid #9CA3AF; padding:12px; border-radius:8px;">↻ RESET</button>
      </div>
      <p id="ctxt" style="font-weight:bold;">PLAY dabao...</p>
    </div>
    <script>
      var isSame = {str(is_same).lower()};
      var pos1=20; var pos2=80; var playingC=false; var timerC=null;
      function playC(){{ if(playingC) return; playingC=true; timerC=setInterval(function(){{ if(isSame){{ pos1-=0.5; pos2+=0.5; if(pos1<8){{ pos1=20; pos2=80; }} }} else {{ pos1+=0.5; pos2-=0.5; if(pos2-pos1<15){{ pos1=20; pos2=80; }} }} document.getElementById("ch1").style.left = pos1+"%"; document.getElementById("ch2").style.left = pos2+"%"; document.getElementById("ctxt").innerText = isSame ? "Door bhag rahe hain... REPEL!" : "Paas aa rahe hain... ATTRACT!"; }},40); }}
      function resetC(){{ playingC=false; clearInterval(timerC); pos1=20; pos2=80; document.getElementById("ch1").style.left="20%"; document.getElementById("ch2").style.left="80%"; document.getElementById("ctxt").innerText="PLAY dabao..."; }}
    </script>
    """
    components.html(anim_html, height=300)
    # ---------- 5. NUMERICAL ----------
    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Agar q1 = q2 = 5 µC hain aur r = 1 m hai, to Force kitni hogi? (k = 9 × 10⁹)**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `F = k × q1 × q2 / r²`
        **Step 2 - Values:** k = 9 × 10⁹, q1 = 5 × 10⁻⁶, q2 = 5 × 10⁻⁶, r = 1
        **Step 3 - Hal:** `F = 9 × 10⁹ × 25 × 10⁻¹² / 1 = 225 × 10⁻³`
        **Answer: F = 0.225 N**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("5. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Same charges (+ +) hon to kya hoga?", ["Attract - Paas Ayenge", "Repel - Door Bhagenge", "Kuch nahi hoga"], key="coul_q1")
    if st.button("Q1 Check Karo", key="coul_b1"):
        if q1 == "Repel - Door Bhagenge":
            st.success("✅ Sahi! Same charges repel karte hain.")
        else:
            st.error("❌ Galat. Same charges Repel karte hain.")

    q2 = st.radio("Q2. Faasla double karo to Force kya hogi?", ["Double", "4 guna kam", "Same rahegi"], key="coul_q2")
    if st.button("Q2 Check Karo", key="coul_b2"):
        if q2 == "4 guna kam":
            st.success("✅ Bilkul sahi! r² ki wajah se Force 4 guna kam ho jati hai.")
        else:
            st.error("❌ Galat. Force 4 guna kam ho jati hai.")

    q3 = st.radio("Q3. k ki value kitni hai?", ["9 × 10⁹", "6.6 × 10⁻³⁴", "9.8"], key="coul_q3")
    if st.button("Q3 Check Karo", key="coul_b3"):
        if q3 == "9 × 10⁹":
            st.success("✅ Perfect! k = 9 × 10⁹ hota hai.")
        else:
            st.error("❌ Galat. k = 9 × 10⁹ hota hai.")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Coulomb's Law mukammal kar liya.")