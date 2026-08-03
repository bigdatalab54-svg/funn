"""
Workshops Page for SmartCampus AI.
Provides technical workshop listings, seat tracking, student registration, and CRUD.
"""

import streamlit as st
from services.workshop_service import WorkshopService
from utils.session import SessionManager
from components.navbar import render_navbar
from components.cards import render_workshop_card
from utils.helpers import load_css

WORKSHOP_STATUS = ["All", "Upcoming", "Completed"]

def show():
    """Renders the Workshop Hub view."""
    load_css()
    render_navbar()

    workshop_service = WorkshopService()

    st.markdown("## 🎓 **Technical Workshops & Masterclasses**")
    st.caption("Enroll in hands-on workshops on Generative AI, Cloud Systems, and Cybersecurity.")

    user_role = SessionManager.get_user_role()
    if user_role in ["Admin", "Faculty"]:
        with st.expander("➕ **Schedule New Workshop (Admin / Faculty)**"):
            with st.form("add_ws_form", clear_on_submit=True):
                w_name = st.text_input("Workshop Title", placeholder="e.g. LLM Fine-Tuning Masterclass")
                w_trainer = st.text_input("Trainer / Speaker", placeholder="e.g. Dr. Aris Thorne")
                
                c1, c2 = st.columns(2)
                with c1:
                    w_venue = st.text_input("Venue / Platform", placeholder="e.g. Auditorium Hall B")
                with c2:
                    w_date = st.date_input("Date")

                c3, c4 = st.columns(2)
                with c3:
                    w_time = st.text_input("Timing", placeholder="e.g. 10:00 AM - 04:00 PM")
                with c4:
                    w_seats = st.number_input("Total Seat Capacity", min_value=10, max_value=500, value=100)

                w_link = st.text_input("Registration Link (URL)", placeholder="https://campus.edu/register-ws")
                w_desc = st.text_area("Workshop Description & Topics", placeholder="Topics covered, prerequisites, laptop requirements...")

                submit_ws = st.form_submit_button("Schedule Workshop 🚀", type="primary")

            if submit_ws:
                success, msg = workshop_service.add_workshop(
                    name=w_name,
                    trainer=w_trainer,
                    venue=w_venue,
                    date=str(w_date),
                    time=w_time,
                    total_seats=int(w_seats),
                    description=w_desc,
                    registration_link=w_link,
                    status="Upcoming"
                )
                if success:
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)

    st.markdown("<br>", unsafe_allow_html=True)

    # Search and Status Filter
    w1, w2 = st.columns([7, 3])
    with w1:
        ws_search = st.text_input("🔍 Search Workshops", placeholder="Search title, trainer, venue...", key="ws_search_input")
    with w2:
        ws_status_filter = st.selectbox("Status Filter", WORKSHOP_STATUS, key="ws_status_filter")

    workshops = workshop_service.get_all_workshops(status=ws_status_filter, search_query=ws_search)

    st.markdown(f"**Showing {len(workshops)} workshops**")
    st.divider()

    if not workshops:
        st.info("No workshops found matching your filter criteria.")
        return

    for ws in workshops:
        render_workshop_card(ws)

        col_reg, col_space = st.columns([4, 8])
        with col_reg:
            if ws.get("status") == "Upcoming":
                if st.button(f"🎟️ Reserve Seat ({ws.get('total_seats', 0) - ws.get('enrolled', 0)} seats left)", key=f"reserve_{ws['id']}", type="primary"):
                    success, msg = workshop_service.enroll_student(ws["id"])
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

        if user_role in ["Admin", "Faculty"]:
            col_ed, col_del, col_space2 = st.columns([2, 2, 8])
            with col_ed:
                if st.button("✏️ Edit Workshop", key=f"edit_ws_{ws['id']}"):
                    st.session_state[f"editing_ws_{ws['id']}"] = True
            with col_del:
                if st.button("🗑️ Delete Workshop", key=f"del_ws_{ws['id']}"):
                    success, msg = workshop_service.delete_workshop(ws["id"])
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

            if st.session_state.get(f"editing_ws_{ws['id']}", False):
                with st.form(f"edit_ws_form_{ws['id']}"):
                    e_name = st.text_input("Title", value=ws.get("name"))
                    e_trainer = st.text_input("Trainer", value=ws.get("trainer"))
                    e_venue = st.text_input("Venue", value=ws.get("venue"))
                    ws_st_options = ["Upcoming", "Completed"]
                    curr_ws_st = ws.get("status", "Upcoming")
                    ws_st_idx = ws_st_options.index(curr_ws_st) if curr_ws_st in ws_st_options else 0
                    e_status = st.selectbox("Status", ws_st_options, index=ws_st_idx)
                    if st.form_submit_button("Save Changes"):
                        workshop_service.update_workshop(ws["id"], {
                            "name": e_name,
                            "trainer": e_trainer,
                            "venue": e_venue,
                            "status": e_status
                        })
                        st.session_state[f"editing_ws_{ws['id']}"] = False
                        st.success("Workshop updated!")
                        st.rerun()

        st.markdown("<hr style='margin: 15px 0;'>", unsafe_allow_html=True)

if __name__ == "__main__":
    show()
