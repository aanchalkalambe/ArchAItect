"""
Handles the INITIAL text-to-image generation call.
"""

from PIL import Image
from config import settings
from core.hf_client import get_client, with_retries
from core.prompt_builder import NEGATIVE_PROMPT


def generate_initial_image(prompt: str) -> Image.Image:
    """
    Calls the HF Inference API text-to-image endpoint and returns a PIL Image.
    """
    client = get_client()

    image = with_retries(
        client.text_to_image,
        prompt=prompt,
        negative_prompt=NEGATIVE_PROMPT,
        model=settings.TEXT2IMG_MODEL,
        width=settings.DEFAULT_IMAGE_SIZE[0],
        height=settings.DEFAULT_IMAGE_SIZE[1],
        num_inference_steps=settings.DEFAULT_NUM_INFERENCE_STEPS,
        guidance_scale=settings.DEFAULT_GUIDANCE_SCALE,
    )
    return image
