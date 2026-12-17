import streamlit as st
import numpy as np
from topics.common import show_header, show_graph, show_animation, show_mcqs

def show():
    show_header("Vectors", "Class 11 - Paid Topic 🔒")

    st.subheader("1. Learn with Slider")
    c1, c2 = st.columns(2)
    with c1:
        A = st.slider("Vector A ki Value", 0, 50, 10)
    with c2:
        B = st.slider("Vector B ki Value", 0, 50, 10)
    c3, c4 = st.columns(2)
    with c3:
        angle = st.slider("Dono ke Darmiyan Angle (degree)", 0, 180, 60)

    if A == 0 or B == 0:
        st.warning("A ya B 0 hai. Resultant nahi banega.")
    else:
        theta = np.radians(angle)
        # --- 4 Main Formulas ---
        resultant = np.sqrt(A**2 + B**2 + 2*A*B*np.cos(theta))
        direction = np.degrees(np.arctan2(B*np.sin(theta), A + B*np.cos(theta)))
        dot_product = A * B * np.cos(theta)
        cross_mag = A * B * np.sin(theta)

        # Graph ke liye points - A vector X-axis pe, B angle pe, Resultant
        x = [0, A, A + B*np.cos(theta), 0]
        y = [0, 0, B*np.sin(theta), 0]
        # Resultant ki line ke liye
        xr = np.linspace(0, A + B*np.cos(theta), 100)
        yr = np.linspace(0, B*np.sin(theta), 100)

        # --- 4 Boxes in 2 Rows ---
        col1, col2 = st.columns(2)
        col1.metric("Resultant R", f"{resultant:.1f}")
        col2.metric("Direction (phi)", f"{direction:.1f}°")

        col3, col4 = st.columns(2)
        col3.metric("Dot Product A.B", f"{dot_product:.1f}")
        col4.metric("Cross |AxB|", f"{cross_mag:.1f}")

        st.info(f"A = {A}, B = {B}, Angle = {angle}° -> Resultant = {resultant:.1f}, Direction = {direction:.1f}°, Dot = {dot_product:.1f}, Cross = {cross_mag:.1f}")

        st.subheader("2. Graph")
        show_graph(xr, yr, B*np.sin(theta), A + B*np.cos(theta))

        st.subheader("3. Animation")
        show_animation(xr, yr, B*np.sin(theta), A + B*np.cos(theta))

        st.markdown("---")
        st.subheader("4. Numerical - Step by Step")
        st.write("**Question:** A = 10, B = 10, Angle = 60°. Find Resultant, Dot Product aur Cross Product?")
        if st.button("See Step by Step Answer"):
            st.write("**Step 1: Formulas**")
            st.code("R = sqrt(A^2 + B^2 + 2AB cos(theta))")
            st.code("A.B = AB cos(theta)")
            st.code("|AxB| = AB sin(theta)")
            st.write("**Step 2: Put Values (A=10, B=10, angle=60)**")
            r_ans = np.sqrt(10**2 + 10**2 + 2*10*10*np.cos(np.radians(60)))
            dot_ans = 10 * 10 * np.cos(np.radians(60))
            cross_ans = 10 * 10 * np.sin(np.radians(60))
            st.code(f"R = {r_ans:.2f}")
            st.code(f"A.B = {dot_ans:.2f}")
            st.code(f"|AxB| = {cross_ans:.2f}")
            st.success(f"Final Answer: R = {r_ans:.2f}, Dot = {dot_ans:.2f}, Cross = {cross_ans:.2f}")

        mcqs = [
            ("Resultant maximum kab hota hai?", ["0°", "90°", "180°", "45°"], "0°", "Jab dono same direction me hon, cos 0 = 1."),
            ("Dot Product kya deta hai?", ["Vector", "Scalar", "Angle", "Force"], "Scalar", "A.B scalar hota hai."),
            ("Agar A aur B perpendicular hon to Dot Product?", ["0", "AB", "1", "Max"], "0", "cos 90 = 0."),
        ]
        show_mcqs(mcqs)