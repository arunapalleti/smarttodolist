import streamlit as st
import datetime
import pandas as pd
import plotly.express as px
from utils.database import load_json
from utils.task_manager import get_user_tasks
from utils.history_manager import get_user_history
from utils.styles import render_metric_card

# Redirect unauthorized access
if not st.session_state.get("logged_in"):
    st.warning("Please login first to view your profile.")
    st.switch_page("pages/Login.py")
    st.stop()

# Retrieve latest user profile data from database
username = st.session_state["user"]["username"]
users = load_json("database/users.json")
current_user = next((u for u in users if u["username"] == username), st.session_state["user"])

# Header Layout
col_logo, col_title = st.columns([1, 10])
with col_logo:
    st.image("assets/logo.png", width=60)
with col_title:
    st.markdown('<span class="gradient-text" style="font-size:2.2rem; margin:0; line-height:1;">User Profile & Analytics</span>', unsafe_allow_html=True)
    st.write("View credentials, task statistics, and productivity trends.")

st.markdown("<hr class='custom-hr'>", unsafe_allow_html=True)

# ----------------- Retrieve Data for Stats -----------------
active_tasks = get_user_tasks(username)
deleted_tasks = get_user_history(username)

completed_count = len([t for t in active_tasks if t["status"] == "Completed"])
pending_count = len([t for t in active_tasks if t["status"] == "Pending"])
deleted_count = len(deleted_tasks)
total_active = len(active_tasks)
total_created = total_active + deleted_count
restore_count = current_user.get("restore_count", 0)

# Calculate percentages based on active tasks
if total_active > 0:
    completion_pct = (completed_count / total_active) * 100
    pending_pct = (pending_count / total_active) * 100
else:
    completion_pct = 0.0
    pending_pct = 0.0

# ----------------- Page Layout Columns -----------------
col_profile, col_charts = st.columns([1, 2], gap="large")

# ----------------- Column 1: User Profile Card & Stats -----------------
with col_profile:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("### 👤 User Information")
    
    st.markdown(f"""
    **Full Name:** {current_user.get('full_name')}  
    **Username:** @{current_user.get('username')}  
    **Email Address:** {current_user.get('email')}  
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("### 📈 Workspace Statistics")
    
    # Progress bar for active task completion rate
    st.write(f"Active Task Completion Rate: **{completion_pct:.1f}%**")
    st.progress(completion_pct / 100.0)
    
    st.write(f"Active Task Pending Rate: **{pending_pct:.1f}%**")
    st.progress(pending_pct / 100.0)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Text Metrics
    st.write(f"📋 **Total Tasks Created:** {total_created}")
    st.write(f"⏳ **Active Pending Tasks:** {pending_count}")
    st.write(f"✅ **Active Completed Tasks:** {completed_count}")
    st.write(f"🗑️ **Archived Deleted Tasks:** {deleted_count}")
    st.write(f"⏪ **Restored Tasks Count:** {restore_count}")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------- Column 2: Productivity Trends Charts -----------------
with col_charts:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("### ⚡ Productivity Analytics")
    st.write("Visualize task completion trends over time.")
    
    # Calculations for Weekly Productivity (Last 7 Days)
    today = datetime.date.today()
    last_7_days = [today - datetime.timedelta(days=i) for i in range(6, -1, -1)]
    weekly_data = {day.strftime("%a %d/%m"): 0 for day in last_7_days}
    
    for t in active_tasks:
        if t.get("status") == "Completed" and t.get("completed_at"):
            try:
                comp_date = datetime.datetime.fromisoformat(t["completed_at"]).date()
                if comp_date in last_7_days:
                    weekly_data[comp_date.strftime("%a %d/%m")] += 1
            except Exception:
                pass
                
    df_weekly = pd.DataFrame(list(weekly_data.items()), columns=["Day", "Completed Count"])
    
    fig_weekly = px.line(
        df_weekly,
        x="Day",
        y="Completed Count",
        title="Weekly Productivity (Tasks Completed / Day)",
        markers=True
    )
    fig_weekly.update_traces(
        line_color="#2563EB", 
        line_width=3, 
        marker=dict(size=8, color="#7C3AED")
    )
    fig_weekly.update_layout(
        height=260,
        margin=dict(l=10, r=10, t=40, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=True, gridcolor="rgba(0,0,0,0.05)"),
        yaxis=dict(showgrid=True, gridcolor="rgba(0,0,0,0.05)", dtick=1),
        font=dict(color="#0F172A" if st.session_state["theme"] == "light" else "#F1F5F9")
    )
    st.plotly_chart(fig_weekly, use_container_width=True, config={"displayModeBar": False})

    # Calculations for Monthly Productivity (Last 30 Days)
    last_30_days = [today - datetime.timedelta(days=i) for i in range(29, -1, -1)]
    monthly_data = {day.strftime("%d %b"): 0 for day in last_30_days}
    
    for t in active_tasks:
        if t.get("status") == "Completed" and t.get("completed_at"):
            try:
                comp_date = datetime.datetime.fromisoformat(t["completed_at"]).date()
                if comp_date in last_30_days:
                    monthly_data[comp_date.strftime("%d %b")] += 1
            except Exception:
                pass
                
    df_monthly = pd.DataFrame(list(monthly_data.items()), columns=["Date", "Completed Count"])
    
    # We display 30 days as a bar chart (only dates with tasks, or filter to save horizontal clutter)
    # Filter only dates with completions OR just display every 5th label to save space
    fig_monthly = px.bar(
        df_monthly,
        x="Date",
        y="Completed Count",
        title="30-Day Productivity Breakdown (Completed Tasks / Day)",
        color_discrete_sequence=["#7C3AED"]
    )
    fig_monthly.update_layout(
        height=260,
        margin=dict(l=10, r=10, t=40, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, tickangle=-45),
        yaxis=dict(showgrid=True, gridcolor="rgba(0,0,0,0.05)", dtick=1),
        font=dict(color="#0F172A" if st.session_state["theme"] == "light" else "#F1F5F9")
    )
    st.plotly_chart(fig_monthly, use_container_width=True, config={"displayModeBar": False})
    
    st.markdown('</div>', unsafe_allow_html=True)
