# ArchAItect

AI-powered interior design & space-planning platform built with Streamlit
and the Hugging Face Inference API.

## Setup

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file (already scaffolded) and add your token:

```
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Get a token at: https://huggingface.co/settings/tokens

## Run

```bash
streamlit run app.py
```

## How it works

1. **Sidebar inputs** → `core/prompt_builder.py` turns them into a structured prompt.
2. **Initial generation** → `core/image_generator.py` calls `text_to_image`.
3. **Refinements** → typed in the chat panel, merged into the prompt via
   `apply_refinement()`, then sent through `core/image_refiner.py`'s
   `image_to_image` call at a low `strength` (see `config/settings.py`)
   so walls/windows/layout stay stable.
4. **All state** (prompt history, image history, refinement log) lives in
   `state/session_manager.py` — the single source of truth for
   `st.session_state`.

## Notes

- Swap `TEXT2IMG_MODEL` / `IMG2IMG_MODEL` in `config/settings.py` to try
  Flux or other SDXL variants.
- If you hit 503s, the serverless model is cold-starting — the
  `with_retries()` wrapper in `core/hf_client.py` handles this automatically.
- For production, switch to a Dedicated Inference Endpoint (set
  `HF_ENDPOINT_URL` in `.env`) for consistent latency.
