import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time
from topics.common import show_header, show_mcqs

def show():
    show_header("Simple Pendulum", "Class 10")
    st.success("👉 A small bob tied with a thread, when pulled and released, keeps moving left and right. This is Simple Pendulum.")

    # 1. CONCEPT
    st.subheader("1. Concept in 10 Seconds")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.error("**Left Extreme**\n\nHeight = MAX\n\nVelocity = 0\n\nBob stops for a moment")
    with c2:
        st.success("**Mean Position**\n\nHeight = MIN\n\nVelocity = MAX\n\nBob is fastest here")
    with c3:
        st.error("**Right Extreme**\n\nHeight = MAX\n\nVelocity = 0\n\nBob stops for a moment")
    st.write("**Main Rule:** Bob always moves towards Mean Position. One complete Left -> Right -> Left is called One Vibration.")
    st.code("T = 2pi x sqrt(L / g)")
    st.markdown("---")

    # 2. PLAYGROUND - SLIDER + GRAPH EK HI LINE ME
    st.subheader("2. Playground - Move Slider, See Graph Change")
    col_left, col_right = st.columns([1, 1.3])
    with col_left:
        L = st.slider("Length of Thread L (m)", 0.2, 2.0, 1.0, step=0.1)
        g = st.slider("Gravity g (m/s2)", 1.6, 25.0, 10.0, step=0.1)
        angle = st.slider("Starting Angle (degrees)", 5, 45, 20)
        T = 2 * np.pi * np.sqrt(L / g)
        f = 1 / T
        st.metric("Time Period T", f"{T:.2f} s")
        st.metric("Frequency f", f"{f:.2f} Hz")
        st.write("**Try This:**")
        st.info("Length badhao to Time Period badhega. Gravity badhao to Time Period kam hoga. Mass se koi farq nahi parta!")
    with col_right:
        st.write("**Graph - Displacement vs Time**")
        t_vals = np.linspace(0, 2*T, 200)
        x_vals = np.deg2rad(angle) * np.cos(2*np.pi/T * t_vals)
        fig, ax = plt.subplots(figsize=(5, 3.0))
        ax.plot(t_vals, x_vals, color="#FF6B00", linewidth=3)
        ax.axhline(0, color="#0A2540", linewidth=1)
        ax.fill_between(t_vals, x_vals, alpha=0.1, color="#FF6B00")
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Displacement")
        ax.set_title("Pendulum Wave", color="#0A2540", weight="bold", fontsize=11)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
    st.markdown("---")

    # 3. ANIMATION - PLAY + RESET - FULL SWING + SLOW
    st.subheader("3. Animation - Press PLAY")
    st.write("Press PLAY to see Bob swinging Left and Right.")
    b1, b2 = st.columns([1, 1])
    with b1:
        play = st.button("▶ PLAY")
    with b2:
        reset = st.button("⟲ RESET")
    anim_box = st.empty()

    def draw_pendulum(theta_deg, L_val):
        fig_a, ax_a = plt.subplots(figsize=(5, 3.2))
        ax_a.set_xlim(-1.5, 1.5)
        ax_a.set_ylim(-1.4, 0.3)
        ax_a.axis("off")
        ax_a.plot([-1.2, 1.2], [0.2, 0.2], color="#0A2540", linewidth=8)
        ax_a.text(0, 0.28, "SUPPORT", color="#0A2540", ha="center", weight="bold", fontsize=9)
        theta = np.deg2rad(theta_deg)
        bob_x = L_val * np.sin(theta)
        bob_y = -L_val * np.cos(theta)
        ax_a.plot([0, 0], [0.2, -1.2], color="grey", linestyle=(0, (3, 3)), linewidth=1)
        ax_a.plot([0, bob_x], [0.2, bob_y], color="#0A2540", linewidth=2)
        ax_a.add_patch(plt.Circle((bob_x, bob_y), 0.18, facecolor="#FF6B00", edgecolor="#0A2540", linewidth=2))
        ax_a.text(bob_x, bob_y, "m", color="white", ha="center", va="center", weight="bold", fontsize=12)
        ax_a.text(-1.0, -1.2, "Left", color="#0A2540", ha="center", weight="bold")
        ax_a.text(0, -1.2, "Mean", color="green", ha="center", weight="bold")
        ax_a.text(1.0, -1.2, "Right", color="#0A2540", ha="center", weight="bold")
        ax_a.text(bob_x, bob_y-0.3, f"Angle = {theta_deg:.0f}", color="#0A2540", ha="center", fontsize=8)
        fig_a.tight_layout()
        return fig_a

    if reset:
        fig_r = draw_pendulum(angle, L)
        anim_box.pyplot(fig_r, use_container_width=True)
        plt.close(fig_r)
        st.info("Reset Done. Bob is back at Starting Angle.")

    if play:
        big_angle = max(angle, 35)
        for i in range(120):
            t_anim = i * (T / 30)
            theta_now = big_angle * np.cos(2*np.pi/T * t_anim)
            fig_f = draw_pendulum(theta_now, L)
            anim_box.pyplot(fig_f, use_container_width=True)
            plt.close(fig_f)
            time.sleep(0.12)
        st.success("Done! Bob moved Left -> Mean -> Right -> Mean -> Left. This is One Vibration.")
    else:
        if not reset:
            fig_first = draw_pendulum(angle, L)
            anim_box.pyplot(fig_first, use_container_width=True)
            plt.close(fig_first)
    st.markdown("---")

    # 4. FORMULA + NUMERICAL
    st.subheader("4. Formula")
    st.code("T = 2pi x sqrt(L / g)")
    st.code("f = 1 / T")
    st.write("**Trick:** Time Period sirf Length aur Gravity pe depend karta hai. Mass pe nahi. Lambi dori hogi to jhoola slow hoga.")
    st.subheader("5. Numerical - Try Yourself")
    st.write("**Question:** If Length = 1 m and g = 10 m/s2, what is Time Period?")
    if st.button("See Step by Step Answer"):
        st.code("T = 2pi x sqrt(L / g)")
        st.code("T = 2 x 3.14 x sqrt(1 / 10)")
        st.code("T = 6.28 x sqrt(0.1)")
        st.code("T = 6.28 x 0.316 = 1.98 s")
        st.success("Final Answer: T = 1.98 s - Almost 2 seconds.")
    mcqs = [
        ("Time Period of Pendulum depends on?", ["Mass", "Length and Gravity", "Colour", "Shape of Bob"], "Length and Gravity", "T depends only on Length and Gravity, not on Mass."),
        ("If Length is made 4 times, Time Period will be?", ["Same", "2 times", "4 times", "Half"], "2 times", "T is proportional to sqrt(L). sqrt(4) = 2."),
        ("At Mean Position, Velocity is?", ["Zero", "Maximum", "Minimum", "Same as Extreme"], "Maximum", "At Mean Position, Bob is fastest."),
    ]
    show_mcqs(mcqs)