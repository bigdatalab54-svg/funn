"""
Login Page for SmartCampus AI.
Handles user authentication, password visibility, remember me, and registration redirect.
"""

import streamlit as st
from services.auth import AuthService
from utils.session import SessionManager
from utils.helpers import render_hero_banner, load_css

def show():
    """Renders the Login UI view."""
    load_css()
    auth_service = AuthService()

    st.markdown(
        """
        <div style="max-width: 460px; margin: 30px auto; background: var(--bg-card); padding: 35px; border-radius: 20px; border: 1px solid var(--border-color); box-shadow: var(--card-shadow);">
            <div style="text-align: center; margin-bottom: 25px;">
                <h1 style="font-size: 2rem; font-weight: 800; color: var(--text-main); margin-bottom: 5px;">🎓 SmartCampus AI</h1>
                <p style="color: var(--text-muted); font-size: 0.95rem;">Sign in to access your campus portal</p>
            </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        with st.form("login_form", clear_on_submit=False):
            identifier = st.text_input(
                "Student ID or Email Address", 
                placeholder="e.g. STU202601 or student@campus.edu",
                key="login_identifier"
            )
            
            show_pwd = st.checkbox("Show Password", key="chk_show_pwd")
            pwd_type = "default" if show_pwd else "password"
            
            password = st.text_input(
                "Password", 
                type=pwd_type, 
                placeholder="Enter your password",
                key="login_password"
            )
            
            col_rem, col_forgot = st.columns(2)
            with col_rem:
                remember = st.checkbox("Remember Me", value=True, key="login_remember")
            with col_forgot:
                st.markdown("<div style='text-align: right; margin-top: 5px;'><a href='#' style='font-size: 0.82rem; color: #4f46e5; text-decoration: none;'>Forgot Password?</a></div>", unsafe_allow_html=True)
            
            submit = st.form_submit_button("Sign In 🚀", use_container_width=True, type="primary")

        if submit:
            success, message, user = auth_service.login(identifier, password)
            if success:
                st.success(message)
                SessionManager.set_user(user, remember=remember)
                st.session_state.current_page = "Home"
                st.rerun()
            else:
                if "don't have an account" in message:
                    st.error(message)
                    st.info("Click below to create your student account in less than 2 minutes:")
                    if st.button("Create New Account ✨", key="login_to_reg_btn", use_container_width=True):
                        st.session_state.current_page = "Register"
                        st.rerun()
                else:
                    st.error(message)

        st.markdown("---")
        st.markdown("<div style='text-align: center; font-size: 0.9rem; color: var(--text-muted);'>Don't have an account yet?</div>", unsafe_allow_html=True)
        if st.button("Register as New Student / Staff", key="nav_register_link", use_container_width=True):
            st.session_state.current_page = "Register"
            st.rerun()

        # Demo Credentials Hint
        with st.expander("🔑 Quick Demo Credentials (Click to view)"):
            st.markdown("""
            **Admin Account:**
            - **ID / Email**: `ADM001` or `admin@campus.edu`
            - **Password**: `Admin@123`

            **Student Account:**
            - **ID / Email**: `STU202601` or `alex@campus.edu`
            - **Password**: `Student@123`
            """)

    st.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    show()
