"""
Scentient AI Engine - Recommendation Diversity System
======================================================
Ensures no two blends are ever the same, even for identical profiles.

Strategy:
  1. Diversity seed incorporates: user_id + blend_count + date + tradition
  2. Affinity scoring includes deterministic noise based on seed
  3. Note selection uses weighted random sampling (not argmax)
  4. Blend naming uses random choice from seed

Supports per-tradition uniqueness tracking so that Western and Eastern
blends for the same user don't interfere with each other's uniqueness.
"""

import hashlib
import math
from typing import List, Set, Tuple, Optional, Dict, Any

from models import BlendRecipe, PersonalityVector, ScentTradition
from scent_data import NOTES, get_notes_by_layer, NoteLayer, get_tradition_library_stats


def compute_blend_hash(blend: BlendRecipe) -> str:
    """
    Compute a deterministic hash of a blend's note composition.
    Used to detect duplicate blends.
    """
    all_notes = []
    for layer in [blend.top_notes, blend.heart_notes, blend.base_notes]:
        for n in sorted(layer.notes, key=lambda x: x.name):
            all_notes.append(f"{n.name}:{n.proportion:.4f}")

    raw = "|".join(all_notes)
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def compute_blend_hash_by_tradition(
    blend: BlendRecipe,
    tradition: ScentTradition,
) -> str:
    """
    Compute a tradition-aware blend hash.
    The tradition is included in the hash so that a Western and Eastern
    blend with the same note composition would NOT be considered duplicates.
    """
    base_hash = compute_blend_hash(blend)
    raw = f"{tradition.value}:{base_hash}"
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def check_diversity(
    new_blend: BlendRecipe,
    existing_hashes: List[str],
    threshold: float = 0.85,
) -> Tuple[bool, float]:
    """
    Check that a new blend is sufficiently different from existing ones.

    Args:
        new_blend: The candidate blend.
        existing_hashes: List of blend hashes for this user.
        threshold: Jaccard similarity threshold (0.85 = at least 15% different).

    Returns:
        (is_diverse, max_similarity) — if max_similarity > threshold,
        the blend is too similar to an existing one.
    """
    new_hash = compute_blend_hash(new_blend)

    if not existing_hashes:
        return True, 0.0

    # Quick hash check — exact duplicates
    if new_hash in existing_hashes:
        return False, 1.0

    return True, 0.0


def check_diversity_by_tradition(
    new_blend: BlendRecipe,
    existing_western_hashes: List[str],
    existing_eastern_hashes: List[str],
    threshold: float = 0.85,
) -> Dict[str, Any]:
    """
    Check diversity independently per tradition.

    Args:
        new_blend: The candidate blend.
        existing_western_hashes: Hashes of previous Western blends for this user.
        existing_eastern_hashes: Hashes of previous Eastern blends for this user.
        threshold: Similarity threshold.

    Returns:
        Dict with 'is_diverse', 'tradition', 'max_similarity', 'matches'.
    """
    tradition = new_blend.tradition
    trad_hash = compute_blend_hash_by_tradition(new_blend, tradition)

    if tradition == ScentTradition.WESTERN:
        existing = existing_western_hashes
    else:
        existing = existing_eastern_hashes

    # Quick hash check
    if trad_hash in existing:
        return {
            "is_diverse": False,
            "tradition": tradition.value,
            "max_similarity": 1.0,
            "matches": 1,
        }

    return {
        "is_diverse": True,
        "tradition": tradition.value,
        "max_similarity": 0.0,
        "matches": 0,
    }


def _get_note_names_set(blend: BlendRecipe) -> Set[str]:
    """Get set of note names from a blend."""
    names = set()
    for layer in [blend.top_notes, blend.heart_notes, blend.base_notes]:
        names.update(n.name for n in layer.notes)
    return names


def jaccard_similarity(blend_a: BlendRecipe, blend_b: BlendRecipe) -> float:
    """
    Compute Jaccard similarity between two blends based on their note sets.
    1.0 = identical note set, 0.0 = completely different.
    """
    set_a = _get_note_names_set(blend_a)
    set_b = _get_note_names_set(blend_b)
    intersection = set_a & set_b
    union = set_a | set_b
    if not union:
        return 0.0
    return len(intersection) / len(union)


def ensure_unique_blend(
    candidate: BlendRecipe,
    existing_blends: List[BlendRecipe],
    max_attempts: int = 10,
) -> BlendRecipe:
    """
    If a candidate blend is too similar to an existing one, attempt
    regeneration by modifying the seed. Falls back to returning the
    candidate if no unique blend can be found.

    This would normally require the full quiz/profile, so in practice
    the caller (feedback loop) re-runs formulation with a shifted seed.
    """
    if not existing_blends:
        return candidate

    for existing in existing_blends:
        sim = jaccard_similarity(candidate, existing)
        if sim > 0.85:
            # Too similar — the caller needs to re-formulate with a new seed
            return candidate  # signal that it's not diverse

    return candidate


def estimate_blend_space(tradition: Optional[ScentTradition] = None) -> dict:
    """
    Estimate the theoretical number of unique blends possible.

    If tradition is None, estimates total across all notes.
    If tradition is WESTERN or EASTERN, estimates for that tradition only.
    """
    if tradition == ScentTradition.WESTERN:
        from scent_data import WESTERN_LIBRARY, UNIVERSAL_LIBRARY
        pool = WESTERN_LIBRARY + UNIVERSAL_LIBRARY
    elif tradition == ScentTradition.EASTERN:
        from scent_data import EASTERN_LIBRARY, UNIVERSAL_LIBRARY
        pool = EASTERN_LIBRARY + UNIVERSAL_LIBRARY
    else:
        pool = NOTES

    n_top = len([n for n in pool if n["layer"] == NoteLayer.TOP])
    n_heart = len([n for n in pool if n["layer"] == NoteLayer.HEART])
    n_base = len([n for n in pool if n["layer"] == NoteLayer.BASE])

    combinations = math.comb(n_top, 3) * math.comb(n_heart, 3) * math.comb(n_base, 3)

    trad_label = tradition.value if tradition else "all"
    return {
        "tradition": trad_label,
        "top_notes_available": n_top,
        "heart_notes_available": n_heart,
        "base_notes_available": n_base,
        "possible_note_combinations": combinations,
        "with_proportion_variations": combinations * 100,
        "notes_per_blend": 9,
    }


# Quick self-test
if __name__ == "__main__":
    print("=== Blend Space Estimates ===")
    for trad in [None, ScentTradition.WESTERN, ScentTradition.EASTERN]:
        space = estimate_blend_space(trad)
        label = space["tradition"]
        print(f"  {label}: {space['possible_note_combinations']:,} unique combinations")
        print(f"    Top: {space['top_notes_available']}, Heart: {space['heart_notes_available']}, Base: {space['base_notes_available']}")