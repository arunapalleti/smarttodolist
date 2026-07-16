import streamlit as st
from utils.auth import login_user

st.markdown('<div class="gradient-text">TaskFlow Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-text">Access your personal, smart workspace</div>', unsafe_allow_html=True)

# Layout: Split page to showcase application logo alongside form
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    st.write("#") # spacer
    st.image("assets/logo.png", use_container_width=True)

with col2:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("## 🔑 Account Sign In")
    st.write("Enter your credentials to manage your tasks.")
    
    username_or_email = st.text_input("Username or Email Address", placeholder="Enter your username or email")
    password = st.text_input("Password", type="password", placeholder="Enter your password")
    remember_me = st.checkbox("Remember Login", value=True)
    
    if st.button("Log In", use_container_width=True):
        success, message, user = login_user(username_or_email, password)
        if success:
            st.session_state["logged_in"] = True
            st.session_state["user"] = user
            st.success(message)
            st.rerun()
        else:
            st.error(message)
            
    st.markdown("<hr class='custom-hr'>", unsafe_allow_html=True)
    st.write("New to TaskFlow Pro?")
    if st.button("Create an account", key="btn_go_to_register", use_container_width=True):
        st.switch_page("pages/Register.py")
        
    st.markdown('</div>', unsafe_allow_html=True)
