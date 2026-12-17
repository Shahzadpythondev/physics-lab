import streamlit as st
import matplotlib.pyplot as plt
import time
from config import COLORS

def show_header(title, class_name):
    st.title(title)
    st.write("Physics Dekho Aur Seekho")
    st.write(f"{class_name} - FREE | By Sir Shahzad")
    st.markdown("---")

def show_graph(x, y, max_h, max_r):
    fig, ax = plt.subplots(figsize=(6, 2.8))
    ax.plot(x, y, color=COLORS["graph_line"], linewidth=3)
    ax.fill_between(x, y, color=COLORS["graph_line"], alpha=0.08)
    ax.scatter([0], [0], color="#0A2540", s=60, zorder=5)
    if max_r > 0:
        ax.scatter([max_r], [0], color="green", s=60, zorder=5)
    if max_h > 1:
        ax.scatter([max_r/2], [max_h], color="red", s=60, zorder=5)
        ax.text(max_r/2, max_h + max_h*0.1, f"Max {max_h:.1f} m", ha="center", fontsize=9, color="#0A2540", weight="bold")
    ax.set_xlabel("Distance (m)")
    ax.set_ylabel("Height (m)")
    ax.set_title("Projectile Path", color="#0A2540", weight="bold", fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, max(max_r*1.1, 5))
    ax.set_ylim(0, max(max_h*1.3, 5))
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)

def show_animation(x, y, max_h, max_r):
    # --- Button Colors Fix ---
    st.markdown("""
    <style>
    div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(1) button {
        background-color: #2563EB !important; color: white !important; font-weight: bold !important;
    }
    div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(2) button {
        background-color: #DC2626 !important; color: white !important; font-weight: bold !important;
    }
    div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(3) button {
        background-color: #E5E7EB !important; color: black !important; font-weight: bold !important; border: 1px solid #9CA3AF !important;
    }
    </style>
    """, unsafe_allow_html=True)

    if "playing" not in st.session_state:
        st.session_state.playing = False
    if "frame" not in st.session_state:
        st.session_state.frame = 0

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("▶ PLAY", key="play_anim"):
            st.session_state.playing = True
    with c2:
        if st.button("⏹ STOP", key="stop_anim"):
            st.session_state.playing = False
    with c3:
        if st.button("↻ RESET", key="reset_anim"):
            st.session_state.playing = False
            st.session_state.frame = 0

    plot_area = st.empty()

    if not st.session_state.playing:
        fig2, ax2 = plt.subplots(figsize=(6, 2.8))
        ax2.plot(x, y, color="#E0E0E0", linewidth=2)
        ax2.scatter([x[0]], [y[0]], color="#FF6B00", s=200, zorder=5)
        ax2.set_xlabel("Distance (m)")
        ax2.set_ylabel("Height (m)")
        ax2.set_title(f"Ball in Air - {x[0]:.1f} m")
        ax2.set_xlim(0, max(max_r*1.1, 5))
        ax2.set_ylim(0, max(max_h*1.3, 5))
        ax2.grid(True, alpha=0.3)
        plot_area.pyplot(fig2, use_container_width=True)
        plt.close(fig2)
        return

    # --- AUTO LOOP - Jab tak STOP na dabao ---
    while st.session_state.playing:
        i = st.session_state.frame % len(x)
        fig2, ax2 = plt.subplots(figsize=(6, 2.8))
        ax2.plot(x, y, color="#E0E0E0", linewidth=2)
        ax2.scatter([x[i]], [y[i]], color="#FF6B00", s=200, zorder=5)
        ax2.set_xlabel("Distance (m)")
        ax2.set_ylabel("Height (m)")
        ax2.set_title(f"Ball in Air - {x[i]:.1f} m")
        ax2.set_xlim(0, max(max_r*1.1, 5))
        ax2.set_ylim(0, max(max_h*1.3, 5))
        ax2.grid(True, alpha=0.3)
        plot_area.pyplot(fig2, use_container_width=True)
        plt.close(fig2)
        st.session_state.frame += 2
        time.sleep(0.05)
        if st.session_state.frame >= len(x):
            st.session_state.frame = 0
            time.sleep(0.3)
def show_mcqs(mcqs):
    st.markdown("---")
    st.subheader("5. MCQs - Test Yourself (3 MCQs)")
    for i, (q, options, correct, explain) in enumerate(mcqs):
        st.write(f"**Q{i+1}. {q}**")
        ans = st.radio(f"Select Answer Q{i+1}", options, key=f"mcq_{i}_{q[:8]}", index=None)
        if ans:
            if ans == correct:
                st.success(f"Correct! {explain}")
            else:
                st.error(f"Wrong. Correct Answer is {correct}.")
                