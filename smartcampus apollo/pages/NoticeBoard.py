"""
Notice Board Page for SmartCampus AI.
Provides notice viewing, multi-field search, category filtering, sorting, pagination, and CRUD actions.
"""

import streamlit as st
from services.notice_service import NoticeService
from utils.session import SessionManager
from components.navbar import render_navbar
from components.cards import render_notice_card
from utils.helpers import load_css, paginate_list

CATEGORIES = ["All", "Academic", "Exam", "Holiday", "Events", "Important"]

def show():
    """Renders the Notice Board UI view."""
    load_css()
    render_navbar()

    notice_service = NoticeService()

    st.markdown("## 📢 **Campus Notice Board**")
    st.caption("Official announcements, examination circulars, academic notices, and holiday updates.")

    # Admin / Faculty Add Notice Expander Form
    user_role = SessionManager.get_user_role()
    if user_role in ["Admin", "Faculty"]:
        with st.expander("➕ **Publish New Notice (Admin / Faculty)**"):
            with st.form("add_notice_form", clear_on_submit=True):
                n_title = st.text_input("Notice Title", placeholder="e.g. Mid-Term Exam Seating Arrangement")
                c1, c2 = st.columns(2)
                with c1:
                    n_category = st.selectbox("Category", [c for c in CATEGORIES if c != "All"])
                with c2:
                    n_priority = st.selectbox("Priority Level", ["Normal", "Medium", "Important", "High"])

                n_content = st.text_area("Notice Description & Details", placeholder="Enter official announcement details here...")
                n_author = st.text_input("Author / Designation", value=SessionManager.get_user().get("full_name", "Campus Admin"))

                submit_notice = st.form_submit_button("Publish Notice 🚀", type="primary")

            if submit_notice:
                success, msg = notice_service.add_notice(n_title, n_category, n_content, n_author, n_priority)
                if success:
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)

    st.markdown("<br>", unsafe_allow_html=True)

    # Search, Filter, Sort Controls Bar
    f1, f2, f3 = st.columns([5, 3, 3])
    with f1:
        search_q = st.text_input("🔍 Search Notices", placeholder="Type keywords...", key="notice_search")
    with f2:
        category_filter = st.selectbox("Category Filter", CATEGORIES, key="notice_cat_filter")
    with f3:
        sort_order = st.selectbox("Sort by Date", ["Newest First", "Oldest First"], key="notice_sort")

    sort_desc = (sort_order == "Newest First")
    all_notices = notice_service.get_all_notices(category=category_filter, search_query=search_q, sort_desc=sort_desc)

    st.markdown(f"**Showing {len(all_notices)} notices**")
    st.divider()

    if not all_notices:
        st.info("No notices found matching your search filter criteria.")
        return

    # Pagination Control
    page_num = st.number_input("Page", min_value=1, value=1, step=1, key="notice_page_num")
    paginated_notices, total_pages = paginate_list(all_notices, page=int(page_num), per_page=4)

    st.caption(f"Page {page_num} of {total_pages}")

    for notice in paginated_notices:
        render_notice_card(notice)

        # Admin CRUD Controls for each notice
        if user_role in ["Admin", "Faculty"]:
            col_ed, col_del, col_space = st.columns([2, 2, 8])
            with col_ed:
                if st.button("✏️ Edit", key=f"edit_notice_{notice['id']}"):
                    st.session_state[f"editing_notice_{notice['id']}"] = True
            with col_del:
                if st.button("🗑️ Delete", key=f"del_notice_{notice['id']}", type="secondary"):
                    success, msg = notice_service.delete_notice(notice["id"])
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

            # Edit Expander Form
            if st.session_state.get(f"editing_notice_{notice['id']}", False):
                with st.form(f"edit_form_{notice['id']}"):
                    e_title = st.text_input("Title", value=notice.get("title"))
                    cat_options = [c for c in CATEGORIES if c != "All"]
                    curr_cat = notice.get("category", "Academic")
                    c_idx = cat_options.index(curr_cat) if curr_cat in cat_options else 0
                    e_category = st.selectbox("Category", cat_options, index=c_idx)
                    e_content = st.text_area("Content", value=notice.get("content"))
                    if st.form_submit_button("Save Changes"):
                        notice_service.update_notice(notice["id"], {
                            "title": e_title,
                            "category": e_category,
                            "content": e_content
                        })
                        st.session_state[f"editing_notice_{notice['id']}"] = False
                        st.success("Notice updated!")
                        st.rerun()

        st.markdown("<hr style='margin: 15px 0;'>", unsafe_allow_html=True)

if __name__ == "__main__":
    show()
