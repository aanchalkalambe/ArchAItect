"""
Renders the conversational refinement panel (chat box + refinement history).
"""

import streamlit as st


def render_chat_panel() -> str:
    """
    Displays refinement history as a chat log and returns any new
    refinement instruction submitted this run (empty string if none).
    """
    st.subheader("💬 Refine Your Design")

    for entry in st.session_state.refinement_history:
        with st.chat_message("user"):
            st.write(entry["instruction"])

    instruction = st.chat_input(
        "e.g. 'Change the sofa to emerald green' or 'Make the lighting warmer'"
    )
    return instruction or ""
