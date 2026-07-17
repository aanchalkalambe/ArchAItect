"""
Centralizes ALL st.session_state reads/writes.
This is the single source of truth for conversation/design history,
so the refinement loop never loses context across Streamlit reruns.
"""

import streamlit as st
from typing import Optional
from PIL import Image


def init_session_state():
    """Call once at the top of app.py, before rendering anything."""
    defaults = {
        "base_prompt": None,        # the original structured prompt (never overwritten)
        "current_prompt": None,     # base_prompt + all refinements folded in
        "current_image": None,      # latest PIL.Image shown to the user
        "image_history": [],        # list of {"image": PIL.Image, "prompt": str, "label": str}
        "refinement_history": [],   # list of {"instruction": str}
        "room_config": {},          # dict of last-used room_type/style/palette/dimensions
        "generation_in_progress": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def set_initial_generation(prompt: str, image: Image.Image, room_config: dict):
    st.session_state.base_prompt = prompt
    st.session_state.current_prompt = prompt
    st.session_state.current_image = image
    st.session_state.room_config = room_config
    st.session_state.image_history = [
        {"image": image, "prompt": prompt, "label": "Initial design"}
    ]
    st.session_state.refinement_history = []


def add_refinement(instruction: str, new_prompt: str, new_image: Image.Image):
    st.session_state.current_prompt = new_prompt
    st.session_state.current_image = new_image
    st.session_state.refinement_history.append({"instruction": instruction})
    st.session_state.image_history.append(
        {"image": new_image, "prompt": new_prompt, "label": instruction}
    )


def get_current_image() -> Optional[Image.Image]:
    return st.session_state.get("current_image")


def has_active_design() -> bool:
    return st.session_state.get("current_image") is not None


def revert_to_history_index(index: int):
    """Lets the user roll back to any earlier version in image_history."""
    entry = st.session_state.image_history[index]
    st.session_state.current_image = entry["image"]
    st.session_state.current_prompt = entry["prompt"]
    # Truncate refinement_history to match the rollback point
    st.session_state.refinement_history = st.session_state.refinement_history[:index]
    st.session_state.image_history = st.session_state.image_history[: index + 1]


def reset_session():
    for key in [
        "base_prompt", "current_prompt", "current_image",
        "image_history", "refinement_history", "room_config",
    ]:
        st.session_state[key] = [] if isinstance(st.session_state.get(key), list) else None
    st.session_state.room_config = {}
