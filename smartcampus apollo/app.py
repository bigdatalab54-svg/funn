"""
SmartCampus AI - Main Application Entry Point
Production-ready campus management platform and AI assistant built with Streamlit & Python 3.12.
"""

import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration MUST be the very first Streamlit call
st.set_page_config(
    page_title="SmartCampus AI - Next-Gen Campus OS",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.session import SessionManager
from utils.helpers import load_css
from components.sidebar import render_sidebar
from components.footer import render_footer

# Page View Imports
from pages import Login, Register, Home, Dashboard, NoticeBoard, Placements, Workshops, Settings

def main():
    """Main routing controller for SmartCampus AI application."""
    # Load design system CSS
    load_css()

    # Initialize Session State
    SessionManager.initialize()

    # Determine current page route
    current_page = st.session_state.get("current_page", "Login")

    # Access control enforcement
    is_authenticated = SessionManager.is_logged_in()

    if not is_authenticated:
        # Unauthenticated users can only view Login or Register
        if current_page not in ["Login", "Register"]:
            current_page = "Login"
            st.session_state.current_page = "Login"

        if current_page == "Register":
            Register.show()
        else:
            Login.show()
    else:
        # Authenticated users get full sidebar navigation and page routing
        render_sidebar()

        if current_page == "Home":
            Home.show()
        elif current_page == "Dashboard":
            Dashboard.show()
        elif current_page == "NoticeBoard":
            NoticeBoard.show()
        elif current_page == "Placements":
            Placements.show()
        elif current_page == "Workshops":
            Workshops.show()
        elif current_page == "Settings":
            Settings.show()
        elif current_page == "Login":
            # If user logged in and navigates to Login, redirect to Home
            st.session_state.current_page = "Home"
            st.rerun()
        elif current_page == "Register":
            # If user logged in and navigates to Register, redirect to Home
            st.session_state.current_page = "Home"
            st.rerun()
        else:
            Home.show()

    # Render global footer
    render_footer()

if __name__ == "__main__":
    main()
