"""
Settings Page for SmartCampus AI.
Provides Profile Update, Password Change, Theme selection, and AI Provider API Key configuration.
"""

import streamlit as st
import os
from services.auth import AuthService
from services.ai_service import AIService
from utils.session import SessionManager
from components.navbar import render_navbar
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
    """Renders the Settings UI view."""
    load_css()
    render_navbar()

    auth_service = AuthService()
    ai_service = AIService()
    user = SessionManager.get_user()

    st.markdown("## ⚙️ **Account & System Settings**")
    st.caption("Manage your profile, update security credentials, customize theme, and configure AI Assistant API Keys.")

    tab_profile, tab_security, tab_ai, tab_pref = st.tabs([
        "👤 Profile Information", 
        "🔒 Security & Password", 
        "🤖 AI Key Manager", 
        "🎨 App Preferences"
    ])

    # Tab 1: Profile Information
    with tab_profile:
        st.markdown("### Profile Information")
        if user:
            with st.form("profile_update_form"):
                p_name = st.text_input("Full Name", value=user.get("full_name", ""))
                p_id = st.text_input("Student / Staff ID", value=user.get("student_id", ""), disabled=True)
                p_email = st.text_input("Email Address", value=user.get("email", ""), disabled=True)
                
                c1, c2 = st.columns(2)
                with c1:
                    p_phone = st.text_input("Phone Number", value=user.get("phone", ""))
                with c2:
                    current_dept = user.get("department", DEPARTMENTS[0])
                    dept_idx = DEPARTMENTS.index(current_dept) if current_dept in DEPARTMENTS else 0
                    p_dept = st.selectbox("Department", DEPARTMENTS, index=dept_idx)

                p_submit = st.form_submit_button("Update Profile Details", type="primary")

            if p_submit:
                success, msg = auth_service.update_profile(user["id"], {
                    "full_name": p_name,
                    "phone": p_phone,
                    "department": p_dept
                })
                if success:
                    st.success(msg)
                    user["full_name"] = p_name
                    user["phone"] = p_phone
                    user["department"] = p_dept
                    SessionManager.set_user(user)
                    st.rerun()
                else:
                    st.error(msg)
        else:
            st.warning("Please log in to manage your profile.")

    # Tab 2: Security & Password
    with tab_security:
        st.markdown("### Change Password")
        if user:
            with st.form("change_password_form", clear_on_submit=True):
                old_pwd = st.text_input("Current Password", type="password", placeholder="Enter current password")
                new_pwd = st.text_input("New Password", type="password", placeholder="Min 8 chars, 1 uppercase, 1 digit")
                confirm_pwd = st.text_input("Confirm New Password", type="password", placeholder="Re-enter new password")
                
                pwd_submit = st.form_submit_button("Update Password 🔑", type="primary")

            if pwd_submit:
                success, msg = auth_service.change_password(user["id"], old_pwd, new_pwd, confirm_pwd)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)
        else:
            st.warning("Please log in to change your password.")

    # Tab 3: AI Assistant Configuration
    with tab_ai:
        st.markdown("### 🤖 Multi-Provider AI Assistant Configuration")
        st.info("SmartCampus AI supports **OpenAI (GPT-4o/3.5)**, **Google Gemini**, and **Groq (Llama 3)**. Enter your API key below for active generative responses.")

        current_keys = st.session_state.get("api_keys", {"openai": "", "gemini": "", "groq": ""})

        with st.form("ai_keys_form"):
            openai_k = st.text_input(
                "OpenAI API Key", 
                value=current_keys.get("openai", os.environ.get("OPENAI_API_KEY", "")),
                type="password",
                placeholder="sk-..."
            )
            gemini_k = st.text_input(
                "Google Gemini API Key", 
                value=current_keys.get("gemini", os.environ.get("GEMINI_API_KEY", "")),
                type="password",
                placeholder="AIzaSy..."
            )
            groq_k = st.text_input(
                "Groq API Key", 
                value=current_keys.get("groq", os.environ.get("GROQ_API_KEY", "")),
                type="password",
                placeholder="gsk_..."
            )

            preferred_provider = st.selectbox(
                "Default AI Provider", 
                ["OpenAI", "Gemini", "Groq"],
                index=0
            )

            ai_submit = st.form_submit_button("Save AI API Keys 💾", type="primary")

        if ai_submit:
            st.session_state.api_keys = {
                "openai": openai_k.strip(),
                "gemini": gemini_k.strip(),
                "groq": groq_k.strip(),
                "provider": preferred_provider.lower()
            }
            st.success("AI Configuration saved to session securely!")

        st.markdown("#### 🧪 Test AI Connection")
        if st.button("Run AI Connectivity Test"):
            test_keys = st.session_state.get("api_keys", {})
            provider = test_keys.get("provider", "openai")
            with st.spinner(f"Testing connectivity to {provider.capitalize()} API..."):
                reply = ai_service.generate_response("Hello SmartCampus AI, test connectivity.", provider=provider, user_keys=test_keys)
                st.write("**Response:**")
                st.info(reply)

    # Tab 4: App Preferences
    with tab_pref:
        st.markdown("### Application Theme & Notifications")
        
        current_theme = SessionManager.get_theme()
        st.write(f"Current Active Theme: **{current_theme.capitalize()} Mode**")

        c_theme1, c_theme2 = st.columns(2)
        with c_theme1:
            if st.button("☀️ Set Light Theme", use_container_width=True):
                SessionManager.set_theme("light")
                st.rerun()
        with c_theme2:
            if st.button("🌙 Set Dark Theme", use_container_width=True):
                SessionManager.set_theme("dark")
                st.rerun()

        st.divider()
        st.markdown("#### Notification Settings")
        st.checkbox("Enable Email Notifications for New Notices", value=True)
        st.checkbox("Enable SMS Alerts for Urgent Exam & Placement Updates", value=True)
        st.checkbox("Show Sound Effect on AI Responses", value=False)

if __name__ == "__main__":
    show()
