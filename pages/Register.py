import streamlit as st
from utils.auth import register_user

st.markdown('<div class="gradient-text">TaskFlow Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-text">Join us and start managing tasks efficiently</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 2], gap="large")

with col1:
    st.write("#")
    st.image("assets/logo.png", use_container_width=True)

with col2:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("## 📝 Create a New Account")
    st.write("Fill in the fields below to register.")
    
    full_name = st.text_input("Full Name", placeholder="e.g., Jane Doe")
    username = st.text_input("Username", placeholder="e.g., janedoe")
    email = st.text_input("Email Address", placeholder="e.g., jane@example.com")
    
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        password = st.text_input("Password", type="password", placeholder="Min 8 characters")
    with col_p2:
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat password")
        
    if st.button("Register Account", use_container_width=True):
        success, message = register_user(full_name, username, email, password, confirm_password)
        if success:
            st.success(message)
            st.switch_page("pages/Login.py")
        else:
            st.error(message)
            
    st.markdown("<hr class='custom-hr'>", unsafe_allow_html=True)
    st.write("Already have an account?")
    if st.button("Sign In instead", key="btn_go_to_login", use_container_width=True):
        st.switch_page("pages/Login.py")
        
    st.markdown('</div>', unsafe_allow_html=True)
