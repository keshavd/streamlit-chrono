# Streamlit Chrono

[![PyPI](https://img.shields.io/pypi/v/streamlit-chrono)](https://pypi.org/project/streamlit-chrono/)

Add interactive horizontal timelines to Streamlit apps with [React Chrono](https://github.com/prabhuignoto/react-chrono). Use timeline cards to describe milestones and read the selected item back in Python.

## Install

```bash
pip install streamlit-chrono
```

## Quick start

Save the following code as `app.py`.

```python
import streamlit as st
from streamlit_chrono import chrono

selected = chrono(
    items=[
        {"title": "Jan", "cardTitle": "Kickoff"},
        {"title": "Feb", "cardTitle": "Prototype"},
        {"title": "Mar", "cardTitle": "Launch"},
    ],
    card_less=False,
    disable_click_on_circle=False,
    key="milestones",
)

if selected is not None:
    st.write(selected)
```

Run it with `streamlit run app.py`.

Each item is a dictionary. Use `title` for the label on the timeline and `cardTitle`, `cardSubtitle`, and `cardDetailedText` for the card content. Cards are hidden by default. Set `card_less=False` to show them and `disable_click_on_circle=False` to make the timeline points clickable. `chrono()` returns the selected item as a dictionary once the component reports a selection.

## Example app

The [example app](https://github.com/keshavd/streamlit-chrono/blob/main/streamlit_app.py) shows a project timeline with milestone cards, navigation controls, and the selected item displayed below the timeline. Run it from the repository root after installing the package.

```bash
streamlit run streamlit_app.py
```

## Deploy the example

In [Streamlit Community Cloud](https://share.streamlit.io/), create an app from `keshavd/streamlit-chrono` on branch `main` and set the file path to `streamlit_app.py`. Community Cloud installs the dependencies from `requirements.txt` and gives the app a public `streamlit.app` URL.
