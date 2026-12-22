import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def show():
    st.markdown("""<div style="background:linear-gradient(135deg,#7C3AED,#DB2777);border-radius:16px;padding:22px;color:white;"><h1 style="color:white;margin:0;">💪 Forces - Class 9</h1><p style="color:#F5D0FE;">Force lagao, Acceleration dekho! F = ma</p></div>""", unsafe_allow_html=True)
    st.write("")

    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.subheader("🎛️ Controls")
        mass = st.slider("Mass (kg)", 1, 20, 5)
        force = st.slider("Applied Force (N)", 0, 100, 40)
        friction = st.slider("Friction Force (N)", 0, 30, 10)
        time = st.slider("Time (s)", 1, 10, 5)

    net_force = force - friction
    if net_force < 0:
        net_force = 0
    accel = net_force / mass if mass > 0 else 0
    distance = 0.5 * accel * time**2
    velocity = accel * time

    with col2:
        st.subheader("📊 Result")
        c1, c2, c3 = st.columns(3)
        c1.metric("Net Force", f"{net_force:.1f} N")
        c2.metric("Acceleration", f"{accel:.2f} m/s²")
        c3.metric("Distance", f"{distance:.1f} m")
        st.write(f"**Formula:** F = ma  →  a = F / m = {net_force} / {mass} = **{accel:.2f} m/s²**")
        st.write(f"**Final Velocity:** v = a × t = {velocity:.1f} m/s")

        # Graph - Force vs Acceleration
        forces = np.linspace(0, 100, 50)
        accs = forces / mass
        fig, ax = plt.subplots(figsize=(6, 3))
        ax.plot(forces, accs, color="#7C3AED", linewidth=3)
        ax.scatter([force], [accel], color="#DB2777", s=120, zorder=5)
        ax.set_xlabel("Force (N)")
        ax.set_ylabel("Acceleration (m/s²)")
        ax.set_title(f"Force vs Acceleration (Mass = {mass} kg)")
        ax.grid(alpha=0.3)
        st.pyplot(fig)

    st.info("💡 **Seekho:** Force zyada → Acceleration zyada. Mass zyada → Acceleration kam. Friction hamesha harkat ke khilaaf lagti hai.")

    st.subheader("📝 Numerical Practice")
    st.write(f"Q: Agar {mass} kg ki cheez pe {force} N force lage aur {friction} N friction ho, to acceleration kitni hogi?")
    st.write(f"**Hal:** Net F = {force} - {friction} = {net_force} N,  a = F/m = {accel:.2f} m/s²")