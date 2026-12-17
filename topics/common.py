import streamlit as st
import matplotlib.pyplot as plt
import time
import streamlit.components.v1 as components
import json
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
    xs = json.dumps(x[::3].tolist())
    ys = json.dumps(y[::3].tolist())
    html_code = f"""
    <div style="text-align:center; font-family:sans-serif;">
      <canvas id="cv" width="340" height="220" style="border:1px solid #ddd; border-radius:12px; background:white; width:100%; max-width:420px;"></canvas>
      <div style="display:flex; gap:8px; justify-content:center; margin-top:10px;">
        <button onclick="play()" style="flex:1; background:#2563EB; color:#FFFFFF; font-weight:bold; font-size:15px; border:none; padding:12px; border-radius:8px; cursor:pointer;">▶ PLAY</button>
        <button onclick="stop()" style="flex:1; background:#DC2626; color:#FFFFFF; font-weight:bold; font-size:15px; border:none; padding:12px; border-radius:8px; cursor:pointer;">⏹ STOP</button>
        <button onclick="reset()" style="flex:1; background:#F3F4F6; color:#000000; font-weight:bold; font-size:15px; border:2px solid #9CA3AF; padding:12px; border-radius:8px; cursor:pointer;">↻ RESET</button>
      </div>
      <p id="txt" style="font-weight:bold; margin-top:8px; color:#000000;">Ball in Air - 0.0 m</p>
    </div>
    <script>
      var xs = {xs}; var ys = {ys};
      var maxX = {float(max_r)*1.1 + 1}; var maxY = {float(max_h)*1.3 + 1};
      var cv = document.getElementById("cv");
      var ctx = cv.getContext("2d");
      var i = 0; var playing = false; var timer = null;
      function draw() {{
        ctx.clearRect(0,0,cv.width,cv.height);
        ctx.strokeStyle = "#E0E0E0"; ctx.lineWidth = 2; ctx.beginPath();
        for(var k=0;k<xs.length;k++){{
          var px = 20 + (xs[k]/maxX)*(cv.width-40);
          var py = cv.height-20 - (ys[k]/maxY)*(cv.height-40);
          if(k==0) ctx.moveTo(px,py); else ctx.lineTo(px,py);
        }}
        ctx.stroke();
        var bx = 20 + (xs[i]/maxX)*(cv.width-40);
        var by = cv.height-20 - (ys[i]/maxY)*(cv.height-40);
        ctx.fillStyle = "#FF6B00"; ctx.beginPath(); ctx.arc(bx,by,10,0,2*Math.PI); ctx.fill();
        document.getElementById("txt").innerText = "Ball in Air - " + xs[i].toFixed(1) + " m";
      }}
      function play(){{ if(playing) return; playing=true; timer=setInterval(function(){{ i+=1; if(i>=xs.length){{ i=0; }} draw(); }}, 30); }}
      function stop(){{ playing=false; clearInterval(timer); }}
      function reset(){{ stop(); i=0; draw(); }}
      draw();
    </script>
    """
    components.html(html_code, height=310)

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