import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from topics.common import show_header, show_mcqs

def show():
    show_header("Speed, Velocity and Acceleration", "Class 9")
    st.write("Punjab Textbook All-Boards")
    st.markdown("---")

    # ---------- PART 1: SPEED ----------
    st.subheader("1. Speed")
    st.write("**What is Speed?** Speed tells how fast a body moves. It has only size, no direction.")
    st.write("**It is a Scalar Quantity.**")
    st.code("Speed = Distance / Time   OR   v = S / t")
    st.write("Unit: m/s")

    speed = st.slider("Speed (m/s) - Move to see Distance", 0, 20, 10)
    time_s = st.slider("Time for Speed (s)", 0, 20, 5)

    if time_s > 0 and speed > 0:
        dist = speed * time_s
        st.success(f"If Speed is {speed} m/s for {time_s} s, Distance = {dist} m")
        st.write("**Graph for Speed - Distance vs Time**")
        t_vals = np.linspace(0, time_s, 50)
        d_vals = speed * t_vals
        fig1, ax1 = plt.subplots(figsize=(6, 2.8))
        ax1.plot(t_vals, d_vals, color="#FF6B00", linewidth=3)
        ax1.set_xlabel("Time (s)")
        ax1.set_ylabel("Distance (m)")
        ax1.set_title("Speed Graph - Distance Increases with Time", color="#0A2540", weight="bold", fontsize=11)
        ax1.grid(True, alpha=0.3)
        ax1.set_xlim(0, max(time_s, 5))
        ax1.set_ylim(0, max(dist*1.2, 5))
        fig1.tight_layout()
        st.pyplot(fig1, use_container_width=True)

    st.markdown("---")

    # ---------- PART 2: VELOCITY - NO SLIDER ----------
    st.subheader("2. Velocity")
    st.write("**What is Velocity?** Velocity tells how fast AND in which direction body moves.")
    st.write("**It is a Vector Quantity.**")
    st.code("Velocity = Displacement / Time   OR   v = d / t")
    st.write("Unit: m/s, Direction must be written.")
    st.info("Example: If a car goes 50 m Towards East in 5 s, then Velocity = 50 / 5 = 10 m/s Towards East.")
    st.write("Speed has no direction. Velocity has direction. This is the only difference.")

    st.markdown("---")

    # ---------- PART 3: ACCELERATION - V-T GRAPH ----------
    st.subheader("3. Acceleration")
    st.write("**What is Acceleration?** When Velocity changes, it is called Acceleration.")
    st.write("**It is a Vector Quantity.**")
    st.code("Acceleration = Change in Velocity / Time   OR   a = (vf - vi) / t")
    st.write("Unit: m/s2")

    c1, c2 = st.columns(2)
    with c1:
        vi = st.slider("Initial Velocity vi (m/s)", 0, 30, 5)
    with c2:
        vf = st.slider("Final Velocity vf (m/s)", 0, 50, 15)
    t_a = st.slider("Time for Acceleration (s)", 1, 20, 5)

    acc = (vf - vi) / t_a

    # --- Positive vs Negative Explanation ---
    if vf > vi:
        st.success(f"Acceleration = {acc:.1f} m/s2 - POSITIVE Acceleration. Line goes UP. Velocity is INCREASING. Car is getting FASTER.")
    elif vf < vi:
        st.warning(f"Acceleration = {acc:.1f} m/s2 - NEGATIVE Acceleration. Line goes DOWN. Velocity is DECREASING. Car is getting SLOWER. This is also called Retardation / Deceleration.")
    else:
        st.info(f"Acceleration = 0 m/s2 - NO Acceleration. Line is FLAT. Velocity is CONSTANT. Car is moving with same speed.")

    # V-T Graph for Acceleration
    st.write("**Graph for Acceleration - Velocity vs Time (V-T Graph)**")
    st.write("In this graph, Slope = Acceleration.")
    st.write("**If Line goes UP = Positive Acceleration. If Line goes DOWN = Negative Acceleration (Retardation). If Line is FLAT = Zero Acceleration.**")
    t_vals2 = np.linspace(0, t_a, 50)
    v_vals2 = vi + acc * t_vals2
    fig2, ax2 = plt.subplots(figsize=(6, 2.8))
    ax2.plot(t_vals2, v_vals2, color="#0A2540", linewidth=3, label=f"Acceleration = {acc:.1f} m/s2")
    ax2.fill_between(t_vals2, v_vals2, color="#FF6B00", alpha=0.1)
    ax2.scatter([0], [vi], color="#0A2540", s=60, zorder=5)
    ax2.scatter([t_a], [vf], color="#FF6B00", s=60, zorder=5)
    ax2.set_xlabel("Time (s)")
    ax2.set_ylabel("Velocity (m/s)")
    ax2.set_title("V-T Graph - Slope is Acceleration", color="#0A2540", weight="bold", fontsize=11)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_xlim(0, max(t_a, 5))
    ax2.set_ylim(0, max(max(vi, vf)*1.2, 10))
    fig2.tight_layout()
    st.pyplot(fig2, use_container_width=True)

    st.markdown("---")

    # ---------- SUMMARY GRAPH - FIXED ----------
    st.subheader("4. Summary Graph - All 3 Together")
    st.write("This one graph clears full concept. See 3 lines together.")

    # FIX: Speed and Velocity ko alag alag rakha hai taake dono nazar ayen
    # Speed = 14 m/s (Uppar wali Blue Line)
    # Velocity = 10 m/s Towards East (Beech wali Orange Line)
    # Acceleration = Velocity Increasing (Green Line)
    t_sum = np.linspace(0, 10, 50)
    speed_line = np.full_like(t_sum, 14)  # 14 pe rakha, taake Orange se alag nazar aye
    velocity_line = np.full_like(t_sum, 10)  # 10 pe
    accel_line = 5 + 1.5 * t_sum

    fig3, ax3 = plt.subplots(figsize=(6, 2.8))
    ax3.plot(t_sum, speed_line, color="#0A2540", linewidth=2.5, linestyle="--", label="Speed - 14 m/s Constant (No Direction)")
    ax3.plot(t_sum, velocity_line, color="#FF6B00", linewidth=2.5, label="Velocity - 10 m/s Towards East (With Direction)")
    ax3.plot(t_sum, accel_line, color="green", linewidth=3, label="Acceleration - Velocity Increasing")
    ax3.set_xlabel("Time (s)")
    ax3.set_ylabel("Velocity / Speed (m/s)")
    ax3.set_title("Summary - Speed, Velocity and Acceleration Together", color="#0A2540", weight="bold", fontsize=11)
    ax3.legend(fontsize=8, loc="upper left")
    ax3.grid(True, alpha=0.3)
    ax3.set_ylim(0, 22)
    fig3.tight_layout()
    st.pyplot(fig3, use_container_width=True)
    st.info("Summary: Blue Line (Top) = Speed, Orange Line (Middle) = Velocity, Green Line (Going Up) = Acceleration.")

    st.markdown("---")
    st.subheader("5. Numerical - Step by Step")
    st.write("**Question (Example from Book):** An eagle dives to the ground along a 300 m path with an average speed of 60 m/s. How long does it take?")
    if st.button("See Step by Step Answer"):
        st.write("**Step 1: Formula**")
        st.code("Speed = Distance / Time  OR  t = S / v")
        st.write("**Step 2: Put Values**")
        st.code("S = 300 m, v = 60 m/s")
        st.code("t = 300 / 60")
        st.write("**Step 3: Solve**")
        st.code("t = 5 s")
        st.success("Final Answer: Time = 5 s")

    mcqs = [
        ("Speed is a ___ quantity?", ["Vector", "Scalar", "Both", "None"], "Scalar", "From Book Page 34: Speed is a Scalar quantity."),
        ("Velocity is defined as?", ["Distance / Time", "Displacement / Time", "Mass / Time", "Force / Time"], "Displacement / Time", "From Book: Velocity = Displacement / Time."),
        ("In V-T Graph, Slope shows?", ["Speed", "Distance", "Acceleration", "Force"], "Acceleration", "In V-T Graph, Slope = Acceleration."),
    ]
    show_mcqs(mcqs)