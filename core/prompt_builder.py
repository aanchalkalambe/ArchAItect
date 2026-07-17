"""
Converts raw UI inputs into a structured, high-quality diffusion prompt,
and merges refinement instructions into the running design spec.
"""

from typing import Dict, List


NEGATIVE_PROMPT = (
    "blurry, low quality, distorted proportions, warped walls, "
    "deformed furniture, watermark, text, logo, oversaturated, "
    "unrealistic lighting, cartoonish, cluttered"
)


def build_initial_prompt(
    room_type: str,
    style: str,
    mood_text: str,
    palette_name: str,
    palette_hexes: List[str],
    dimensions: Dict[str, float],
    structural: Dict = None,
    furniture: Dict = None,
    materials: Dict = None,
    lighting: Dict = None,
    human_factors: Dict = None,
    budget_tier: str = None,
) -> str:
    """
    Builds the first, full structured prompt from scratch, weaving in
    every professional-architect-level detail the user supplied.
    All optional dicts gracefully degrade to "not specified" so this
    still works if only the core fields are filled in.
    """
    structural = structural or {}
    furniture = furniture or {}
    materials = materials or {}
    lighting = lighting or {}
    human_factors = human_factors or {}

    palette_str = ", ".join(palette_hexes)
    dims_str = f"{dimensions['length']}m x {dimensions['width']}m x {dimensions['height']}m"

    segments = [
        f"A hyper-realistic 3D interior design rendering of a {room_type.lower()}, "
        f"{style.lower()} style, {mood_text.strip()}.",
        f"Color palette: {palette_name} ({palette_str}).",
        f"Room dimensions approximately {dims_str}.",
    ]

    # --- Structural / spatial ---
    if structural.get("room_shape"):
        segments.append(f"Room layout: {structural['room_shape'].lower()} floor plan.")
    if structural.get("ceiling_type"):
        segments.append(f"Ceiling: {structural['ceiling_type'].lower()}.")
    if structural.get("window_type") and structural.get("window_count"):
        segments.append(
            f"{structural['window_count']} {structural['window_type'].lower()} window(s)."
        )
    if structural.get("light_orientation"):
        segments.append(f"Room is {structural['light_orientation'].lower()}.")
    if structural.get("features") and "None" not in structural["features"]:
        segments.append(f"Notable structural features: {', '.join(structural['features']).lower()}.")

    # --- Furniture ---
    if furniture.get("pieces"):
        segments.append(f"Furnish with: {', '.join(furniture['pieces']).lower()}.")
    if furniture.get("material"):
        segments.append(f"Furniture material/finish: {furniture['material'].lower()}.")
    if furniture.get("density"):
        segments.append(f"Furniture density: {furniture['density'].lower()}.")
    if furniture.get("retain"):
        segments.append(f"Keep and incorporate: {furniture['retain'].strip()}.")

    # --- Materials & finishes ---
    if materials.get("flooring"):
        segments.append(f"Flooring: {materials['flooring'].lower()}.")
    if materials.get("wall_finish"):
        segments.append(f"Wall finish: {materials['wall_finish'].lower()}.")
    if materials.get("countertop"):
        segments.append(f"Countertop material: {materials['countertop'].lower()}.")
    if materials.get("hardware_finish"):
        segments.append(f"Hardware finish: {materials['hardware_finish'].lower()}.")

    # --- Lighting ---
    if lighting.get("natural_light"):
        segments.append(f"Natural light level: {lighting['natural_light'].lower()}.")
    if lighting.get("fixtures"):
        segments.append(f"Light fixtures: {lighting['fixtures'].lower()}.")
    if lighting.get("time_of_day"):
        segments.append(f"Rendered during {lighting['time_of_day'].lower()}.")

    # --- Human / functional factors ---
    if human_factors.get("occupant_profile"):
        segments.append(f"Designed for: {human_factors['occupant_profile'].lower()}.")
    if human_factors.get("primary_activity"):
        segments.append(f"Primary use: {human_factors['primary_activity'].lower()}.")
    if human_factors.get("storage_needs"):
        segments.append(f"Storage requirement: {human_factors['storage_needs'].lower()}.")
    if human_factors.get("accessible"):
        segments.append("Wheelchair-accessible layout with wide clearances.")

    # --- Budget tier (steers material/finish quality language) ---
    if budget_tier:
        tier_descriptors = {
            "Economy": "budget-friendly, practical materials",
            "Mid-Range": "well-balanced quality materials",
            "Luxury": "high-end, premium materials and bespoke detailing",
        }
        segments.append(f"Budget tier: {tier_descriptors.get(budget_tier, budget_tier.lower())}.")

    segments.append(
        "Professional architectural visualization, photorealistic, "
        "8k, ultra-detailed textures, magazine quality, "
        "wide-angle interior shot, correct perspective."
    )

    return " ".join(segments)


def apply_refinement(base_prompt: str, refinement_instruction: str) -> str:
    """
    Appends a refinement instruction to the running prompt so the model
    keeps prior design decisions in view while applying the new change.
    Structural elements (walls, windows, room shape) are pinned explicitly
    to discourage drastic layout drift during img2img refinement.
    """
    refined_prompt = (
        f"{base_prompt} "
        f"Apply this change: {refinement_instruction.strip()}. "
        f"Keep the room layout, walls, windows, and camera angle unchanged; "
        f"only modify what was explicitly requested."
    )
    return refined_prompt


def summarize_history(history: List[Dict[str, str]]) -> str:
    """
    Optional helper: produces a short human-readable log of applied
    refinements, useful for a sidebar 'design history' panel.
    """
    if not history:
        return "No refinements yet."
    lines = [f"{i+1}. {h['instruction']}" for i, h in enumerate(history)]
    return "\n".join(lines)
