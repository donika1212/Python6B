import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000"

st.title("Project Management App")


def show_response(resp):
    """Show success JSON or a readable error."""
    if resp.ok:
        st.success("Done!")
        st.json(resp.json())
    else:
        st.error(f"Error {resp.status_code}: {resp.text}")


# ---------- Add a Developer ----------
st.header("Add a Developer")
dev_name = st.text_input("Developer Name")
dev_experience = st.number_input("Experience (Years)", min_value=0, max_value=50, value=0)

if st.button("Create Developer"):
    dev_data = {"name": dev_name, "experience": dev_experience}
    try:
        response = requests.post(f"{API_URL}/developers", json=dev_data)
        show_response(response)
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the API. Is the server running?")

# ---------- Add Project ----------
st.header("Add Project")
proj_title = st.text_input("Project Title")
proj_description = st.text_area("Project Description")
proj_langs = st.text_input("Languages Used (comma-separated)")
lead_dev_name = st.text_input("Lead Developer Name")
lead_dev_exp = st.number_input("Lead Developer Experience (Years)", min_value=0, max_value=50, value=0)

if st.button("Create Project"):
    proj_data = {
        "title": proj_title,
        "description": proj_description,
        "languages": [lang.strip() for lang in proj_langs.split(",") if lang.strip()],
        "lead_developer": {"name": lead_dev_name, "experience": lead_dev_exp},
    }
    try:
        response = requests.post(f"{API_URL}/projects/", json=proj_data)
        show_response(response)
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the API. Is the server running?")

st.header("Project Dashboard")

if st.button("Get Projects"):
    try:
        response = requests.get(f"{API_URL}/projects/")
        response.raise_for_status()
        projects_data = response.json().get("projects", [])
    except requests.exceptions.RequestException as e:
        st.error(f"Failed to load projects: {e}")
        projects_data = None

    if projects_data:
        st.subheader("Projects Overview")
        projects_df = pd.json_normalize(projects_data)
        st.dataframe(projects_df)

        st.subheader("Project Details")
        for project in projects_data:
            lead = project["lead_developer"]
            st.markdown(f"**Title:** {project['title']}")
            st.markdown(f"**Description:** {project['description']}")
            st.markdown(f"**Languages:** {', '.join(project['languages'])}")
            st.markdown(
                f"**Lead Developer:** {lead['name']} with "
                f"{lead['experience']} years of experience"
            )
            st.markdown("---")
    elif projects_data is not None:
        st.warning("No projects found.")