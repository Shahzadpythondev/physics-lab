import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time
from topics.common import show_header, show_mcqs

def show():
    show_header("Coulomb's Law", "Class 12")
    st.success("👉 Two charges attract or repel each other. Same charges repel, Opposite charges attract. This force is Coulomb's Force.")

    # 1. CONCEPT
    st.subheader("1. Concept in 10 Seconds")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.error("**Same Charges**\n\n+ and +  OR  - and -\n\nREPEL each other\n\nPush away")
    with c2:
        st.success("**Opposite Charges**\n\n+ and -\n\nATTRACT each other\n\nPull towards")
    with c3:
        st.info("**Distance**\n\nDistance zyada hogi to Force KAM hogi\n\nDistance kam hogi to Force ZYADA hogi")
    st.write("**Main Rule:** Charge zyada hoga to Force zyada hogi. Distance zyada hogi to Force kam hogi.")
    st.code("F = k x (q1 x q2) / r^2")
    st.code("k = 9 x 10^9 Nm2/C2")
    st.markdown("---")

    # 2. PLAYGROUND - SLIDER + GRAPH EK HI LINE ME
    st.subheader("2. Playground - Move Slider, See Force Change")
    col_left, col_right = st.columns([1, 1.3])
    with col_left:
        q1 = st.slider("Charge q1 (micro C)", 1, 20, 5)
        q2 = st.slider("Charge q2 (micro C)", 1, 20, 5)
        r = st.slider("Distance r (m)", 0.1, 2.0, 1.0, step=0.1)
        charge_type = st.selectbox("Charge Type", ["Same Charges (+ +) - Repel", "Opposite Charges (+ -) - Attract"])
        k = 9e9
        q1_c = q1 * 1e-6
        q2_c = q2 * 1e-6
        F = k * q1_c * q2_c / (r**2)
        st.metric("Force F", f"{F:.3f} N")
        if "Same" in charge_type:
            st.error("Force is REPULSIVE. Charges push each other away.")
        else:
            st.success("Force is ATTRACTIVE. Charges pull each other.")
        st.info("Try: Distance ko 1.0 se 0.5 karo. Force 4 guna ho jayegi!")
    with col_right:
        st.write("**Graph - Force vs Distance**")
        r_vals = np.linspace(0.1, 2.0, 100)
        F_vals = k * q1_c * q2_c / (r_vals**2)
        fig, ax = plt.subplots(figsize=(5, 3.0))
        ax.plot(r_vals, F_vals, color="#FF6B00", linewidth=3)
        ax.scatter([r], [F], color="#0A2540", s=80, zorder=5)
        ax.axvline(r, color="#0A2540", linestyle="--", alpha=0.5)
        ax.set_xlabel("Distance r (m)")
        ax.set_ylabel("Force F (N)")
        ax.set_title("Force Decreases Fast When Distance Increases", color="#0A2540", weight="bold", fontsize=11)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
    st.markdown("---")

    # 3. ANIMATION - PLAY + RESET
    st.subheader("3. Animation - Press PLAY")
    st.write("Press PLAY to see Charges Attract or Repel.")
    b1, b2 = st.columns([1, 1])
    with b1:
        play = st.button("▶ PLAY")
    with b2:
        reset = st.button("⟲ RESET")
    anim_box = st.empty()

    def draw_charges(dist, is_same):
        fig_a, ax_a = plt.subplots(figsize=(6, 2.4))
        ax_a.set_xlim(0, 10)
        ax_a.set_ylim(0, 2)
        ax_a.axis("off")
        # Ground line
        ax_a.plot([0, 10], [0.4, 0.4], color="#0A2540", linewidth=1)
        # Charge 1 - Left
        x1 = 5 - dist/2
        x2 = 5 + dist/2
        c1_color = "#FF6B00"
        c2_color = "#FF6B00" if is_same else "#0A2540"
        c1_label = "+"
        c2_label = "+" if is_same else "-"
        ax_a.add_patch(plt.Circle((x1, 1.0), 0.5, facecolor=c1_color, edgecolor="black", linewidth=2))
        ax_a.text(x1, 1.0, c1_label, color="white", ha="center", va="center", weight="bold", fontsize=16)
        ax_a.text(x1, 0.2, f"q1 = {q1} uC", color="#0A2540", ha="center", weight="bold", fontsize=9)
        ax_a.add_patch(plt.Circle((x2, 1.0), 0.5, facecolor=c2_color, edgecolor="black", linewidth=2))
        ax_a.text(x2, 1.0, c2_label, color="white", ha="center", va="center", weight="bold", fontsize=16)
        ax_a.text(x2, 0.2, f"q2 = {q2} uC", color="#0A2540", ha="center", weight="bold", fontsize=9)
        # Arrows
        if is_same:
            # Repel - Arrows outward
            ax_a.annotate("", xy=(x1-1.0, 1.0), xytext=(x1-0.5, 1.0), arrowprops=dict(arrowstyle="->", color="red", lw=2))
            ax_a.annotate("", xy=(x2+1.0, 1.0), xytext=(x2+0.5, 1.0), arrowprops=dict(arrowstyle="->", color="red", lw=2))
            ax_a.text(5, 1.7, "REPEL - Pushing Away", color="red", ha="center", weight="bold", fontsize=11)
        else:
            # Attract - Arrows inward
            ax_a.annotate("", xy=(x1+0.5, 1.0), xytext=(x1+1.0, 1.0), arrowprops=dict(arrowstyle="->", color="green", lw=2))
            ax_a.annotate("", xy=(x2-0.5, 1.0), xytext=(x2-1.0, 1.0), arrowprops=dict(arrowstyle="->", color="green", lw=2))
            ax_a.text(5, 1.7, "ATTRACT - Pulling Together", color="green", ha="center", weight="bold", fontsize=11)
        # Distance label
        ax_a.plot([x1, x2], [0.6, 0.6], color="#0A2540", linewidth=1)
        ax_a.text(5, 0.65, f"r = {dist:.1f} m", color="#0A2540", ha="center", fontsize=8)
        fig_a.tight_layout()
        return fig_a

    is_same = "Same" in charge_type
    # Base distance for animation - use slider r
    base_dist = r * 2  # Scale for screen

    if reset:
        fig_r = draw_charges(base_dist, is_same)
        anim_box.pyplot(fig_r, use_container_width=True)
        plt.close(fig_r)
        st.info("Reset Done. Charges are back at starting distance.")

    if play:
        for i in range(30):
            # Slow move - Repel to far, Attract to near
            if is_same:
                d_now = base_dist + i * 0.08  # Door jayenge
            else:
                d_now = max(1.0, base_dist - i * 0.08)  # Paas ayenge
            fig_f = draw_charges(d_now, is_same)
            anim_box.pyplot(fig_f, use_container_width=True)
            plt.close(fig_f)
            time.sleep(0.12)
        if is_same:
            st.success("Done! Same charges pushed each other away.")
        else:
            st.success("Done! Opposite charges pulled each other together.")
    else:
        if not reset:
            fig_first = draw_charges(base_dist, is_same)
            anim_box.pyplot(fig_first, use_container_width=True)
            plt.close(fig_first)
    st.markdown("---")

    # 4. FORMULA + NUMERICAL
    st.subheader("4. Formula")
    st.code("F = k x (q1 x q2) / r^2")
    st.code("k = 9 x 10^9 Nm2/C2")
    st.write("**Trick:** Agar Distance 2 guna karo to Force 4 guna KAM ho jayegi. Agar Charge 2 guna karo to Force 2 guna ho jayegi.")
    st.subheader("5. Numerical - Try Yourself")
    st.write("**Question:** If q1 = 5 uC, q2 = 5 uC, r = 1 m, what is Force?")
    if st.button("See Step by Step Answer"):
        st.code("F = k x (q1 x q2) / r^2")
        st.code("F = 9 x 10^9 x (5 x 10^-6 x 5 x 10^-6) / 1^2")
        st.code("F = 9 x 10^9 x 25 x 10^-12")
        st.code("F = 225 x 10^-3 = 0.225 N")
        st.success("Final Answer: F = 0.225 N")
    mcqs = [
        ("Coulomb's Force depends on?", ["Only Charge", "Only Distance", "Charge and Distance", "Mass"], "Charge and Distance", "F depends on both Charges and Distance."),
        ("Same charges do?", ["Attract", "Repel", "No Force", "Stick"], "Repel", "Same charges repel each other."),
        ("If Distance is doubled, Force will be?", ["Same", "2 times", "4 times Less", "4 times More"], "4 times Less", "F is proportional to 1 / r^2. Double distance = 1/4 Force."),
    ]
    show_mcqs(mcqs)