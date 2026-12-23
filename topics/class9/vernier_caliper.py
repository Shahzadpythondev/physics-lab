import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import math

def show():
    # ---------- VIP HEADER - CHAPTER NAHI LIKHA ----------
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0A2540,#2563EB); padding:22px; border-radius:16px;">
        <div style="font-size:13px; color:#DCE6FF;">CLASS 9 • PHYSICS • VIP PAID 🔒</div>
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">📏 Vernier Caliper</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Ruler fail ho jata hai yahan. 12.4 mm ko 12.4 hi parhna seekho.</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Vernier sirf 2 cheezon ka jor hai - **Main Scale + Vernier Scale.** Ruler kehta hai `12 mm se thora zyada hai, par kitna zyada? Pata nahi.` Vernier kehta hai `Thora zyada matlab 0.4 zyada hai.` Bas!")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**📏 1. Main Scale (MSR)**\n\nLambi wali Ruler wali scale.\n\nVernier ke **0** se **pehle** wali reading.")
    with c2:
        st.markdown("**🔍 2. Vernier (n)**\n\nChhoti si khisakne wali scale.\n\nWo **1 line** jo Main se **bilkul seedhi** mili ho.")
    with c3:
        st.markdown("**✨ 3. Least Count**\n\nKitni chhoti cheez naap sakte ho?\n\n`L.C = 0.1 mm`")

    st.success("**Yaad Rakhne Wala Rule:**\n- **Formula:** `Total = MSR + (n × 0.1)`\n- **MSR** = 0 se pehle wali reading, **n** = mili hui line\n- **Sirf 1 line** gino jo bilkul seedhi mil rahi ho, baaki terhi hongi\n- **L.C** hamesha **0.1 mm** hota hai")

    # ---------- 2 + 3. SLIDER AUR REAL SCALE SATH SATH ----------
    st.subheader("2. Slider + Real Scale - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf REAL Scale sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        msr = st.slider("MSR - 0 Se Pehle Kya Likha Hai? (mm)", 0, 30, 12)
        n = st.slider("n - Konsi Line Seedhi Mili? (0-10)", 0, 10, 4)
        lc = 0.1
        vernier_part = n * lc
        total = msr + vernier_part
        total_cm = total / 10
        m1, m2 = st.columns(2)
        m1.metric("Total Reading", f"{total:.1f} mm")
        m2.metric("Total (cm)", f"{total_cm:.2f} cm")
        m3, m4 = st.columns(2)
        m3.metric("MSR", f"{msr} mm")
        m4.metric("Vernier Part", f"{vernier_part:.1f} mm")
        if n == 0:
            st.info("n = 0 hai, matlab koi line nahi mili, Total = MSR hi hoga.")
        else:
            st.success(f"{n} wali line mili hai, isliye {vernier_part:.1f} mm add hoga. Total = {total:.1f} mm")
        st.caption("Orange wali line hi n hai. Baaki neeli lines terhi hain.")

    with right:
        # ---------- REAL SCALE - PROFESSIONAL WALA YAHI HAI ----------
        main_html = ""
        for i in range(msr-2, msr+4):
            main_html += f"<div style='flex:1; position:relative; border-left:2px solid #0A2540; height:52px;'><span style='position:absolute; top:-24px; left:-9px; font-size:15px; font-weight:800; color:#0A2540;'>{i}</span></div>"
        vernier_html = ""
        for j in range(0, 11):
            is_m = (j == n)
            col = "#EA580C" if is_m else "#2563EB"
            bg = "#FFF7ED" if is_m else "#fff"
            w = "4px" if is_m else "2px"
            vernier_html += f"<div style='flex:1; position:relative; border-left:{w} solid {col}; height:52px; background:{bg};'><span style='position:absolute; bottom:-26px; left:-7px; font-size:15px; font-weight:800; color:{col};'>{j}</span></div>"
        scale_html = f"""
        <div style="font-family:Inter, sans-serif; background:#fff; border:1px solid #E2E8F0; border-radius:14px; padding:22px 16px 14px 16px; box-shadow:0 4px 16px rgba(0,0,0,0.04);">
          <div style="display:flex; justify-content:space-between; margin-bottom:6px;"><span style="font-size:11px; letter-spacing:1px; font-weight:700; color:#64748B;">MAIN SCALE • mm</span><span style="font-size:11px; font-weight:700; color:#EA580C;">● COINCIDING = {n}</span></div>
          <div style="background:linear-gradient(#F1F5F9,#E2E8F0); border:1px solid #CBD5E1; border-radius:8px; padding:30px 10px 8px 10px;">
            <div style="display:flex; border-bottom:3px solid #0A2540;">{main_html}<div style="border-left:2px solid #0A2540; height:52px;"></div></div>
            <div style="height:10px; background:#fff; border-bottom:1px solid #E2E8F0;"></div>
            <div style="display:flex; border-top:3px solid #2563EB; background:#fff;">{vernier_html}<div style="border-left:2px solid #2563EB; height:52px;"></div></div>
          </div>
          <div style="display:flex; justify-content:space-between; margin-top:8px;"><span style="font-size:11px; letter-spacing:1px; font-weight:700; color:#64748B;">VERNIER SCALE • 10 Divisions</span><span style="font-size:12px; font-weight:700; color:#0A2540;">0 = {msr} mm se shuru</span></div>
          <div style="margin-top:12px; background:#0A2540; color:#fff; border-radius:10px; padding:12px; display:flex; justify-content:space-between; align-items:center;"><span style="font-size:13px;">✓ <b style="color:#FDBA74;">{n} wali line</b> bilkul seedhi mili hai</span><b style="font-size:16px;">{total:.1f} mm</b></div>
          <div style="font-size:12px; color:#64748B; text-align:center; margin-top:8px;">Baaki lines terhi hain — unko mat gino. Sirf Orange wali gino.</div>
        </div>
        """
        components.html(scale_html, height=340)

    # ---------- 4. ANIMATION - PROFESSIONAL WALA YAHI HAI ----------
    st.subheader("3. Animation - Real Caliper in Action")
    st.caption("PLAY dabao. Vernier khisakega, Gola naapa jayega.")
    anim = f"""
    <div style="font-family:Inter,sans-serif; max-width:720px; margin:auto;">
      <div style="background:#fff; border:1px solid #E2E8F0; border-radius:14px; padding:16px; box-shadow:0 4px 16px rgba(0,0,0,0.04);">
        <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700; color:#64748B;"><span>VERNIER CALIPER • LIVE</span><span id="liveTxt" style="color:#0A2540;">MSR {msr} mm • n {n} • {total:.1f} mm</span></div>
        <div style="position:relative; height:120px; margin-top:14px; background:linear-gradient(#F8FAFC,#EFF6FF); border-radius:10px; overflow:hidden; border:1px solid #E2E8F0;">
          <div style="position:absolute; top:14px; left:16px; right:16px; height:36px; background:#fff; border:1.5px solid #0A2540; border-radius:6px; display:flex; justify-content:space-between; align-items:center; padding:0 10px; font-weight:800; font-size:12px; color:#0A2540;"><span>11</span><span>12</span><span>13</span><span>14</span><span>15</span><span style="font-size:10px; color:#64748B;">MAIN SCALE</span></div>
          <div id="jawL" style="position:absolute; top:52px; left:150px; width:6px; height:52px; background:#0A2540; border-radius:3px;"></div>
          <div id="ball" style="position:absolute; top:56px; left:180px; width:44px; height:44px; background:radial-gradient(circle at 30% 30%, #FDE68A, #F59E0B); border:2px solid #92400E; border-radius:50%;"></div>
          <div id="jawR" style="position:absolute; top:52px; left:224px; width:6px; height:52px; background:#2563EB; border-radius:3px;"></div>
          <div id="vernBlock" style="position:absolute; top:56px; left:20px; width:96px; height:30px; background:#2563EB; color:#fff; border-radius:6px; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:11px;">VERNIER 0 1 2 3</div>
        </div>
        <div style="display:flex; gap:8px; margin-top:12px;">
          <button onclick="playP()" style="flex:1; background:#0A2540; color:#fff; border:none; padding:12px; border-radius:10px; font-weight:700;">▶ PLAY MEASUREMENT</button>
          <button onclick="resetP()" style="flex:1; background:#F1F5F9; border:1px solid #E2E8F0; padding:12px; border-radius:10px; font-weight:700;">↻ RESET</button>
        </div>
      </div>
    </div>
    <script>
      var p=20, playing=false, t=null;
      function drawP(){{ document.getElementById("vernBlock").style.left=p+"px"; document.getElementById("jawR").style.left=(p+204)+"px"; var r={msr}+((p-20)/160*1.0); document.getElementById("liveTxt").innerText="MSR {msr} mm • n {n} • "+r.toFixed(1)+" mm"; }}
      function playP(){{ if(playing) return; playing=true; t=setInterval(function(){{ p+=0.7; if(p>=180) p=20; drawP(); }},35); }}
      function resetP(){{ playing=false; clearInterval(t); p=20; drawP(); }} drawP();
    </script>
    """
    components.html(anim, height=280)

    # ---------- 5. NUMERICAL ----------
    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Agar MSR = 12 mm hai aur 4th line mil rahi hai, to Total Reading kitni hogi? (L.C = 0.1 mm)**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `Total = MSR + (n × L.C)`
        **Step 2 - Values:** MSR = 12 mm, n = 4, L.C = 0.1 mm
        **Step 3 - Hal:** `Total = 12 + (4 × 0.1) = 12 + 0.4`
        **Answer: Total = 12.4 mm / 1.24 cm**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("5. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Vernier Caliper se kitni chhoti cheez naap sakte hain?", ["0.1 mm tak", "1 mm tak", "1 cm tak"], key="vern_q1")
    if st.button("Q1 Check Karo", key="vern_b1"):
        if q1 == "0.1 mm tak":
            st.success("✅ Sahi! Isliye isko precise kehte hain.")
        else:
            st.error("❌ Galat. Sahi jawab: 0.1 mm tak")

    q2 = st.radio("Q2. n ka matlab kya hai?", ["Wo line jo seedhi mili hai", "Total lines", "Main Scale ki reading"], key="vern_q2")
    if st.button("Q2 Check Karo", key="vern_b2"):
        if q2 == "Wo line jo seedhi mili hai":
            st.success("✅ Bilkul sahi! Sirf mili hui line ginte hain.")
        else:
            st.error("❌ Galat. n = wo 1 line jo bilkul seedhi mil rahi hai.")

    q3 = st.radio("Q3. MSR = 10 mm, n = 5 ho to Total kitna hoga?", ["10.5 mm", "15 mm", "10 mm"], key="vern_q3")
    if st.button("Q3 Check Karo", key="vern_b3"):
        if q3 == "10.5 mm":
            st.success("✅ Perfect! 10 + (5 × 0.1) = 10.5 mm")
        else:
            st.error("❌ Galat. Hal: 10 + 0.5 = 10.5 mm")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Vernier Caliper mukammal kar liya.")