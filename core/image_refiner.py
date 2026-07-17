"""
Handles ITERATIVE refinement via Image-to-Image.
Using img2img (with a low 'strength') is what keeps walls/windows/layout
stable across refinements, since the model is conditioned on the previous
frame's pixels rather than generating from pure noise.
"""

from PIL import Image
from config import settings
from core.hf_client import get_client, with_retries
from core.prompt_builder import NEGATIVE_PROMPT


def refine_image(base_image: Image.Image, refined_prompt: str) -> Image.Image:
    """
    Calls the HF Inference API image-to-image endpoint, conditioning on the
    previous image so structural elements stay consistent.
    """
    client = get_client()

    image = with_retries(
        client.image_to_image,
        image=base_image,
        prompt=refined_prompt,
        negative_prompt=NEGATIVE_PROMPT,
        model=settings.IMG2IMG_MODEL,
        strength=settings.REFINEMENT_STRENGTH,
        num_inference_steps=settings.DEFAULT_NUM_INFERENCE_STEPS,
        guidance_scale=settings.DEFAULT_GUIDANCE_SCALE,
    )
    return image
