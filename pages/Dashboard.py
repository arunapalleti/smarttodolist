import streamlit as st
import datetime
import pandas as pd
import plotly.express as px
from utils.task_manager import (
    get_user_tasks, add_task, update_task, complete_task, soft_delete_task
)
from utils.history_manager import get_user_history
from utils.styles import render_metric_card

# Redirect unauthorized access
if not st.session_state.get("logged_in"):
    st.warning("Please login first to view the dashboard.")
    st.switch_page("pages/Login.py")
    st.stop()

username = st.session_state["user"]["username"]
full_name = st.session_state["user"]["full_name"]

# ----------------- Dashboard Top Header -----------------
col_logo, col_title, col_logout = st.columns([1, 8, 2])
with col_logo:
    st.image("assets/logo.png", width=65)
with col_title:
    st.markdown(f'<span class="gradient-text" style="font-size:2.2rem; margin:0; line-height:1;">TaskFlow Pro Dashboard</span>', unsafe_allow_html=True)
    st.write(f"Welcome back, **{full_name}** | 📅 {datetime.date.today().strftime('%A, %B %d, %Y')}")
with col_logout:
    st.write("") # vertical spacing
    if st.button("🚪 Logout", key="dashboard_logout_btn", use_container_width=True):
        st.session_state["logged_in"] = False
        st.session_state["user"] = None
        st.success("Logged out successfully!")
        st.rerun()

st.markdown("<hr class='custom-hr'>", unsafe_allow_html=True)

# ----------------- Retrieve Data for Metrics -----------------
active_tasks = get_user_tasks(username)
deleted_tasks = get_user_history(username)

pending_count = len([t for t in active_tasks if t["status"] == "Pending"])
completed_count = len([t for t in active_tasks if t["status"] == "Completed"])
deleted_count = len(deleted_tasks)
total_count = len(active_tasks) + deleted_count

# Render metrics row
col_m1, col_m2, col_m3, col_m4 = st.columns(4)
with col_m1:
    render_metric_card("Total Created", str(total_count), "📋")
with col_m2:
    render_metric_card("Pending Work", str(pending_count), "⏳")
with col_m3:
    render_metric_card("Completed Tasks", str(completed_count), "✅")
with col_m4:
    render_metric_card("Deleted Tasks", str(deleted_count), "🗑️")

st.write("#") # spacing

# ----------------- Main Layout Columns -----------------
col_control, col_list = st.columns([1, 2], gap="large")

# ----------------- Column 1: Forms & Visualization -----------------
with col_control:
    edit_id = st.session_state.get("edit_task_id")
    
    if edit_id:
        # Render Edit Form if a task is selected for editing
        edit_task = next((t for t in active_tasks if t["id"] == edit_id), None)
        if edit_task:
            st.markdown('<div class="custom-card" style="border: 2px solid var(--accent-color);">', unsafe_allow_html=True)
            st.markdown("### ✏️ Edit Task Details")
            
            edit_title = st.text_input("Task Title", value=edit_task["title"])
            edit_desc = st.text_area("Description", value=edit_task["description"])
            
            col_ec1, col_ec2 = st.columns(2)
            with col_ec1:
                edit_cat = st.text_input("Category", value=edit_task["category"])
            with col_ec2:
                edit_priority = st.selectbox(
                    "Priority", 
                    ["Low", "Medium", "High"], 
                    index=["Low", "Medium", "High"].index(edit_task["priority"])
                )
                
            edit_due_val = datetime.date.fromisoformat(edit_task["due_date"])
            edit_due = st.date_input("Due Date", edit_due_val)
            edit_status = st.selectbox(
                "Status", 
                ["Pending", "Completed"], 
                index=["Pending", "Completed"].index(edit_task["status"])
            )
            
            col_eb1, col_eb2 = st.columns(2)
            with col_eb1:
                if st.button("Save Changes", key="save_edit_btn", use_container_width=True):
                    success, msg = update_task(
                        username, edit_id, edit_title, edit_desc, edit_cat, edit_priority, edit_due, edit_status
                    )
                    if success:
                        st.success(msg)
                        del st.session_state["edit_task_id"]
                        st.rerun()
                    else:
                        st.error(msg)
            with col_eb2:
                if st.button("Cancel", key="cancel_edit_btn", use_container_width=True):
                    del st.session_state["edit_task_id"]
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            del st.session_state["edit_task_id"]
            st.rerun()
    else:
        # Render Quick Add Form
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.markdown("### ➕ Quick Add Task")
        
        new_title = st.text_input("Task Title", placeholder="e.g., Prepare Project Pitch")
        new_desc = st.text_area("Description", placeholder="e.g., Prepare presentation slides and talking points")
        
        col_nc1, col_nc2 = st.columns(2)
        with col_nc1:
            new_cat = st.text_input("Category", placeholder="e.g., Work")
        with col_nc2:
            new_priority = st.selectbox("Priority", ["Low", "Medium", "High"], index=0)
            
        new_due = st.date_input("Due Date", datetime.date.today())
        
        if st.button("Add Task", key="add_task_btn", use_container_width=True):
            success, msg = add_task(
                username, new_title, new_desc, new_cat, new_priority, new_due
            )
            if success:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)
        st.markdown('</div>', unsafe_allow_html=True)

    # ----------------- Visual Charts -----------------
    if len(active_tasks) > 0:
        df_chart = pd.DataFrame(active_tasks)
        
        # Pie Chart: Status Breakdown
        status_counts = df_chart["status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Count"]
        color_map_status = {"Pending": "#8B5CF6", "Completed": "#2563EB"} # Accent & Primary
        
        fig_pie = px.pie(
            status_counts,
            names="Status",
            values="Count",
            color="Status",
            color_discrete_map=color_map_status,
            title="Tasks by Status",
            hole=0.4
        )
        fig_pie.update_layout(
            margin=dict(l=10, r=10, t=40, b=10),
            height=240,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#0F172A" if st.session_state["theme"] == "light" else "#F1F5F9")
        )
        st.plotly_chart(fig_pie, use_container_width=True, config={"displayModeBar": False})

        # Bar Chart: Priority Breakdown
        priority_order = ["Low", "Medium", "High"]
        priority_counts = df_chart["priority"].value_counts().reindex(priority_order, fill_value=0).reset_index()
        priority_counts.columns = ["Priority", "Count"]
        color_map_priority = {"Low": "#10B981", "Medium": "#F59E0B", "High": "#EF4444"}
        
        fig_bar = px.bar(
            priority_counts,
            x="Priority",
            y="Count",
            color="Priority",
            color_discrete_map=color_map_priority,
            title="Tasks by Priority",
        )
        fig_bar.update_layout(
            margin=dict(l=10, r=10, t=40, b=10),
            height=240,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
            font=dict(color="#0F172A" if st.session_state["theme"] == "light" else "#F1F5F9")
        )
        st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})
    else:
        st.info("💡 Complete or add tasks to view productivity analytics charts.")

# ----------------- Column 2: Search, Filters, and Task List -----------------
with col_list:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("### 📋 My Workspace Tasks")
    
    # Search Box
    search_query = st.text_input("🔍 Search tasks by title, category, or priority...", placeholder="Search tasks...")
    
    # Sorting Controls
    col_sort_by, col_sort_order = st.columns([2, 1])
    with col_sort_by:
        sort_field = st.selectbox(
            "Sort by attribute:",
            ["Due Date", "Priority", "Creation Date", "Status"]
        )
    with col_sort_order:
        sort_order = st.selectbox("Order:", ["Ascending", "Descending"])
        
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Filter Tabs
    tab_all, tab_pending, tab_completed, tab_today, tab_high, tab_overdue = st.tabs([
        "📂 All", "⏳ Pending", "✅ Completed", "📅 Today", "🔥 High", "🚨 Overdue"
    ])
    
    tabs_mapping = {
        "All": tab_all,
        "Pending": tab_pending,
        "Completed": tab_completed,
        "Today": tab_today,
        "High": tab_high,
        "Overdue": tab_overdue
    }

    # Sorting Logic helper
    def get_sorted_tasks(tasks_to_sort):
        priority_weights = {"Low": 1, "Medium": 2, "High": 3}
        is_asc = sort_order == "Ascending"
        
        def key_func(t):
            if sort_field == "Due Date":
                return t.get("due_date", "")
            elif sort_field == "Priority":
                return priority_weights.get(t.get("priority", "Low"), 1)
            elif sort_field == "Creation Date":
                return t.get("created_at", "")
            elif sort_field == "Status":
                return t.get("status", "")
            return ""
            
        return sorted(tasks_to_sort, key=key_func, reverse=not is_asc)

    # Process search query filtering first
    filtered_tasks = active_tasks
    if search_query:
        sq = search_query.lower().strip()
        filtered_tasks = [
            t for t in filtered_tasks
            if sq in t["title"].lower() 
            or sq in t["category"].lower() 
            or sq in t["priority"].lower()
        ]

    # Display Task renderer for tabs
    today_str = datetime.date.today().isoformat()
    
    for tab_name, tab_obj in tabs_mapping.items():
        with tab_obj:
            # Filter depending on tab criteria
            if tab_name == "All":
                display_tasks = filtered_tasks
            elif tab_name == "Pending":
                display_tasks = [t for t in filtered_tasks if t["status"] == "Pending"]
            elif tab_name == "Completed":
                display_tasks = [t for t in filtered_tasks if t["status"] == "Completed"]
            elif tab_name == "Today":
                display_tasks = [t for t in filtered_tasks if t["due_date"] == today_str]
            elif tab_name == "High":
                display_tasks = [t for t in filtered_tasks if t["priority"] == "High"]
            elif tab_name == "Overdue":
                display_tasks = [
                    t for t in filtered_tasks 
                    if t["status"] == "Pending" and t["due_date"] < today_str
                ]

            # Sort the tasks
            display_tasks = get_sorted_tasks(display_tasks)

            if not display_tasks:
                st.write("No tasks found matching this criteria.")
            else:
                for t in display_tasks:
                    with st.container():
                        col_card_text, col_card_actions = st.columns([5, 2])
                        
                        with col_card_text:
                            # Select class based on priority
                            p_level = t["priority"]
                            badge_class = f"badge-{p_level.lower()}"
                            
                            # Render title with strikethrough if completed
                            title_display = f"<s>{t['title']}</s>" if t["status"] == "Completed" else t["title"]
                            
                            st.markdown(f"""
                            <h4 style="margin: 0; font-weight:600;">{title_display}</h4>
                            <div style="margin: 6px 0;">
                                <span class="badge {badge_class}">{p_level}</span>
                                <span class="badge badge-category">{t['category']}</span>
                                <span class="badge" style="background-color:#E2E8F0; color:#475569;">📅 Due: {t['due_date']}</span>
                            </div>
                            <p style="color:var(--text-muted); margin: 0; font-size: 0.95rem;">{t['description']}</p>
                            """, unsafe_allow_html=True)
                            
                        with col_card_actions:
                            st.write("#") # align button spacing
                            col_a1, col_a2, col_a3 = st.columns(3)
                            
                            with col_a1:
                                if t["status"] == "Pending":
                                    if st.button("✓", key=f"chk_{t['id']}", help="Mark Complete"):
                                        success, msg = complete_task(username, t["id"])
                                        if success:
                                            st.success(msg)
                                            st.rerun()
                                        else:
                                            st.error(msg)
                                else:
                                    st.markdown("<span style='font-size:1.5rem; color:#10B981;'>✓</span>", unsafe_allow_html=True)
                                    
                            with col_a2:
                                if st.button("✏️", key=f"edt_{t['id']}", help="Edit Task"):
                                    st.session_state["edit_task_id"] = t["id"]
                                    st.rerun()
                                    
                            with col_a3:
                                if st.button("🗑️", key=f"del_{t['id']}", help="Move to Recycle Bin"):
                                    success, msg = soft_delete_task(username, t["id"])
                                    if success:
                                        st.success(msg)
                                        # Clear active edit context if we deleted it
                                        if st.session_state.get("edit_task_id") == t["id"]:
                                            del st.session_state["edit_task_id"]
                                        st.rerun()
                                    else:
                                        st.error(msg)
                        
                        st.markdown("<hr style='margin: 12px 0; border: none; border-top: 1px solid var(--border-color);'>", unsafe_allow_html=True)
