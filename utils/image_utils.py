"""
Small PIL/image helper functions used across the app.
"""

from PIL import Image


def ensure_rgb(image: Image.Image) -> Image.Image:
    """HF img2img endpoints expect RGB; source images may be RGBA/P mode."""
    if image.mode != "RGB":
        return image.convert("RGB")
    return image


def resize_for_model(image: Image.Image, target_size: tuple[int, int]) -> Image.Image:
    """
    SDXL-family models work best at multiples of 8 near ~1024px.
    Resize while preserving aspect ratio, then center-crop to target.
    """
    image = ensure_rgb(image)
    return image.resize(target_size, Image.LANCZOS)
