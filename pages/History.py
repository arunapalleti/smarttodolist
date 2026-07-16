import streamlit as st
import datetime
from utils.history_manager import get_user_history, restore_task, permanent_delete_task

# Redirect unauthorized access
if not st.session_state.get("logged_in"):
    st.warning("Please login first to view task history.")
    st.switch_page("pages/Login.py")
    st.stop()

username = st.session_state["user"]["username"]

# Header Layout
col_logo, col_title = st.columns([1, 10])
with col_logo:
    st.image("assets/logo.png", width=60)
with col_title:
    st.markdown('<span class="gradient-text" style="font-size:2.2rem; margin:0; line-height:1;">History & Archive</span>', unsafe_allow_html=True)
    st.write("Recycle Bin | Restore tasks or permanently delete them from the workspace.")

st.markdown("<hr class='custom-hr'>", unsafe_allow_html=True)

# Retrieve History List
history_tasks = get_user_history(username)

# Search Bin Box
st.markdown('<div class="custom-card">', unsafe_allow_html=True)
st.markdown("### 🔍 Search Recycle Bin")
search_query = st.text_input("Filter deleted tasks by title, category, or priority...", placeholder="Search...")
st.markdown('</div>', unsafe_allow_html=True)

# Apply Search Filter
if search_query:
    q = search_query.lower().strip()
    history_tasks = [
        t for t in history_tasks
        if q in t["title"].lower() 
        or q in t["category"].lower() 
        or q in t["priority"].lower()
    ]

# Render Archive List
if not history_tasks:
    st.info("🗑️ Your Recycle Bin is currently empty.")
else:
    for t in history_tasks:
        task_id = t["id"]
        
        # Display the task card
        with st.container():
            col_text, col_actions = st.columns([5, 2])
            
            with col_text:
                priority_val = t["priority"]
                badge_class = f"badge-{priority_val.lower()}"
                
                # Format Dates
                del_date_parsed = datetime.datetime.fromisoformat(t["deleted_at"]).strftime("%Y-%m-%d %H:%M:%S")
                
                st.markdown(f"""
                <h4 style="margin:0; font-weight:600; color:var(--text-muted); text-decoration: line-through;">{t['title']}</h4>
                <div style="margin: 6px 0;">
                    <span class="badge {badge_class}">{priority_val}</span>
                    <span class="badge badge-category">{t['category']}</span>
                    <span class="badge" style="background-color:#FEE2E2; color:#B91C1C;">🗑️ Deleted: {del_date_parsed}</span>
                    <span class="badge" style="background-color:#E2E8F0; color:#475569;">📅 Due Date: {t['due_date']}</span>
                </div>
                <p style="color:var(--text-muted); margin:0; font-size:0.95rem;">{t['description']}</p>
                """, unsafe_allow_html=True)
                
            with col_actions:
                st.write("#") # spacer
                
                # Inline Confirmation Check
                confirm_active = st.session_state.get("confirm_delete_id") == task_id
                
                if not confirm_active:
                    col_b1, col_b2 = st.columns(2)
                    with col_b1:
                        if st.button("⏪ Restore", key=f"rst_{task_id}", help="Restore to Dashboard", use_container_width=True):
                            success, msg = restore_task(username, task_id)
                            if success:
                                st.success(msg)
                                st.rerun()
                            else:
                                st.error(msg)
                    with col_b2:
                        if st.button("💥 Purge", key=f"prg_{task_id}", help="Permanently Delete", use_container_width=True):
                            st.session_state["confirm_delete_id"] = task_id
                            st.rerun()
                else:
                    # Render warning and confirm/cancel buttons inside the action block
                    st.markdown("<p style='color:#EF4444; font-weight:600; margin:0; font-size:0.85rem;'>⚠️ Confirm permanent deletion?</p>", unsafe_allow_html=True)
                    col_c1, col_c2 = st.columns(2)
                    with col_c1:
                        if st.button("Yes", key=f"yes_del_{task_id}", use_container_width=True):
                            success, msg = permanent_delete_task(username, task_id)
                            if success:
                                st.success(msg)
                                del st.session_state["confirm_delete_id"]
                                st.rerun()
                            else:
                                st.error(msg)
                    with col_c2:
                        if st.button("No", key=f"no_del_{task_id}", use_container_width=True):
                            del st.session_state["confirm_delete_id"]
                            st.rerun()
            
            st.markdown("<hr style='margin:12px 0; border:none; border-top:1px solid var(--border-color);'>", unsafe_allow_html=True)
