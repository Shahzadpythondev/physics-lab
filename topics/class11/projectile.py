import streamlit as st
import numpy as np
from topics.common import show_header, show_graph, show_animation, show_mcqs

def show():
    show_header("Projectile Motion", "Class 11")

    st.subheader("1. Learn with Slider")
    c1, c2 = st.columns(2)
    with c1:
        u = st.slider("Speed (m/s)", 0, 50, 15)
    with c2:
        angle = st.slider("Angle (degree)", 0, 90, 45)
    g = 9.8

    if u == 0 or angle == 0:
        st.warning("Speed or Angle is 0. Ball will not move.")
    else:
        theta = np.radians(angle)
        # --- 4 Main Formulas ---
        time_of_flight = 2 * u * np.sin(theta) / g
        max_height = (u**2 * np.sin(theta)**2) / (2 * g)
        range_val = (u**2 * np.sin(2 * theta)) / g
        max_range = (u**2) / g  # Max Range is always at 45 degree

        time_vals = np.linspace(0, time_of_flight, 100)
        x = u * np.cos(theta) * time_vals
        y = u * np.sin(theta) * time_vals - 0.5 * g * time_vals**2

        # --- 4 Boxes in 2 Rows ---
        col1, col2 = st.columns(2)
        col1.metric("Max Height", f"{max_height:.1f} m")
        col2.metric("Time of Flight", f"{time_of_flight:.1f} s")

        col3, col4 = st.columns(2)
        col3.metric("Range", f"{range_val:.1f} m")
        col4.metric("Max Range (at 45°)", f"{max_range:.1f} m")

        st.info(f"At Angle {angle}° and Speed {u} m/s, Ball goes {range_val:.1f} m far. Max Range is {max_range:.1f} m.")

        st.subheader("2. Graph")
        show_graph(x, y, max_height, range_val)

        st.subheader("3. Animation")
        show_animation(x, y, max_height, range_val)

        st.markdown("---")
        st.subheader("4. Numerical - Step by Step")
        st.write("**Question:** A ball is thrown with 20 m/s at 45°. Find Max Height, Time of Flight and Range?")
        if st.button("See Step by Step Answer"):
            st.write("**Step 1: Formulas**")
            st.code("H = u^2 * sin^2(theta) / 2g")
            st.code("T = 2 * u * sin(theta) / g")
            st.code("R = u^2 * sin(2*theta) / g")
            st.write("**Step 2: Put Values (u=20, angle=45, g=9.8)**")
            h_ans = (20**2 * np.sin(np.radians(45))**2) / (2 * 9.8)
            t_ans = 2 * 20 * np.sin(np.radians(45)) / 9.8
            r_ans = (20**2 * np.sin(np.radians(90))) / 9.8
            st.code(f"H = {h_ans:.2f} m")
            st.code(f"T = {t_ans:.2f} s")
            st.code(f"R = {r_ans:.2f} m")
            st.success(f"Final Answer: H = {h_ans:.2f} m, T = {t_ans:.2f} s, R = {r_ans:.2f} m")

        mcqs = [
            ("At which angle Range is Maximum?", ["30°", "45°", "60°", "90°"], "45°", "45° gives max range."),
            ("Time of Flight depends on?", ["Only Speed", "Only Angle", "Speed and Angle", "Only Gravity"], "Speed and Angle", "T = 2u sin(theta) / g"),
            ("If Speed is doubled, Range becomes?", ["Double", "4 Times", "Half", "Same"], "4 Times", "Range depends on u^2, so 4 times."),
        ]
        show_mcqs(mcqs)