"""
Placements Page for SmartCampus AI.
Provides recruitment drive tracking, salary stats, eligibility filter, apply links, and CRUD.
"""

import streamlit as st
from services.placement_service import PlacementService
from utils.session import SessionManager
from components.navbar import render_navbar
from components.cards import render_placement_card
from utils.helpers import load_css

STATUS_OPTIONS = ["All", "Upcoming", "Closed"]

def show():
    """Renders the Placements Hub view."""
    load_css()
    render_navbar()

    placement_service = PlacementService()

    st.markdown("## 💼 **Campus Placement & Career Hub**")
    st.caption("Explore active recruitment drives, company packages, eligibility criteria, and application links.")

    user_role = SessionManager.get_user_role()
    if user_role in ["Admin", "Faculty"]:
        with st.expander("➕ **Add New Placement Drive (Admin / Placement Cell)**"):
            with st.form("add_placement_form", clear_on_submit=True):
                p_company = st.text_input("Company Name", placeholder="e.g. Google / Microsoft / Amazon")
                c1, c2 = st.columns(2)
                with c1:
                    p_role = st.text_input("Job Role / Position", placeholder="e.g. Software Engineer")
                with c2:
                    p_package = st.text_input("Salary Package / CTC", placeholder="e.g. $140,000 / yr or 18 LPA")

                p_eligibility = st.text_input("Eligibility Criteria", placeholder="e.g. B.Tech CS/AI CGPA >= 7.5")
                
                c3, c4 = st.columns(2)
                with c3:
                    p_deadline = st.date_input("Application Deadline")
                with c4:
                    p_status = st.selectbox("Drive Status", ["Upcoming", "Closed"])

                p_apply = st.text_input("Application Link (URL)", placeholder="https://company.com/careers")
                p_desc = st.text_area("Job Description & Requirements", placeholder="Role responsibilities and required technical skills...")

                submit_p = st.form_submit_button("Publish Placement Drive 🚀", type="primary")

            if submit_p:
                success, msg = placement_service.add_placement(
                    company=p_company,
                    role=p_role,
                    package=p_package,
                    eligibility=p_eligibility,
                    deadline=str(p_deadline),
                    description=p_desc,
                    apply_link=p_apply,
                    status=p_status
                )
                if success:
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)

    st.markdown("<br>", unsafe_allow_html=True)

    # Search and Filter Toolbar
    s1, s2 = st.columns([7, 3])
    with s1:
        p_search = st.text_input("🔍 Search Companies or Roles", placeholder="e.g. Google, Data Science, Engineer...", key="p_search_input")
    with s2:
        p_status_filter = st.selectbox("Filter Status", STATUS_OPTIONS, key="p_status_filter")

    placements = placement_service.get_all_placements(status=p_status_filter, search_query=p_search)

    st.markdown(f"**Showing {len(placements)} recruitment drives**")
    st.divider()

    if not placements:
        st.info("No placement drives found matching your filter criteria.")
        return

    for placement in placements:
        render_placement_card(placement)

        if user_role in ["Admin", "Faculty"]:
            col_ed, col_del, col_space = st.columns([2, 2, 8])
            with col_ed:
                if st.button("✏️ Edit Drive", key=f"edit_p_{placement['id']}"):
                    st.session_state[f"editing_p_{placement['id']}"] = True
            with col_del:
                if st.button("🗑️ Delete Drive", key=f"del_p_{placement['id']}"):
                    success, msg = placement_service.delete_placement(placement["id"])
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

            if st.session_state.get(f"editing_p_{placement['id']}", False):
                with st.form(f"edit_p_form_{placement['id']}"):
                    e_comp = st.text_input("Company", value=placement.get("company"))
                    e_role = st.text_input("Role", value=placement.get("role"))
                    e_pkg = st.text_input("Package", value=placement.get("package"))
                    st_options = ["Upcoming", "Closed"]
                    curr_st = placement.get("status", "Upcoming")
                    st_idx = st_options.index(curr_st) if curr_st in st_options else 0
                    e_status = st.selectbox("Status", st_options, index=st_idx)
                    if st.form_submit_button("Save Changes"):
                        placement_service.update_placement(placement["id"], {
                            "company": e_comp,
                            "role": e_role,
                            "package": e_pkg,
                            "status": e_status
                        })
                        st.session_state[f"editing_p_{placement['id']}"] = False
                        st.success("Placement drive updated!")
                        st.rerun()

        st.markdown("<hr style='margin: 15px 0;'>", unsafe_allow_html=True)

if __name__ == "__main__":
    show()
