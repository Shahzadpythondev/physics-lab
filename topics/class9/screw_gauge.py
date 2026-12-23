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
        <div style="font-size:32px; font-weight:800; color:#FFFFFF; margin:4px 0;">🔩 Screw Gauge</div>
        <div style="display:inline-block; background:#FFFFFF; color:#0A2540; font-size:14px; font-weight:600; padding:7px 12px; border-radius:20px; margin-top:8px;">Vernier se bhi zyada bareek. Taar ki motai 0.01 mm tak naap lo.</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- 1. CONCEPT ----------
    st.subheader("1. Concept - Pehle Ye Samjho")
    st.info("**Seedha Matlab:** Screw Gauge ek **pech (screw)** ki tarah ghoomta hai. Jitna ghoomao, utna aage jata hai. Isse hum **taar ki motai, kagaz ki motai, ball ka diameter** naapte hain. Ye Vernier se bhi **10 guna zyada bareek** hai.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**📏 1. Main Scale (MSR)**\n\nSeedhi wali scale, pech ke upar.\n\n**Kaise parhen?** Thimble ke kinare se **pehle** wali reading.")
    with c2:
        st.markdown("**🔄 2. Circular (n)**\n\nGhoomne wali gol scale.\n\nWo **1 line** jo seedhi line se **bilkul mili** ho.")
    with c3:
        st.markdown("**✨ 3. Least Count**\n\nKitni bareek cheez naap sakte ho?\n\n`L.C = 0.01 mm`")

    st.success("**Yaad Rakhne Wala Rule:**\n- **Pitch = 1 mm** - 1 poora chakkar = 1 mm aage\n- **Circular Divisions = 100**\n- **L.C = Pitch / 100 = 1 / 100 = 0.01 mm**\n- **Formula:** `Total = MSR + (n × 0.01)`")

    # ---------- 2 + 3. SLIDER AUR REAL SCALE SATH SATH ----------
    st.subheader("2. Slider + Real Scale - Sath Sath Dekho")
    st.caption("Bain taraf slider hilao, dain taraf REAL Screw Gauge sath hi badlega.")

    left, right = st.columns([1, 1])
    with left:
        msr = st.slider("MSR - Thimble Se Pehle Kya Hai? (mm)", 0, 10, 2)
        n = st.slider("n - Konsi Circular Line Mili? (0-100)", 0, 100, 34)
        lc = 0.01
        circular_part = n * lc
        total = msr + circular_part
        total_cm = total / 10
        m1, m2 = st.columns(2)
        m1.metric("Total Reading", f"{total:.2f} mm")
        m2.metric("Total (cm)", f"{total_cm:.3f} cm")
        m3, m4 = st.columns(2)
        m3.metric("MSR", f"{msr} mm")
        m4.metric("Circular Part", f"{circular_part:.2f} mm")
        if n == 0:
            st.info("n = 0 hai, Total = MSR hi hoga.")
        else:
            st.success(f"{n} wali line mili hai, isliye {circular_part:.2f} mm add hoga. Total = {total:.2f} mm")
        st.caption("Orange wali line hi n hai. Baaki lines mat gino.")

    with right:
        # ---------- REAL SCALE - PROFESSIONAL SCREW GAUGE ----------
        # Circular scale ticks around - show 0-100 but zoomed near n
        ticks_html = ""
        # Show 20 ticks around n for clarity, but highlight n
        start = max(0, n-10)
        end = min(100, n+10)
        for j in range(start, end+1):
            is_m = (j == n)
            col = "#EA580C" if is_m else "#2563EB"
            bg = "#FFF7ED" if is_m else "#fff"
            w = "4px" if is_m else "2px"
            ticks_html += f"<div style='flex:1; text-align:center; border-left:{w} solid {col}; height:48px; background:{bg}; position:relative;'><span style='position:absolute; bottom:-24px; left:-9px; font-size:13px; font-weight:800; color:{col};'>{j}</span></div>"
        scale_html = f"""
        <div style="font-family:Inter, sans-serif; background:#fff; border:1px solid #E2E8F0; border-radius:14px; padding:22px 16px 14px 16px; box-shadow:0 4px 16px rgba(0,0,0,0.04);">
          <div style="display:flex; justify-content:space-between; margin-bottom:6px;"><span style="font-size:11px; letter-spacing:1px; font-weight:700; color:#64748B;">MAIN SCALE (SLEEVE) • mm</span><span style="font-size:11px; font-weight:700; color:#EA580C;">● COINCIDING = {n}</span></div>
          <div style="background:linear-gradient(#F1F5F9,#E2E8F0); border:1px solid #CBD5E1; border-radius:8px; padding:16px 10px 8px 10px;">
            <div style="display:flex; justify-content:space-between; font-weight:800; font-size:14px; color:#0A2540; padding:0 4px;"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><span style="color:#2563EB;">MSR = {msr}</span></div>
            <div style="height:10px; border-bottom:3px solid #0A2540; margin-top:6px;"></div>
            <div style="height:10px; background:#fff;"></div>
            <div style="display:flex; border-top:3px solid #2563EB; background:#fff;">{ticks_html}</div>
          </div>
          <div style="display:flex; justify-content:space-between; margin-top:8px;"><span style="font-size:11px; letter-spacing:1px; font-weight:700; color:#64748B;">CIRCULAR SCALE • 100 Divisions • Zoomed View</span><span style="font-size:12px; font-weight:700; color:#0A2540;">L.C = 0.01 mm</span></div>
          <div style="margin-top:12px; background:#0A2540; color:#fff; border-radius:10px; padding:12px; display:flex; justify-content:space-between; align-items:center;"><span style="font-size:13px;">✓ <b style="color:#FDBA74;">{n} wali line</b> bilkul seedhi mili hai</span><b style="font-size:16px;">{total:.2f} mm</b></div>
          <div style="font-size:12px; color:#64748B; text-align:center; margin-top:8px;">Pitch = 1 mm • 1 Chakkar = 1 mm aage • Sirf Orange wali gino.</div>
        </div>
        """
        components.html(scale_html, height=340)

    # ---------- 4. ANIMATION - PROFESSIONAL ----------
    st.subheader("3. Animation - Screw Gauge in Action")
    st.caption("PLAY dabao. Pech ghoomega, taar ki motai naapi jayegi.")
    anim = f"""
    <div style="font-family:Inter,sans-serif; max-width:720px; margin:auto;">
      <div style="background:#fff; border:1px solid #E2E8F0; border-radius:14px; padding:16px; box-shadow:0 4px 16px rgba(0,0,0,0.04);">
        <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700; color:#64748B;"><span>SCREW GAUGE • LIVE</span><span id="liveTxt2" style="color:#0A2540;">MSR {msr} mm • n {n} • {total:.2f} mm</span></div>
        <div style="position:relative; height:120px; margin-top:14px; background:linear-gradient(#F8FAFC,#EFF6FF); border-radius:10px; overflow:hidden; border:1px solid #E2E8F0;">
          <div style="position:absolute; top:18px; left:16px; right:16px; height:34px; background:#fff; border:1.5px solid #0A2540; border-radius:6px; display:flex; justify-content:space-between; align-items:center; padding:0 10px; font-weight:800; font-size:12px; color:#0A2540;"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span><span style="font-size:10px; color:#64748B;">SLEEVE</span></div>
          <div id="wire" style="position:absolute; top:64px; left:190px; width:6px; height:36px; background:#F59E0B; border:2px solid #92400E; border-radius:3px;"></div>
          <div style="position:absolute; top:58px; left:150px; font-size:11px; font-weight:700; color:#64748B;">TAAR</div>
          <div id="screwJaw" style="position:absolute; top:60px; left:230px; width:40px; height:40px; background:#2563EB; border-radius:50%; color:#fff; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:11px;">⟳</div>
          <div id="thimble" style="position:absolute; top:64px; left:20px; width:96px; height:30px; background:#0A2540; color:#fff; border-radius:6px; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:11px;">THIMBLE {n}</div>
        </div>
        <div style="display:flex; gap:8px; margin-top:12px;">
          <button onclick="playS()" style="flex:1; background:#0A2540; color:#fff; border:none; padding:12px; border-radius:10px; font-weight:700;">▶ PLAY MEASUREMENT</button>
          <button onclick="resetS()" style="flex:1; background:#F1F5F9; border:1px solid #E2E8F0; padding:12px; border-radius:10px; font-weight:700;">↻ RESET</button>
        </div>
      </div>
    </div>
    <script>
      var p2=20, playing2=false, t2=null;
      function drawS(){{ document.getElementById("thimble").style.left=p2+"px"; document.getElementById("screwJaw").style.left=(p2+210)+"px"; var r={msr}+((p2-20)/160*1.0); document.getElementById("liveTxt2").innerText="MSR {msr} mm • n {n} • "+r.toFixed(2)+" mm"; }}
      function playS(){{ if(playing2) return; playing2=true; t2=setInterval(function(){{ p2+=0.7; if(p2>=180) p2=20; drawS(); }},35); }}
      function resetS(){{ playing2=false; clearInterval(t2); p2=20; drawS(); }} drawS();
    </script>
    """
    components.html(anim, height=280)

    # ---------- 5. NUMERICAL ----------
    st.subheader("4. Numerical - Board Wala Sawal")
    st.markdown("**Q: Agar MSR = 2 mm hai aur 34th line mili hai, to Taar ki motai kitni hogi? (L.C = 0.01 mm)**")
    with st.expander("✨ Step-by-Step Hal Dekho"):
        st.markdown("""
        **Step 1 - Formula:** `Total = MSR + (n × L.C)`
        **Step 2 - Values:** MSR = 2 mm, n = 34, L.C = 0.01 mm
        **Step 3 - Hal:** `Total = 2 + (34 × 0.01) = 2 + 0.34`
        **Answer: Total = 2.34 mm**
        """)

    # ---------- 6. MCQs ----------
    st.subheader("5. Apna Test Do - MCQs")
    st.caption("Jawab do, sahi / galat foran pata chalega.")

    q1 = st.radio("Q1. Screw Gauge ki Least Count kitni hoti hai?", ["0.01 mm", "0.1 mm", "1 mm"], key="screw_q1")
    if st.button("Q1 Check Karo", key="screw_b1"):
        if q1 == "0.01 mm":
            st.success("✅ Sahi! Screw Gauge Vernier se 10 guna zyada bareek hai.")
        else:
            st.error("❌ Galat. Sahi jawab: 0.01 mm")

    q2 = st.radio("Q2. Pitch ka matlab kya hai?", ["1 poora chakkar = 1 mm aage", "1 chakkar = 10 mm", "Pech ki lambai"], key="screw_q2")
    if st.button("Q2 Check Karo", key="screw_b2"):
        if q2 == "1 poora chakkar = 1 mm aage":
            st.success("✅ Bilkul sahi!")
        else:
            st.error("❌ Galat. Pitch = 1 chakkar me 1 mm aage.")

    q3 = st.radio("Q3. MSR = 2 mm, n = 34 ho to Total kitna hoga?", ["2.34 mm", "36 mm", "2 mm"], key="screw_q3")
    if st.button("Q3 Check Karo", key="screw_b3"):
        if q3 == "2.34 mm":
            st.success("✅ Perfect! 2 + (34 × 0.01) = 2.34 mm")
        else:
            st.error("❌ Galat. Hal: 2 + 0.34 = 2.34 mm")

    st.markdown("---")
    st.success("🎉 Mubarak ho! Tumne Screw Gauge mukammal kar liya.")