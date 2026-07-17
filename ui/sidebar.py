"""
Renders the sidebar: initial design inputs.
Organized into collapsible sections mirroring how a professional
architect/interior designer would gather requirements — core mood,
structural/spatial, furniture, materials & finishes, lighting,
human/functional factors, and budget.
Returns a dict of collected inputs; does NOT trigger generation itself.
"""

import streamlit as st
from config import settings


def render_sidebar() -> dict:
    with st.sidebar:
        st.header("🛋️ Design Inputs")

        # --- Core ---
        mood_text = st.text_area(
            "Describe the mood / style you want",
            placeholder="e.g. cozy, warm, sunlit, minimal clutter...",
            height=80,
        )
        room_type = st.selectbox("Room Type", settings.ROOM_TYPES)
        style = st.selectbox("Design Style", settings.STYLE_PRESETS)

        palette_name = st.selectbox("Color Palette", list(settings.COLOR_PALETTES.keys()))
        palette_hexes = settings.COLOR_PALETTES[palette_name]
        swatch_cols = st.columns(len(palette_hexes))
        for col, hex_code in zip(swatch_cols, palette_hexes):
            col.markdown(
                f"<div style='background:{hex_code};height:30px;border-radius:4px;"
                f"border:1px solid #ccc;'></div>",
                unsafe_allow_html=True,
            )

        st.markdown("**Room Dimensions (meters)**")
        c1, c2, c3 = st.columns(3)
        length = c1.number_input("Length", min_value=1.0, max_value=30.0, value=5.0, step=0.5)
        width = c2.number_input("Width", min_value=1.0, max_value=30.0, value=4.0, step=0.5)
        height = c3.number_input("Height", min_value=2.0, max_value=6.0, value=2.7, step=0.1)

        # --- Structural / Spatial ---
        with st.expander("🏗️ Structural & Spatial"):
            room_shape = st.selectbox("Room Shape", settings.ROOM_SHAPES)
            ceiling_type = st.selectbox("Ceiling Type", settings.CEILING_TYPES)
            wc1, wc2 = st.columns(2)
            window_type = wc1.selectbox("Window Type", settings.WINDOW_TYPES)
            window_count = wc2.number_input("Window Count", min_value=0, max_value=20, value=2)
            light_orientation = st.selectbox("Room Orientation", settings.LIGHT_ORIENTATIONS)
            structural_features = st.multiselect(
                "Existing Structural Features", settings.STRUCTURAL_FEATURES, default=["None"]
            )

        # --- Furniture ---
        with st.expander("🪑 Furniture & Fixtures"):
            furniture_options = settings.FURNITURE_BY_ROOM.get(room_type, [])
            furniture_pieces = st.multiselect(
                "Furniture Pieces", furniture_options, default=furniture_options[:3]
            )
            furniture_material = st.selectbox("Furniture Material/Finish", settings.FURNITURE_MATERIALS)
            furniture_density = st.select_slider(
                "Furniture Density", options=settings.FURNITURE_DENSITY, value="Balanced"
            )
            furniture_retain = st.text_input(
                "Existing furniture to keep (optional)",
                placeholder="e.g. keep the grand piano",
            )

        # --- Materials & Finishes ---
        with st.expander("🧱 Materials & Finishes"):
            flooring = st.selectbox("Flooring", settings.FLOORING_OPTIONS)
            wall_finish = st.selectbox("Wall Finish", settings.WALL_FINISHES)
            countertop = None
            if room_type in ("Kitchen", "Bathroom"):
                countertop = st.selectbox("Countertop Material", settings.COUNTERTOP_OPTIONS)
            hardware_finish = st.selectbox("Hardware Finish", settings.HARDWARE_FINISHES)

        # --- Lighting ---
        with st.expander("💡 Lighting"):
            natural_light = st.select_slider(
                "Natural Light Level", options=settings.NATURAL_LIGHT_LEVELS, value="Medium"
            )
            lighting_fixtures = st.selectbox("Fixture Style", settings.LIGHTING_FIXTURES)
            time_of_day = st.selectbox("Time of Day", settings.TIME_OF_DAY)

        # --- Human / Functional Factors ---
        with st.expander("👤 Human & Functional Factors"):
            occupant_profile = st.selectbox("Who's it for?", settings.OCCUPANT_PROFILES)
            primary_activity = st.selectbox("Primary Activity", settings.PRIMARY_ACTIVITIES)
            storage_needs = st.select_slider(
                "Storage Needs", options=settings.STORAGE_NEEDS, value="Medium"
            )
            accessible = st.checkbox("Wheelchair-accessible layout")

        # --- Budget ---
        budget_tier = st.select_slider("Budget Tier", options=settings.BUDGET_TIERS, value="Mid-Range")

        generate_clicked = st.button("✨ Generate Design", type="primary", use_container_width=True)

        st.divider()
        reset_clicked = st.button("🔄 Start Over", use_container_width=True)

    return {
        "mood_text": mood_text,
        "room_type": room_type,
        "style": style,
        "palette_name": palette_name,
        "palette_hexes": palette_hexes,
        "dimensions": {"length": length, "width": width, "height": height},
        "structural": {
            "room_shape": room_shape,
            "ceiling_type": ceiling_type,
            "window_type": window_type,
            "window_count": window_count,
            "light_orientation": light_orientation,
            "features": structural_features,
        },
        "furniture": {
            "pieces": furniture_pieces,
            "material": furniture_material,
            "density": furniture_density,
            "retain": furniture_retain,
        },
        "materials": {
            "flooring": flooring,
            "wall_finish": wall_finish,
            "countertop": countertop,
            "hardware_finish": hardware_finish,
        },
        "lighting": {
            "natural_light": natural_light,
            "fixtures": lighting_fixtures,
            "time_of_day": time_of_day,
        },
        "human_factors": {
            "occupant_profile": occupant_profile,
            "primary_activity": primary_activity,
            "storage_needs": storage_needs,
            "accessible": accessible,
        },
        "budget_tier": budget_tier,
        "generate_clicked": generate_clicked,
        "reset_clicked": reset_clicked,
    }
