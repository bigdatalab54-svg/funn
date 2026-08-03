"""
UI and Helper functions for SmartCampus AI application.
"""

import streamlit as st
import os
from datetime import datetime
from typing import List, Dict, Any, Tuple

def load_css():
    """Loads custom CSS stylesheet into Streamlit."""
    css_path = os.path.join("assets", "styles.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css = f.read()
            st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

def render_hero_banner(title: str, subtitle: str):
    """Renders a stylish gradient hero banner."""
    html = f"""
    <div class="hero-banner">
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def format_date(date_str: str) -> str:
    """Formats an ISO date string to a readable format."""
    try:
        dt = datetime.fromisoformat(date_str)
        return dt.strftime("%b %d, %Y")
    except Exception:
        return date_str

def get_category_badge_html(category: str) -> str:
    """Returns HTML snippet for category badge."""
    cat_lower = category.lower()
    return f'<span class="badge badge-{cat_lower}">{category}</span>'

def get_status_badge_html(status: str) -> str:
    """Returns HTML snippet for status badge."""
    status_lower = status.lower()
    return f'<span class="badge badge-{status_lower}">{status}</span>'

def paginate_list(items: List[Any], page: int, per_page: int = 5) -> Tuple[List[Any], int]:
    """
    Paginates a list of items.
    Returns (paginated_items, total_pages)
    """
    if not items:
        return [], 1
    total_pages = (len(items) + per_page - 1) // per_page
    page = max(1, min(page, total_pages))
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    return items[start_idx:end_idx], total_pages
