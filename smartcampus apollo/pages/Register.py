"""
Register Page for SmartCampus AI.
Provides user account registration with real-time validation and hashing.
"""

import streamlit as st
from services.auth import AuthService
from utils.session import SessionManager
from utils.helpers import load_css

DEPARTMENTS = [
    "Computer Science & AI",
    "Data Science & Analytics",
    "Electronics & Communication Eng.",
    "Electrical & Power Systems",
    "Mechanical Engineering",
    "Civil & Environmental Eng.",
    "Business Administration (MBA)",
    "Humanities & Basic Sciences"
]

YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year", "Postgraduate / Ph.D.", "Faculty / Staff"]

def show():
    """Renders the Registration UI view."""
    load_css()
    auth_service = AuthService()

    st.markdown(
        """
        <div style="max-width: 580px; margin: 20px auto; background: var(--bg-card); padding: 35px; border-radius: 20px; border: 1px solid var(--border-color); box-shadow: var(--card-shadow);">
            <div style="text-align: center; margin-bottom: 20px;">
                <h2 style="font-size: 1.8rem; font-weight: 800; color: var(--text-main); margin: 0;">🎓 Create SmartCampus Account</h2>
                <p style="color: var(--text-muted); font-size: 0.9rem;">Join over 1,500+ students and faculty members</p>
            </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 4, 1])
    with col2:
        with st.form("registration_form", clear_on_submit=False):
            full_name = st.text_input("Full Name", placeholder="e.g. Alex Mercer", key="reg_name")
            
            c_id, c_phone = st.columns(2)
            with c_id:
                student_id = st.text_input("Student / Staff ID", placeholder="e.g. STU202688", key="reg_sid")
            with c_phone:
                phone = st.text_input("Phone Number", placeholder="e.g. +19876543210", key="reg_phone")

            email = st.text_input("Campus Email Address", placeholder="e.g. alex@campus.edu", key="reg_email")

            c_dept, c_year = st.columns(2)
            with c_dept:
                department = st.selectbox("Department", DEPARTMENTS, key="reg_dept")
            with c_year:
                year = st.selectbox("Year / Role", YEARS, key="reg_year")

            c_p1, c_p2 = st.columns(2)
            with c_p1:
                password = st.text_input("Password", type="password", placeholder="Min 8 chars, 1 uppercase, 1 digit", key="reg_pwd1")
            with c_p2:
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Re-enter password", key="reg_pwd2")

            st.caption("🔒 Passwords are encrypted using high-security bcrypt before storage.")

            role = "Student"
            if year == "Faculty / Staff":
                role = "Faculty"

            submit = st.form_submit_button("Complete Registration 🎉", use_container_width=True, type="primary")

        if submit:
            registration_payload = {
                "full_name": full_name,
                "student_id": student_id,
                "email": email,
                "phone": phone,
                "department": department,
                "year": year,
                "role": role,
                "password": password,
                "confirm_password": confirm_password
            }

            success, message, created_user = auth_service.register(registration_payload)
            if success:
                st.success(message)
                # Auto-login after registration
                SessionManager.set_user(created_user)
                st.session_state.current_page = "Home"
                st.rerun()
            else:
                st.error(message)

        st.markdown("---")
        st.markdown("<div style='text-align: center; font-size: 0.9rem; color: var(--text-muted);'>Already have an account?</div>", unsafe_allow_html=True)
        if st.button("Back to Login", key="reg_to_login_btn", use_container_width=True):
            st.session_state.current_page = "Login"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    show()
