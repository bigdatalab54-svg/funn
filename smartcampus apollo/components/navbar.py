"""
Top Navbar Component for SmartCampus AI.
Provides greeting, real-time date/time, and system notifications indicator.
"""

import streamlit as st
from datetime import datetime
from utils.session import SessionManager

def render_navbar():
    """Renders top header navbar layout."""
    user = SessionManager.get_user()
    user_name = user.get("full_name", "Student") if user else "Guest User"
    
    current_time_str = datetime.now().strftime("%A, %B %d, %Y")

    st.markdown(
        f"""
        <div style="display: flex; justify-content: space-between; align-items: center; background: var(--bg-card); padding: 16px 24px; border-radius: 14px; border: 1px solid var(--border-color); margin-bottom: 25px; box-shadow: var(--card-shadow);">
            <div>
                <div style="font-size: 1.25rem; font-weight: 800; color: var(--text-main);">
                    Welcome back, <span style="color: #4f46e5;">{user_name}</span> 👋
                </div>
                <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 2px;">
                    {current_time_str} | SmartCampus AI System Online
                </div>
            </div>
            <div style="display: flex; gap: 15px; align-items: center;">
                <span style="background: rgba(16,185,129,0.1); color: #10b981; border: 1px solid rgba(16,185,129,0.3); padding: 6px 14px; border-radius: 20px; font-size: 0.8rem; font-weight: 700;">
                    🟢 Live System
                </span>
                <span style="background: rgba(79,70,229,0.1); color: #4f46e5; border: 1px solid rgba(79,70,229,0.3); padding: 6px 14px; border-radius: 20px; font-size: 0.8rem; font-weight: 700;">
                    🔔 3 Alerts
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
