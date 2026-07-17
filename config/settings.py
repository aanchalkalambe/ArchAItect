"""
Central configuration for ArchAItect.
Keep all tunable constants and model IDs here so swapping models
later doesn't require touching business logic.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# --- Auth ---
HF_TOKEN = os.getenv("HF_TOKEN")
HF_ENDPOINT_URL = os.getenv("HF_ENDPOINT_URL")  # optional, for dedicated endpoints

if not HF_TOKEN:
    raise EnvironmentError(
        "HF_TOKEN not found. Add it to your .env file. "
        "Get one at https://huggingface.co/settings/tokens"
    )

# --- Models ---
# Text-to-image: used for the FIRST generation only.
TEXT2IMG_MODEL = "stabilityai/stable-diffusion-xl-base-1.0"

# Image-to-image: used for ALL refinements to preserve layout/structure.
# Flux Kontext / SDXL-refiner-img2img both work; SDXL img2img is the safer
# default for broad Inference API availability.
IMG2IMG_MODEL = "stabilityai/stable-diffusion-xl-refiner-1.0"

# --- Generation defaults ---
DEFAULT_IMAGE_SIZE = (1024, 1024)
DEFAULT_NUM_INFERENCE_STEPS = 30
DEFAULT_GUIDANCE_SCALE = 7.5

# Lower strength = refinement stays closer to the original image
# (keeps walls/windows/layout intact). Higher strength = more freedom.
REFINEMENT_STRENGTH = 0.35

# --- UI: Core ---
ROOM_TYPES = [
    "Living Room", "Bedroom", "Kitchen", "Bathroom",
    "Home Office", "Dining Room", "Kids Room", "Studio Apartment",
]

STYLE_PRESETS = [
    "Scandinavian", "Modern Minimalist", "Industrial", "Bohemian",
    "Mid-Century Modern", "Japandi", "Coastal", "Luxury Contemporary",
]

COLOR_PALETTES = {
    "Neutral Earth": ["#E8DCC8", "#C9B79C", "#8A7460", "#4A3F35"],
    "Cool Monochrome": ["#F5F5F5", "#D9D9D9", "#8C8C8C", "#262626"],
    "Warm Sunset": ["#F4A261", "#E76F51", "#E9C46A", "#264653"],
    "Emerald & Gold": ["#0B6E4F", "#1C7C54", "#D4AF37", "#0D1B1E"],
    "Soft Pastel": ["#FDE2E4", "#E2ECE9", "#BEE1E6", "#F0EFEB"],
}

# --- UI: Structural / Spatial ---
ROOM_SHAPES = ["Rectangular", "L-Shaped", "Open-Plan", "Irregular"]
CEILING_TYPES = ["Flat", "Vaulted", "Exposed Beams", "Coffered"]
WINDOW_TYPES = ["Standard", "Bay Window", "Casement", "Floor-to-Ceiling", "Skylight"]
LIGHT_ORIENTATIONS = ["North-facing", "South-facing", "East-facing", "West-facing"]
STRUCTURAL_FEATURES = [
    "Fireplace", "Exposed Columns", "Staircase", "Exposed Ductwork",
    "Load-bearing Beam", "Bay Alcove", "None",
]

# --- UI: Furniture ---
FURNITURE_BY_ROOM = {
    "Living Room": ["Sofa", "Coffee Table", "TV Console", "Armchair", "Bookshelf", "Rug", "Side Table"],
    "Bedroom": ["Bed", "Wardrobe", "Nightstand", "Dresser", "Bench", "Reading Chair"],
    "Kitchen": ["Island Counter", "Bar Stools", "Upper Cabinets", "Open Shelving", "Dining Nook"],
    "Bathroom": ["Vanity", "Freestanding Tub", "Walk-in Shower", "Storage Cabinet"],
    "Home Office": ["Desk", "Office Chair", "Bookshelf", "Storage Cabinet", "Lounge Chair"],
    "Dining Room": ["Dining Table", "Dining Chairs", "Sideboard", "Bar Cart"],
    "Kids Room": ["Bed", "Study Desk", "Toy Storage", "Bookshelf", "Play Rug"],
    "Studio Apartment": ["Sofa Bed", "Compact Table", "Room Divider", "Storage Ottoman", "Wall Shelving"],
}
FURNITURE_MATERIALS = ["Wood", "Metal", "Glass", "Upholstered Fabric", "Leather", "Mixed"]
FURNITURE_DENSITY = ["Minimal", "Balanced", "Fully Furnished"]

# --- UI: Materials & Finishes ---
FLOORING_OPTIONS = ["Hardwood", "Tile", "Marble", "Polished Concrete", "Carpet", "Vinyl Plank"]
WALL_FINISHES = ["Painted", "Wallpaper", "Exposed Brick", "Wood Paneling", "Stone Cladding"]
COUNTERTOP_OPTIONS = ["Quartz", "Granite", "Marble", "Laminate", "Butcher Block"]
HARDWARE_FINISHES = ["Matte Black", "Brushed Brass", "Chrome", "Bronze", "Brushed Nickel"]

# --- UI: Lighting ---
NATURAL_LIGHT_LEVELS = ["Low", "Medium", "High"]
LIGHTING_FIXTURES = ["Recessed", "Pendant", "Chandelier", "Track Lighting", "Wall Sconces"]
TIME_OF_DAY = ["Morning", "Afternoon", "Evening", "Night"]

# --- UI: Human / Functional Factors ---
OCCUPANT_PROFILES = ["Single", "Couple", "Family with Kids", "Roommates / Shared"]
PRIMARY_ACTIVITIES = ["Relaxing", "Working", "Entertaining Guests", "Sleeping", "Reading"]
STORAGE_NEEDS = ["Low", "Medium", "High"]

# --- UI: Budget ---
BUDGET_TIERS = ["Economy", "Mid-Range", "Luxury"]
