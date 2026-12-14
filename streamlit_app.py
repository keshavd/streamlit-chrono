import streamlit as st
from streamlit_chrono import chrono

st.set_page_config(page_title="Project timeline", layout="centered")
st.title("Project timeline")
st.write("Select a milestone to see what the timeline sends back to Streamlit.")

milestones = [
    {
        "title": "January",
        "cardTitle": "Kickoff",
        "cardSubtitle": "Planning",
        "cardDetailedText": "Agree on the project scope and assign owners.",
    },
    {
        "title": "February",
        "cardTitle": "Prototype",
        "cardSubtitle": "Build and review",
        "cardDetailedText": "Test the first working version and gather feedback.",
    },
    {
        "title": "March",
        "cardTitle": "Launch",
        "cardSubtitle": "Release",
        "cardDetailedText": "Publish the release and share it with users.",
    },
]

dark_mode = st.context.theme.type == "dark"
timeline_theme = {
    "primary": "#60a5fa" if dark_mode else "#2563eb",
    "secondary": "#1e3a8a" if dark_mode else "#dbeafe",
    "titleColor": "#f1f5f9" if dark_mode else "#172554",
    "titleColorActive": "#eff6ff" if dark_mode else "#172554",
}

timeline = st.container(horizontal_alignment="center")
with timeline.container(width=330):
    selected = chrono(
        items=milestones,
        chrono_theme=timeline_theme,
        card_less=False,
        card_width=320,
        disable_click_on_circle=False,
        hide_controls=False,
        key="project-timeline",
    )

st.subheader("Selected milestone")
if selected is None:
    st.info("Choose a point on the timeline to see its data here.")
else:
    st.json(selected)
