"""
ArchAItect — AI-powered interior design & space-planning platform.
Main Streamlit entry point.
"""

import streamlit as st

from state.session_manager import (
    init_session_state,
    set_initial_generation,
    add_refinement,
    reset_session,
)
from ui.sidebar import render_sidebar
from ui.chat_panel import render_chat_panel
from ui.image_display import render_main_image, render_history_strip

from core.prompt_builder import build_initial_prompt, apply_refinement
from core.image_generator import generate_initial_image
from core.image_refiner import refine_image
from utils.logger import get_logger

logger = get_logger()

# --- Page config ---
st.set_page_config(
    page_title="ArchAItect",
    page_icon="🏠",
    layout="wide",
)

# Optional custom CSS
try:
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# --- Init state (must run before anything reads st.session_state) ---
init_session_state()

st.title("🏠 ArchAItect")
st.caption("AI-powered interior design and space-planning")

# --- Sidebar: initial inputs ---
inputs = render_sidebar()

if inputs["reset_clicked"]:
    reset_session()
    st.rerun()

if inputs["generate_clicked"]:
    if not inputs["mood_text"].strip():
        st.sidebar.error("Please describe the mood/style you want.")
    else:
        with st.spinner("Generating your initial design... this can take 20-40s"):
            try:
                prompt = build_initial_prompt(
                    room_type=inputs["room_type"],
                    style=inputs["style"],
                    mood_text=inputs["mood_text"],
                    palette_name=inputs["palette_name"],
                    palette_hexes=inputs["palette_hexes"],
                    dimensions=inputs["dimensions"],
                    structural=inputs["structural"],
                    furniture=inputs["furniture"],
                    materials=inputs["materials"],
                    lighting=inputs["lighting"],
                    human_factors=inputs["human_factors"],
                    budget_tier=inputs["budget_tier"],
                )
                image = generate_initial_image(prompt)
                set_initial_generation(prompt, image, room_config=inputs)
                logger.info("Initial generation complete.")
            except Exception as e:
                logger.exception("Initial generation failed")
                st.error(f"Generation failed: {e}")

# --- Main area: image + refinement chat ---
col_image, col_chat = st.columns([2, 1])

with col_image:
    render_main_image()
    render_history_strip()

with col_chat:
    if st.session_state.current_image is not None:
        instruction = render_chat_panel()

        if instruction:
            with st.spinner("Applying refinement..."):
                try:
                    refined_prompt = apply_refinement(
                        st.session_state.current_prompt, instruction
                    )
                    new_image = refine_image(
                        st.session_state.current_image, refined_prompt
                    )
                    add_refinement(instruction, refined_prompt, new_image)
                    logger.info(f"Refinement applied: {instruction}")
                    st.rerun()
                except Exception as e:
                    logger.exception("Refinement failed")
                    st.error(f"Refinement failed: {e}")
    else:
        st.caption("Generate an initial design to unlock the refinement chat.")
