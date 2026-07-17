<div align="center">

# 🏠 ArchAItect

**AI-powered interior design and space-planning, from empty room to finished vision — one conversation at a time.**

*Describe it. See it. Refine it. Repeat.*

### 🔗 [Try the Live Demo](https://archaitect.streamlit.app/)

</div>

---

## What is ArchAItect?

ArchAItect turns a design brief into a photorealistic interior rendering — and then lets you *talk* your way to the perfect version of it.

Most AI interior tools stop at "type a prompt, get an image." ArchAItect goes further: it thinks like an architect. It asks about room geometry, structural features, materials, lighting, and the humans who'll actually live in the space — then keeps that context alive through every refinement, so "make the sofa emerald green" changes the sofa and *nothing else*.

You can even ground it in reality: upload a photo of your actual room, and ArchAItect will redesign *that* room — not a fictional one — preserving your real walls, windows, and layout.

---

## ✨ Why It's Different

| | |
|---|---|
| 🧠 **Thinks like a designer, not a prompt box** | Structural shape, ceiling type, window orientation, occupant profile, budget tier — the details a professional would actually ask for |
| 📷 **Works with your real room** | Upload a photo and generation anchors to it via image-to-image, so structure stays intact |
| 💬 **Conversational refinement** | "Warmer lighting," "swap the rug," "make it more Japandi" — each change builds on the last without losing prior decisions |
| 🖼️ **Reference-aware** | Feed it inspiration boards and photos of furniture you want to keep |
| 🕰️ **Full version history** | Every iteration is saved — revert to any earlier version with one click |
| ⚡ **Lightweight by design** | Runs entirely on Streamlit + the Hugging Face Inference API — no local GPU, no massive models to manage |

---

## 🗺️ How It Works

ArchAItect is a guided, multi-page journey. Each page captures one layer of the design brief; by the time you reach **Generate & Refine**, you've built a spec a real architect would recognize.

```
🎨 Mood & Style      → vibe, room type, design style, palette, dimensions
🏗️ Structural        → room shape, ceilings, windows, orientation, existing features
🪑 Furniture         → pieces needed, materials, density, what to preserve
🧱 Materials         → flooring, wall finish, countertops, hardware
💡 Lighting          → natural light, fixtures, time of day
👤 Human Factors     → who it's for, primary use, storage, accessibility, budget
🖼️ Reference Images  → your real room photo, inspiration boards, furniture to keep
✨ Generate & Refine  → the full brief becomes a prompt → image → conversation
```

Your selections persist as you move between pages, so you can hop back and adjust the palette after seeing the render — nothing is lost.

---

## 🏗️ Architecture

```
archaitect/
├── app.py                  # Home page + entry point
├── pages/                  # One page per feature — auto-routed by Streamlit
├── config/settings.py      # Models, defaults, and every dropdown's options
├── core/
│   ├── hf_client.py        # Cached HF InferenceClient with retry/backoff
│   ├── prompt_builder.py   # Structured-brief → diffusion prompt
│   ├── image_generator.py  # Initial generation (text2img or photo-anchored img2img)
│   ├── image_refiner.py    # Chat-driven img2img refinements
│   └── image_reference.py  # Upload handling for room/inspiration/furniture photos
├── state/session_manager.py# Single source of truth for st.session_state
├── ui/                     # Reusable chat panel + image/version display
└── utils/                  # Image + logging helpers
```

**Design principles behind the structure:**
- **Business logic never touches Streamlit directly.** Everything in `core/` is UI-agnostic and testable on its own.
- **State lives in one place.** `state/session_manager.py` is the only file that reads or writes `st.session_state`, so nothing about a prior design choice ever gets silently dropped between pages or reruns.
- **Structure is preserved, not regenerated.** Refinements — and photo-anchored initial generations — use image-to-image at a deliberately low strength, so walls and windows don't drift with every chat message.

---

## 🧰 Tech Stack

- **Frontend:** [Streamlit](https://streamlit.io) — multi-page native app
- **AI Engine:** [Hugging Face Inference API](https://huggingface.co/docs/api-inference) via `huggingface_hub.InferenceClient`
- **Models:** Stable Diffusion XL (text-to-image + image-to-image / refiner pipeline)
- **Image handling:** Pillow

No local model weights, no GPU required — generation happens serverlessly through your Hugging Face token.

---

## 🚀 Getting Started

**Want to try it first?** → **[archaitect.streamlit.app](https://archaitect.streamlit.app/)** — no setup required.

To run it locally:

```bash
# 1. Clone and enter the project
git clone <your-repo-url>
cd archaitect

# 2. Set up your environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Add your Hugging Face token
cp .env.example .env          # then edit .env
# HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# 4. Run it
streamlit run app.py
```

Get a free token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens).

---

## 🎨 Sample Prompts to Try

> *"Warm and inviting with soft ambient lighting, natural wood textures, plush textiles, and a lived-in but tidy feel — think golden hour light streaming in."*

> *"Airy and uncluttered with abundant natural light, clean geometric lines, matte finishes, and a calm, breathable layout."*

> *"Sophisticated and moody with layered lighting, rich velvet and brushed brass textures, and a sense of quiet opulence."*

---

## 🔭 Roadmap

- [ ] IP-Adapter / ControlNet support for true pixel-level style transfer from inspiration images
- [ ] Multi-room project support (design an entire floor plan in one session)
- [ ] Exportable design spec (PDF mood board + shopping list)
- [ ] Shareable project links for client collaboration

---

<div align="center">

*Built with 🏠 by architects, for anyone who's ever stared at an empty room and thought "what if..."*

</div>
