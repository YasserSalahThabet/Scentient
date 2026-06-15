"""
Scentient AI Engine - Scent Notes Database
===========================================
A curated database of fragrance notes with their personality affinities
and scent tradition tagging (Eastern / Western / Universal).

Each note has:
  - name: human-readable name
  - family: ScentFamily enum
  - layer: where it typically belongs (top, heart, base)
  - tradition: ScentTradition (western, eastern, or universal)
  - affinities: a dict mapping Big Five traits to how well this note
                resonates with that trait (0.0-1.0)
  - mood_affinities: dict mapping Mood values to affinity (0.0-1.0)
  - intensity: typical perceived intensity (1.0-5.0)
  - description: poetic description for blend naming

The affinities drive the formulation algorithm: a user's personality
vector is compared against note affinities to find the best-matching notes.

Tradition tagging ensures Eastern and Western blends use appropriate notes.
"""

from typing import List, Dict, Any
from models import NoteAllocation, ScentFamily, Mood, NoteLayer, ScentTradition


# ---------------------------------------------------------------------------
# Schema for a single note record
# ---------------------------------------------------------------------------
# Affinity dimensions refer to Big Five (0=openness .. 4=neuroticism)
NOTE_DB_SCHEMA = {
    "name": str,
    "family": ScentFamily,
    "layer": NoteLayer,
    "tradition": ScentTradition,
    "affinities": List[float],       # [openness, conscientiousness, extraversion, agreeableness, neuroticism]
    "mood_affinities": Dict[Mood, float],
    "intensity": float,              # 1.0-5.0
    "description": str,
}

# ---------------------------------------------------------------------------
# The note database
# ---------------------------------------------------------------------------

NOTES: List[Dict[str, Any]] = [

    # ============================ TOP NOTES ============================

    # --- Western Top Notes ---

    {
        "name": "Bergamot",
        "family": ScentFamily.CITRUS,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.7, 0.4, 0.6, 0.5, 0.3],
        "mood_affinities": {Mood.HAPPY: 0.9, Mood.ENERGETIC: 0.8, Mood.CALM: 0.5, Mood.CONFIDENT: 0.6},
        "intensity": 2.0,
        "description": "Bright, sparkling citrus with a sophisticated edge"
    },
    {
        "name": "Lemon",
        "family": ScentFamily.CITRUS,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.5, 0.3, 0.7, 0.4, 0.2],
        "mood_affinities": {Mood.HAPPY: 0.8, Mood.ENERGETIC: 0.9, Mood.PLAYFUL: 0.7},
        "intensity": 2.5,
        "description": "Sharp, clean citrus that cuts through the air"
    },
    {
        "name": "Grapefruit",
        "family": ScentFamily.CITRUS,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.6, 0.2, 0.8, 0.3, 0.1],
        "mood_affinities": {Mood.ENERGETIC: 0.9, Mood.HAPPY: 0.7, Mood.CONFIDENT: 0.8, Mood.ADVENTUROUS: 0.7},
        "intensity": 3.0,
        "description": "Zesty, bitter-sweet citrus that wakes the senses"
    },
    {
        "name": "Green Apple",
        "family": ScentFamily.FRUITY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.5, 0.3, 0.6, 0.5, 0.3],
        "mood_affinities": {Mood.HAPPY: 0.7, Mood.PLAYFUL: 0.9, Mood.NOSTALGIC: 0.6, Mood.ENERGETIC: 0.5},
        "intensity": 2.0,
        "description": "Crisp, fresh apple with a tart green bite"
    },
    {
        "name": "Peach",
        "family": ScentFamily.FRUITY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.4, 0.3, 0.5, 0.7, 0.4],
        "mood_affinities": {Mood.HAPPY: 0.7, Mood.RELAXED: 0.6, Mood.ROMANTIC: 0.8, Mood.SENSUAL: 0.5},
        "intensity": 1.5,
        "description": "Juicy, sweet stonefruit with a velvety softness"
    },
    {
        "name": "Mint",
        "family": ScentFamily.GREEN,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.5, 0.6, 0.4, 0.3, 0.2],
        "mood_affinities": {Mood.FOCUSED: 0.9, Mood.ENERGETIC: 0.7, Mood.CALM: 0.6, Mood.RELAXED: 0.5},
        "intensity": 3.0,
        "description": "Cool, crisp green that invigorates the mind"
    },
    {
        "name": "Sea Salt",
        "family": ScentFamily.AQUATIC,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.7, 0.3, 0.5, 0.4, 0.3],
        "mood_affinities": {Mood.ADVENTUROUS: 0.8, Mood.RELAXED: 0.7, Mood.CALM: 0.7, Mood.FOCUSED: 0.4},
        "intensity": 2.0,
        "description": "Fresh, mineral scent evoking ocean breezes"
    },
    {
        "name": "Green Tea",
        "family": ScentFamily.GREEN,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.6, 0.7, 0.2, 0.6, 0.3],
        "mood_affinities": {Mood.CALM: 0.9, Mood.FOCUSED: 0.8, Mood.RELAXED: 0.9, Mood.NOSTALGIC: 0.5},
        "intensity": 1.0,
        "description": "Subtle, grassy-green serenity in a breath"
    },

    # --- Universal Top Notes ---

    {
        "name": "Blackcurrant",
        "family": ScentFamily.FRUITY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.6, 0.4, 0.5, 0.4, 0.5],
        "mood_affinities": {Mood.MYSTERIOUS: 0.8, Mood.SENSUAL: 0.7, Mood.CONFIDENT: 0.6, Mood.NOSTALGIC: 0.4},
        "intensity": 3.0,
        "description": "Dark, tangy berry with a tart boldness"
    },
    {
        "name": "Pink Pepper",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.8, 0.3, 0.6, 0.3, 0.4],
        "mood_affinities": {Mood.ADVENTUROUS: 0.9, Mood.CONFIDENT: 0.7, Mood.ENERGETIC: 0.7, Mood.PLAYFUL: 0.5},
        "intensity": 3.5,
        "description": "Sparkling, mildly spicy with a surprising warmth"
    },
    {
        "name": "Blood Orange",
        "family": ScentFamily.CITRUS,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.6, 0.4, 0.7, 0.5, 0.3],
        "mood_affinities": {Mood.HAPPY: 0.8, Mood.ENERGETIC: 0.7, Mood.CONFIDENT: 0.8, Mood.ROMANTIC: 0.6, Mood.ADVENTUROUS: 0.6},
        "intensity": 2.5,
        "description": "Rich, deep citrus with a hint of crimson sweetness"
    },
    {
        "name": "Mandarin",
        "family": ScentFamily.CITRUS,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.4, 0.5, 0.6, 0.7, 0.2],
        "mood_affinities": {Mood.HAPPY: 0.9, Mood.CALM: 0.6, Mood.RELAXED: 0.7, Mood.PLAYFUL: 0.6},
        "intensity": 1.5,
        "description": "Sweet, gentle citrus that feels like sunshine"
    },

    # --- Eastern Top Notes ---

    {
        "name": "Saffron",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.9, 0.4, 0.4, 0.3, 0.7],
        "mood_affinities": {Mood.MYSTERIOUS: 0.9, Mood.CONFIDENT: 0.7, Mood.SENSUAL: 0.8, Mood.NOSTALGIC: 0.5, Mood.ADVENTUROUS: 0.6},
        "intensity": 4.0,
        "description": "Precious, honeyed spice with a golden, leathery warmth"
    },
    {
        "name": "Davana",
        "family": ScentFamily.FRUITY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.7, 0.3, 0.5, 0.6, 0.5],
        "mood_affinities": {Mood.SENSUAL: 0.8, Mood.ROMANTIC: 0.7, Mood.MYSTERIOUS: 0.7, Mood.NOSTALGIC: 0.6, Mood.PLAYFUL: 0.4},
        "intensity": 3.0,
        "description": "Exotic, fruity-herbal with a sweet, tea-like complexity"
    },
    {
        "name": "Cumin Seed",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.7, 0.3, 0.5, 0.2, 0.5],
        "mood_affinities": {Mood.ADVENTUROUS: 0.8, Mood.CONFIDENT: 0.6, Mood.MYSTERIOUS: 0.7, Mood.ENERGETIC: 0.5},
        "intensity": 4.0,
        "description": "Warm, animalic spice with a bold, primal edge"
    },
    {
        "name": "Coriander Seed",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.6, 0.5, 0.4, 0.6, 0.3],
        "mood_affinities": {Mood.CALM: 0.6, Mood.FOCUSED: 0.6, Mood.ADVENTUROUS: 0.5, Mood.NOSTALGIC: 0.5},
        "intensity": 2.0,
        "description": "Soft, citrus-spice with a gentle aromatic lift"
    },
    {
        "name": "Nagarmotha",
        "family": ScentFamily.EARTHY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.8, 0.4, 0.3, 0.3, 0.5],
        "mood_affinities": {Mood.MYSTERIOUS: 0.8, Mood.CALM: 0.6, Mood.FOCUSED: 0.5, Mood.ADVENTUROUS: 0.6},
        "intensity": 3.5,
        "description": "Earthy, woody-cedar with a smoky, balsamic richness"
    },
    {
        "name": "Caraway",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.TOP,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.6, 0.4, 0.5, 0.3, 0.4],
        "mood_affinities": {Mood.ADVENTUROUS: 0.7, Mood.CONFIDENT: 0.5, Mood.NOSTALGIC: 0.6, Mood.ENERGETIC: 0.5},
        "intensity": 3.0,
        "description": "Warm, anise-like spice with a pungent, earthy sweetness"
    },

    # ============================ HEART NOTES ============================

    # --- Western Heart Notes ---

    {
        "name": "Lavender",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.5, 0.6, 0.2, 0.7, 0.3],
        "mood_affinities": {Mood.CALM: 0.9, Mood.RELAXED: 0.8, Mood.FOCUSED: 0.7, Mood.NOSTALGIC: 0.5},
        "intensity": 2.0,
        "description": "Soothing herbal-floral that eases the mind"
    },
    {
        "name": "Ylang Ylang",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.6, 0.2, 0.5, 0.6, 0.7],
        "mood_affinities": {Mood.SENSUAL: 0.9, Mood.ROMANTIC: 0.8, Mood.RELAXED: 0.7, Mood.CONFIDENT: 0.4},
        "intensity": 4.0,
        "description": "Exotic, sweet floral with a creamy, tropical richness"
    },
    {
        "name": "Geranium",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.6, 0.5, 0.4, 0.6, 0.4],
        "mood_affinities": {Mood.CALM: 0.7, Mood.FOCUSED: 0.6, Mood.CONFIDENT: 0.6, Mood.RELAXED: 0.7},
        "intensity": 2.5,
        "description": "Green-floral with a balancing, uplifting freshness"
    },
    {
        "name": "Clary Sage",
        "family": ScentFamily.HERBAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.7, 0.5, 0.3, 0.5, 0.3],
        "mood_affinities": {Mood.CALM: 0.8, Mood.FOCUSED: 0.7, Mood.RELAXED: 0.8, Mood.NOSTALGIC: 0.4},
        "intensity": 2.5,
        "description": "Herbal, slightly sweet with a calming, clarifying effect"
    },
    {
        "name": "Iris",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.7, 0.5, 0.2, 0.4, 0.6],
        "mood_affinities": {Mood.NOSTALGIC: 0.8, Mood.MYSTERIOUS: 0.7, Mood.CALM: 0.6, Mood.SENSUAL: 0.5},
        "intensity": 2.0,
        "description": "Powdery, elegant floral with a refined subtlety"
    },
    {
        "name": "Honey",
        "family": ScentFamily.GOURMAND,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.4, 0.4, 0.5, 0.8, 0.4],
        "mood_affinities": {Mood.HAPPY: 0.7, Mood.RELAXED: 0.7, Mood.ROMANTIC: 0.6, Mood.SENSUAL: 0.6, Mood.NOSTALGIC: 0.8},
        "intensity": 2.0,
        "description": "Golden, sweet warmth that feels like comfort"
    },
    {
        "name": "Coconut",
        "family": ScentFamily.GOURMAND,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.5, 0.2, 0.6, 0.7, 0.3],
        "mood_affinities": {Mood.HAPPY: 0.8, Mood.RELAXED: 0.7, Mood.PLAYFUL: 0.7, Mood.ADVENTUROUS: 0.6},
        "intensity": 2.5,
        "description": "Tropical, creamy sweetness with a sunny disposition"
    },

    # --- Universal Heart Notes ---

    {
        "name": "Rose",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.6, 0.3, 0.4, 0.8, 0.6],
        "mood_affinities": {Mood.ROMANTIC: 0.9, Mood.SENSUAL: 0.8, Mood.NOSTALGIC: 0.7, Mood.CONFIDENT: 0.5},
        "intensity": 3.0,
        "description": "Classic, opulent floral with velvety depth"
    },
    {
        "name": "Jasmine",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.7, 0.2, 0.5, 0.7, 0.6],
        "mood_affinities": {Mood.SENSUAL: 0.9, Mood.ROMANTIC: 0.8, Mood.CONFIDENT: 0.6, Mood.MYSTERIOUS: 0.6},
        "intensity": 3.5,
        "description": "Rich, white floral with an intoxicating warmth"
    },
    {
        "name": "Cinnamon",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.5, 0.3, 0.6, 0.5, 0.5],
        "mood_affinities": {Mood.CONFIDENT: 0.7, Mood.ROMANTIC: 0.7, Mood.NOSTALGIC: 0.8, Mood.ENERGETIC: 0.6},
        "intensity": 4.0,
        "description": "Warm, sweet spice that wraps around you"
    },
    {
        "name": "Cardamom",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.8, 0.4, 0.5, 0.3, 0.4],
        "mood_affinities": {Mood.ADVENTUROUS: 0.8, Mood.CONFIDENT: 0.7, Mood.MYSTERIOUS: 0.7, Mood.ENERGETIC: 0.5},
        "intensity": 3.0,
        "description": "Aromatic, complex spice with a hint of exotic mystery"
    },
    {
        "name": "Nutmeg",
        "family": ScentFamily.SPICY,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.5, 0.4, 0.4, 0.6, 0.5],
        "mood_affinities": {Mood.NOSTALGIC: 0.8, Mood.CONFIDENT: 0.5, Mood.RELAXED: 0.6, Mood.ROMANTIC: 0.7},
        "intensity": 3.0,
        "description": "Warm, woody spice with a comforting sweetness"
    },

    # --- Eastern Heart Notes ---

    {
        "name": "Tuberose",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.6, 0.2, 0.5, 0.6, 0.7],
        "mood_affinities": {Mood.SENSUAL: 0.9, Mood.ROMANTIC: 0.8, Mood.CONFIDENT: 0.6, Mood.MYSTERIOUS: 0.7},
        "intensity": 4.5,
        "description": "Heady, creamy white floral with an opulent, narcotic richness"
    },
    {
        "name": "Orange Blossom",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.5, 0.3, 0.6, 0.7, 0.3],
        "mood_affinities": {Mood.HAPPY: 0.8, Mood.ROMANTIC: 0.8, Mood.RELAXED: 0.6, Mood.SENSUAL: 0.7},
        "intensity": 3.0,
        "description": "Sweet, radiant floral with a honeyed, sun-drenched warmth"
    },
    {
        "name": "Narcissus",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.7, 0.3, 0.3, 0.4, 0.6],
        "mood_affinities": {Mood.MYSTERIOUS: 0.8, Mood.NOSTALGIC: 0.7, Mood.SENSUAL: 0.6, Mood.CALM: 0.4},
        "intensity": 3.5,
        "description": "Green, honeyed floral with a haunting, indolic depth"
    },
    {
        "name": "Labdanum",
        "family": ScentFamily.AMBER,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.6, 0.4, 0.3, 0.5, 0.5],
        "mood_affinities": {Mood.SENSUAL: 0.8, Mood.MYSTERIOUS: 0.7, Mood.CONFIDENT: 0.6, Mood.RELAXED: 0.5, Mood.NOSTALGIC: 0.6},
        "intensity": 4.0,
        "description": "Rich, ambered resin with a leathery, sun-warmed sweetness"
    },
    {
        "name": "Cistus",
        "family": ScentFamily.HERBAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.7, 0.4, 0.3, 0.4, 0.5],
        "mood_affinities": {Mood.CALM: 0.7, Mood.FOCUSED: 0.5, Mood.MYSTERIOUS: 0.7, Mood.NOSTALGIC: 0.6},
        "intensity": 3.5,
        "description": "Aromatic, balsamic resin with a smoky, earthy warmth"
    },
    {
        "name": "Marigold",
        "family": ScentFamily.FLORAL,
        "layer": NoteLayer.HEART,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.6, 0.3, 0.5, 0.6, 0.4],
        "mood_affinities": {Mood.HAPPY: 0.7, Mood.ENERGETIC: 0.6, Mood.NOSTALGIC: 0.5, Mood.ROMANTIC: 0.5},
        "intensity": 2.5,
        "description": "Sunny, herbal-floral with a crisp, green vibrancy"
    },

    # ============================ BASE NOTES ============================

    # --- Western Base Notes ---

    {
        "name": "Vanilla",
        "family": ScentFamily.GOURMAND,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.3, 0.5, 0.5, 0.8, 0.4],
        "mood_affinities": {Mood.RELAXED: 0.9, Mood.HAPPY: 0.8, Mood.ROMANTIC: 0.7, Mood.NOSTALGIC: 0.6, Mood.SENSUAL: 0.6},
        "intensity": 2.0,
        "description": "Rich, creamy sweetness that comforts and soothes"
    },
    {
        "name": "Cedarwood",
        "family": ScentFamily.WOODY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.5, 0.8, 0.3, 0.4, 0.2],
        "mood_affinities": {Mood.FOCUSED: 0.8, Mood.CALM: 0.6, Mood.CONFIDENT: 0.6, Mood.ADVENTUROUS: 0.5},
        "intensity": 3.0,
        "description": "Dry, woody warmth with a grounding presence"
    },
    {
        "name": "Vetiver",
        "family": ScentFamily.EARTHY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.6, 0.7, 0.3, 0.4, 0.3],
        "mood_affinities": {Mood.FOCUSED: 0.7, Mood.CALM: 0.6, Mood.ADVENTUROUS: 0.6, Mood.CONFIDENT: 0.7},
        "intensity": 3.5,
        "description": "Smoky, earthy roots with a rugged sophistication"
    },
    {
        "name": "Tonka Bean",
        "family": ScentFamily.GOURMAND,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.4, 0.5, 0.5, 0.7, 0.4],
        "mood_affinities": {Mood.RELAXED: 0.8, Mood.HAPPY: 0.7, Mood.NOSTALGIC: 0.7, Mood.SENSUAL: 0.6, Mood.CONFIDENT: 0.5},
        "intensity": 3.0,
        "description": "Sweet, warm vanilla-almond with a cozy embrace"
    },
    {
        "name": "Leather",
        "family": ScentFamily.MUSKY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.WESTERN,
        "affinities": [0.7, 0.6, 0.4, 0.2, 0.3],
        "mood_affinities": {Mood.CONFIDENT: 0.9, Mood.MYSTERIOUS: 0.8, Mood.ADVENTUROUS: 0.7, Mood.SENSUAL: 0.6},
        "intensity": 4.5,
        "description": "Bold, smoky richness with an untamed edge"
    },
    {
        "name": "Sandalwood",
        "family": ScentFamily.WOODY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.7, 0.6, 0.2, 0.5, 0.2],
        "mood_affinities": {Mood.CALM: 0.8, Mood.FOCUSED: 0.7, Mood.MYSTERIOUS: 0.5, Mood.NOSTALGIC: 0.6},
        "intensity": 3.0,
        "description": "Creamy, smooth wood with a meditative depth"
    },

    # --- Universal Base Notes ---

    {
        "name": "Patchouli",
        "family": ScentFamily.EARTHY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.8, 0.3, 0.3, 0.3, 0.5],
        "mood_affinities": {Mood.MYSTERIOUS: 0.9, Mood.SENSUAL: 0.7, Mood.NOSTALGIC: 0.6, Mood.ADVENTUROUS: 0.5},
        "intensity": 4.0,
        "description": "Deep, dark earthiness with a bohemian spirit"
    },
    {
        "name": "Musk",
        "family": ScentFamily.MUSKY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.4, 0.4, 0.5, 0.5, 0.6],
        "mood_affinities": {Mood.SENSUAL: 0.9, Mood.CONFIDENT: 0.7, Mood.MYSTERIOUS: 0.8, Mood.ROMANTIC: 0.7},
        "intensity": 3.5,
        "description": "Warm, animalic softness with an intimate allure"
    },
    {
        "name": "Amber",
        "family": ScentFamily.AMBER,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.5, 0.5, 0.5, 0.6, 0.5],
        "mood_affinities": {Mood.CONFIDENT: 0.8, Mood.SENSUAL: 0.8, Mood.ROMANTIC: 0.7, Mood.NOSTALGIC: 0.7},
        "intensity": 3.5,
        "description": "Golden, resinous warmth that radiates elegance"
    },
    {
        "name": "Benzoin",
        "family": ScentFamily.AMBER,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.5, 0.5, 0.3, 0.7, 0.5],
        "mood_affinities": {Mood.RELAXED: 0.8, Mood.CALM: 0.7, Mood.NOSTALGIC: 0.7, Mood.ROMANTIC: 0.5},
        "intensity": 2.5,
        "description": "Vanillic, balsamic warmth with a gentle sweetness"
    },
    {
        "name": "Frankincense",
        "family": ScentFamily.ORIENTAL,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.UNIVERSAL,
        "affinities": [0.8, 0.5, 0.2, 0.4, 0.4],
        "mood_affinities": {Mood.CALM: 0.8, Mood.FOCUSED: 0.8, Mood.NOSTALGIC: 0.6, Mood.MYSTERIOUS: 0.6},
        "intensity": 3.0,
        "description": "Sacred, woody resin with a meditative, spiritual lift"
    },

    # --- Eastern Base Notes ---

    {
        "name": "Oud",
        "family": ScentFamily.ORIENTAL,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.9, 0.3, 0.3, 0.2, 0.6],
        "mood_affinities": {Mood.MYSTERIOUS: 0.9, Mood.CONFIDENT: 0.8, Mood.SENSUAL: 0.8, Mood.ADVENTUROUS: 0.7},
        "intensity": 5.0,
        "description": "Dark, resinous wood with ancient, luxurious depth"
    },
    {
        "name": "Myrrh",
        "family": ScentFamily.ORIENTAL,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.7, 0.5, 0.2, 0.5, 0.5],
        "mood_affinities": {Mood.CALM: 0.7, Mood.FOCUSED: 0.6, Mood.NOSTALGIC: 0.7, Mood.MYSTERIOUS: 0.7, Mood.SENSUAL: 0.5},
        "intensity": 3.5,
        "description": "Bitter, balsamic resin with a sacred, smoky elegance"
    },
    {
        "name": "Castoreum",
        "family": ScentFamily.MUSKY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.6, 0.3, 0.4, 0.2, 0.7],
        "mood_affinities": {Mood.CONFIDENT: 0.8, Mood.SENSUAL: 0.7, Mood.MYSTERIOUS: 0.8, Mood.ADVENTUROUS: 0.5},
        "intensity": 5.0,
        "description": "Dark, animalic leather with a primal, untamed warmth"
    },
    {
        "name": "Civet",
        "family": ScentFamily.MUSKY,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.5, 0.2, 0.3, 0.3, 0.8],
        "mood_affinities": {Mood.SENSUAL: 0.9, Mood.MYSTERIOUS: 0.8, Mood.CONFIDENT: 0.6, Mood.NOSTALGIC: 0.4},
        "intensity": 5.0,
        "description": "Rich, animalic-fecal with a complex, velvety allure"
    },
    {
        "name": "Opoponax",
        "family": ScentFamily.AMBER,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.6, 0.4, 0.3, 0.6, 0.4],
        "mood_affinities": {Mood.RELAXED: 0.7, Mood.CALM: 0.6, Mood.NOSTALGIC: 0.7, Mood.SENSUAL: 0.6, Mood.ROMANTIC: 0.5},
        "intensity": 3.0,
        "description": "Sweet, balsamic resin with a warm, honeyed softness"
    },
    {
        "name": "Agarwood Smoke",
        "family": ScentFamily.ORIENTAL,
        "layer": NoteLayer.BASE,
        "tradition": ScentTradition.EASTERN,
        "affinities": [0.8, 0.2, 0.2, 0.2, 0.7],
        "mood_affinities": {Mood.MYSTERIOUS: 0.9, Mood.CALM: 0.6, Mood.FOCUSED: 0.5, Mood.CONFIDENT: 0.7, Mood.NOSTALGIC: 0.5},
        "intensity": 4.5,
        "description": "Smoky, woody incense with a meditative, transcendent depth"
    },
]


# ---------------------------------------------------------------------------
# Dedicated Tradition Libraries for Eastern & Western note selection
# ---------------------------------------------------------------------------
# At least 15 notes each across top/heart/base.

WESTERN_LIBRARY: List[Dict[str, Any]] = [
    n for n in NOTES
    if n["tradition"] == ScentTradition.WESTERN
]
"""Western-exclusive notes. At least 15 total across top/heart/base."""

EASTERN_LIBRARY: List[Dict[str, Any]] = [
    n for n in NOTES
    if n["tradition"] == ScentTradition.EASTERN
]
"""Eastern-exclusive notes. At least 15 total across top/heart/base."""

UNIVERSAL_LIBRARY: List[Dict[str, Any]] = [
    n for n in NOTES
    if n["tradition"] == ScentTradition.UNIVERSAL
]
"""Universal notes that can be used in either tradition."""


def get_notes_for_tradition(tradition: ScentTradition) -> List[Dict[str, Any]]:
    """
    Get all notes available for a given tradition (exclusive + universal).
    This is the recommended way to access notes for formulation.
    """
    if tradition == ScentTradition.WESTERN:
        return WESTERN_LIBRARY + UNIVERSAL_LIBRARY
    elif tradition == ScentTradition.EASTERN:
        return EASTERN_LIBRARY + UNIVERSAL_LIBRARY
    else:
        return NOTES  # all notes


def get_tradition_library_stats() -> Dict[str, Any]:
    """Return statistics about the tradition libraries."""
    return {
        "western_total": len(WESTERN_LIBRARY),
        "eastern_total": len(EASTERN_LIBRARY),
        "universal_total": len(UNIVERSAL_LIBRARY),
        "western_by_layer": {
            layer.value: len([n for n in WESTERN_LIBRARY if n["layer"] == layer])
            for layer in NoteLayer
        },
        "eastern_by_layer": {
            layer.value: len([n for n in EASTERN_LIBRARY if n["layer"] == layer])
            for layer in NoteLayer
        },
    }


# ---------------------------------------------------------------------------
# Convenience accessors
# ---------------------------------------------------------------------------

def get_notes_by_layer(layer: NoteLayer) -> List[Dict[str, Any]]:
    """Get all notes belonging to a specific layer."""
    return [n for n in NOTES if n["layer"] == layer]


def get_notes_by_tradition(tradition: ScentTradition) -> List[Dict[str, Any]]:
    """Get all notes belonging to a specific tradition."""
    return [n for n in NOTES if n["tradition"] == tradition]


def get_notes_by_layer_and_tradition(
    layer: NoteLayer,
    tradition: ScentTradition,
) -> List[Dict[str, Any]]:
    """
    Get notes for a specific layer that match a scent tradition.
    Includes UNIVERSAL notes in both traditions.
    Uses the dedicated libraries for fast lookup.
    """
    if tradition == ScentTradition.EASTERN:
        pool = EASTERN_LIBRARY + UNIVERSAL_LIBRARY
    elif tradition == ScentTradition.WESTERN:
        pool = WESTERN_LIBRARY + UNIVERSAL_LIBRARY
    else:
        return get_notes_by_layer(layer)
    return [n for n in pool if n["layer"] == layer]


def get_note(name: str) -> Dict[str, Any]:
    """Get a single note by name (case-insensitive)."""
    matches = [n for n in NOTES if n["name"].lower() == name.lower()]
    return matches[0] if matches else {}


def get_note_names() -> List[str]:
    """Get all note names."""
    return [n["name"] for n in NOTES]


def get_note_names_by_tradition(tradition: ScentTradition) -> List[str]:
    """Get note names filtered by tradition (includes universal)."""
    return [
        n["name"] for n in NOTES
        if n["tradition"] == tradition or n["tradition"] == ScentTradition.UNIVERSAL
    ]


def get_archetype_names() -> List[str]:
    """Get unique personality archetype labels."""
    return list(set(n.get("archetype", "Balanced") for n in NOTES))


# Early sanity check
if __name__ == "__main__":
    print(f"Loaded {len(NOTES)} notes in the database")
    for layer in NoteLayer:
        layer_notes = get_notes_by_layer(layer)
        e_notes = [n for n in layer_notes if n["tradition"] == ScentTradition.EASTERN]
        w_notes = [n for n in layer_notes if n["tradition"] == ScentTradition.WESTERN]
        u_notes = [n for n in layer_notes if n["tradition"] == ScentTradition.UNIVERSAL]
        print(f"\n  {layer.value}: {len(layer_notes)} total "
              f"(W:{len(w_notes)}, E:{len(e_notes)}, U:{len(u_notes)})")
        print(f"    Western: {[n['name'] for n in w_notes]}")
        print(f"    Eastern: {[n['name'] for n in e_notes]}")
        print(f"    Universal: {[n['name'] for n in u_notes]}")

    print(f"\nTotal unique notes: {len(NOTES)}")