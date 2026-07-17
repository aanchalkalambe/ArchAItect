"""
Thin wrapper around huggingface_hub.InferenceClient.
Isolating this makes it trivial to swap serverless -> dedicated endpoint,
add retries, or switch providers later without touching UI/business logic.
"""

import time
import streamlit as st
from huggingface_hub import InferenceClient
from config import settings


@st.cache_resource(show_spinner=False)
def get_client() -> InferenceClient:
    """
    Cached across reruns (Streamlit re-executes the script on every
    interaction, so we don't want to rebuild the client every time).
    """
    if settings.HF_ENDPOINT_URL:
        # Dedicated endpoint
        return InferenceClient(
            model=settings.HF_ENDPOINT_URL,
            token=settings.HF_TOKEN,
        )
    # Serverless Inference API
    return InferenceClient(token=settings.HF_TOKEN)


def with_retries(fn, *args, max_retries: int = 3, backoff: float = 2.0, **kwargs):
    """
    Serverless HF endpoints can 503 while a model cold-starts.
    Simple exponential backoff retry wrapper.
    """
    last_err = None
    for attempt in range(max_retries):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            last_err = e
            wait = backoff * (attempt + 1)
            time.sleep(wait)
    raise RuntimeError(f"HF Inference call failed after {max_retries} retries: {last_err}")
