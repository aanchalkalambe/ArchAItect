"""
Renders the main generated image and a horizontal history strip
so the user can see/revert to earlier design iterations.
"""

import streamlit as st
from state.session_manager import revert_to_history_index


def render_main_image():
    image = st.session_state.get("current_image")
    if image is None:
        st.info("👈 Fill in your preferences in the sidebar and click **Generate Design** to start.")
        return

    st.image(image, use_container_width=True, caption="Current Design")

    buf = _to_bytes(image)
    st.download_button(
        "⬇️ Download Current Design",
        data=buf,
        file_name="archaitect_design.png",
        mime="image/png",
        use_container_width=True,
    )


def render_history_strip():
    history = st.session_state.get("image_history", [])
    if len(history) <= 1:
        return

    st.markdown("**Version History**")
    cols = st.columns(len(history))
    for i, (col, entry) in enumerate(zip(cols, history)):
        with col:
            st.image(entry["image"], use_container_width=True)
            st.caption(entry["label"][:30])
            if st.button("Revert", key=f"revert_{i}", use_container_width=True):
                revert_to_history_index(i)
                st.rerun()


def _to_bytes(pil_image) -> bytes:
    import io
    buf = io.BytesIO()
    pil_image.save(buf, format="PNG")
    return buf.getvalue()
