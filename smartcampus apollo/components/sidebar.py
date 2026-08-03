"""
Sidebar Navigation Component for SmartCampus AI.
Provides page routing, user profile badge, theme toggle, and logout functionality.
"""

import streamlit as st
import os
from PIL import Image
from utils.session import SessionManager

def render_sidebar():
    """Renders the modern left sidebar navigation."""
    with st.sidebar:
        # App Branding Logo
        logo_path = os.path.join("assets", "logo.png")
        if os.path.exists(logo_path):
            try:
                logo_img = Image.open(logo_path)
                st.image(logo_img, width=80)
            except Exception:
                pass

        st.markdown("### 🎓 **SmartCampus AI**")
        st.caption("Next-Gen Campus OS v2.4")
        st.divider()

        # User Profile Header
        user = SessionManager.get_user()
        if user:
            role = user.get("role", "Student")
            role_color = "#10b981" if role == "Admin" else ("#8b5cf6" if role == "Faculty" else "#4f46e5")
            
            st.markdown(
                f"""
                <div style="background: rgba(79,70,229,0.08); border-radius: 12px; padding: 12px; margin-bottom: 15px; border: 1px solid rgba(79,70,229,0.2);">
                    <div style="font-weight: 700; font-size: 1.05rem;">👤 {user.get('full_name', 'Campus User')}</div>
                    <div style="font-size: 0.82rem; color: #64748b; margin-top: 2px;">{user.get('student_id', 'ID: N/A')} | {user.get('department', 'General')}</div>
                    <div style="margin-top: 8px;">
                        <span style="background: {role_color}; color: white; padding: 2px 8px; border-radius: 12px; font-size: 0.72rem; font-weight: 700; text-transform: uppercase;">
                            {role}
                        </span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.warning("🔒 Not Logged In")

        # Navigation Options
        st.markdown("##### 📌 **Navigation**")

        pages = [
            ("Home", "🏠 Home Landing"),
            ("Dashboard", "📊 Analytics Dashboard"),
            ("NoticeBoard", "📢 Notice Board"),
            ("Placements", "💼 Placement Hub"),
            ("Workshops", "🎓 Workshop Hub"),
            ("Settings", "⚙️ Account & AI Keys")
        ]

        current_page = st.session_state.get("current_page", "Home")

        for page_id, page_label in pages:
            is_active = (current_page == page_id)
            btn_type = "primary" if is_active else "secondary"
            if st.button(page_label, key=f"nav_btn_{page_id}", use_container_width=True, type=btn_type):
                st.session_state.current_page = page_id
                st.rerun()

        st.divider()

        # Theme Toggle
        active_theme = SessionManager.get_theme()
        theme_icon = "🌙 Dark Mode" if active_theme == "light" else "☀️ Light Mode"
        if st.button(theme_icon, key="theme_toggle_btn", use_container_width=True):
            new_theme = "dark" if active_theme == "light" else "light"
            SessionManager.set_theme(new_theme)
            st.rerun()

        # Logout Confirmation Dialog
        st.divider()
        if SessionManager.is_logged_in():
            if st.button("🚪 Logout", key="sidebar_logout_btn", use_container_width=True, type="secondary"):
                st.session_state.show_logout_confirm = True

            if st.session_state.get("show_logout_confirm", False):
                st.warning("Are you sure you want to log out?")
                col_yes, col_no = st.columns(2)
                with col_yes:
                    if st.button("Yes, Logout", key="confirm_logout_yes", use_container_width=True, type="primary"):
                        st.session_state.show_logout_confirm = False
                        SessionManager.logout()
                        st.success("Logged out successfully.")
                        st.rerun()
                with col_no:
                    if st.button("Cancel", key="confirm_logout_no", use_container_width=True):
                        st.session_state.show_logout_confirm = False
                        st.rerun()
