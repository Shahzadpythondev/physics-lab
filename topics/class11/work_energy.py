import streamlit as st
import numpy as np
from topics.common import show_header, show_graph, show_animation, show_mcqs

def show():
    show_header("Work & Energy", "Class 11 - Paid Topic 🔒")

    st.subheader("1. Learn with Slider")
    c1, c2 = st.columns(2)
    with c1:
        F = st.slider("Force F (N)", 0, 100, 20)
    with c2:
        d = st.slider("Distance d (m)", 0, 50, 10)
    angle = st.slider("Force aur Distance ke Darmiyan Angle (degree)", 0, 90, 60)

    if F == 0 or d == 0:
        st.warning("Force ya Distance 0 hai. Work 0 hoga.")
    else:
        theta = np.radians(angle)
        # --- 4 Main Formulas ---
        work = F * d * np.cos(theta)
        max_work = F * d  # Jab angle 0 ho
        ke_gain = work  # Work-Energy Theorem: W = Change in KE
        power = work / 2  # Agar time 2 sec ho to, P = W / t

        # Graph ke liye - Distance badhne se Work badhta hai
        x = np.linspace(0, d, 100)
        y = F * x * np.cos(theta)

        # --- 4 Boxes in 2 Rows ---
        col1, col2 = st.columns(2)
        col1.metric("Work Done W", f"{work:.1f} J")
        col2.metric("Max Work (0° pe)", f"{max_work:.1f} J")
        col3, col4 = st.columns(2)
        col3.metric("KE Gain (W = ΔKE)", f"{ke_gain:.1f} J")
        col4.metric("Power (t=2s)", f"{power:.1f} W")

        st.info(f"F = {F} N, d = {d} m, Angle = {angle}° -> Work = {work:.1f} J, Max Work = {max_work:.1f} J")

        st.subheader("2. Graph")
        show_graph(x, y, work, d)

        st.subheader("3. Animation")
        show_animation(x, y, work, d)

        st.markdown("---")
        st.subheader("4. Numerical - Step by Step")
        st.write("**Question:** F = 20 N, d = 10 m, Angle = 60°. Find Work Done?")
        if st.button("See Step by Step Answer"):
            st.write("**Step 1: Formula**")
            st.code("W = F * d * cos(theta)")
            st.write("**Step 2: Put Values (F=20, d=10, angle=60, cos60=0.5)**")
            w_ans = 20 * 10 * np.cos(np.radians(60))
            st.code(f"W = 20 x 10 x 0.5 = {w_ans:.2f} J")
            st.success(f"Final Answer: W = {w_ans:.2f} J")

        mcqs = [
            ("Work ka formula kya hai?", ["F x d", "F d cos(theta)", "m g h", "1/2 m v^2"], "F d cos(theta)", "W = F d cos(theta)"),
            ("Jab Angle 90° ho to Work?", ["Max", "0", "F d", "Half"], "0", "cos 90 = 0, isliye Work 0."),
            ("Work-Energy Theorem ke mutabiq W = ?", ["Change in PE", "Change in KE", "Force", "Power"], "Change in KE", "W = ΔKE"),
        ]
        show_mcqs(mcqs)