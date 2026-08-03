"""
Session Management module for SmartCampus AI.
Encapsulates Streamlit session state handling and authentication state.
"""

import streamlit as st
from typing import Dict, Any, Optional

class SessionManager:
    """Manages Streamlit session state variables safely."""

    @staticmethod
    def initialize():
        """Ensures all session state variables are initialized."""
        if "is_logged_in" not in st.session_state:
            st.session_state.is_logged_in = False
        
        if "user" not in st.session_state:
            st.session_state.user = None
            
        if "theme" not in st.session_state:
            st.session_state.theme = "light"
            
        if "api_keys" not in st.session_state:
            st.session_state.api_keys = {
                "openai": "",
                "gemini": "",
                "groq": ""
            }
            
        if "current_page" not in st.session_state:
            st.session_state.current_page = "Home"

        if "remember_me" not in st.session_state:
            st.session_state.remember_me = False

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

    @staticmethod
    def set_user(user_data: Dict[str, Any], remember: bool = False):
        """Sets authenticated user session."""
        st.session_state.is_logged_in = True
        # Do not keep raw password in session state
        safe_user = {k: v for k, v in user_data.items() if k != "password"}
        st.session_state.user = safe_user
        st.session_state.remember_me = remember

    @staticmethod
    def get_user() -> Optional[Dict[str, Any]]:
        """Returns the logged-in user info dictionary or None."""
        return st.session_state.get("user", None)

    @staticmethod
    def get_user_role() -> str:
        """Returns the current user role (Student, Faculty, Admin, or Guest)."""
        user = SessionManager.get_user()
        if user:
            return user.get("role", "Student")
        return "Guest"

    @staticmethod
    def is_logged_in() -> bool:
        """Returns True if user is logged in."""
        return st.session_state.get("is_logged_in", False)

    @staticmethod
    def logout():
        """Clears user session data on logout."""
        st.session_state.is_logged_in = False
        st.session_state.user = None
        st.session_state.remember_me = False
        st.session_state.chat_history = []
        st.session_state.current_page = "Login"

    @staticmethod
    def get_theme() -> str:
        """Gets active UI theme ('light' or 'dark')."""
        return st.session_state.get("theme", "light")

    @staticmethod
    def set_theme(theme_name: str):
        """Sets active UI theme."""
        if theme_name in ["light", "dark"]:
            st.session_state.theme = theme_name
