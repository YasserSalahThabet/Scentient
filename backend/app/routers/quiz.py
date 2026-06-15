"""Quiz router — submit quiz responses and get personalized blends.

Now supports dual-blend generation (Eastern + Western traditions).
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.quiz import QuizResponse
from app.models.blend import BlendRecipe
from app.schemas.quiz import (
    QuizSubmissionRequest, QuizSubmissionResponse,
    BlendRecipeResponse, NoteLayer, Note,
    QuizResponseSummary, DualBlendResponse,
)
from app.dependencies import get_current_user
from app.services.profiling import profiling_service

router = APIRouter(prefix="/quiz", tags=["Quiz"])


def _serialize_notes(note_layer) -> dict:
    """Handle both dict and NoteLayer objects."""
    if isinstance(note_layer, dict):
        return note_layer
    return note_layer.model_dump() if hasattr(note_layer, "model_dump") else note_layer


def _blend_to_response(blend: BlendRecipe) -> BlendRecipeResponse:
    """Convert a BlendRecipe ORM model to a response schema."""
    return BlendRecipeResponse(
        id=blend.id,
        user_id=blend.user_id,
        quiz_response_id=blend.quiz_response_id,
        name=blend.name,
        description=blend.description,
        top_notes=NoteLayer(notes=[Note(**n) for n in blend.top_notes["notes"]]),
        heart_notes=NoteLayer(notes=[Note(**n) for n in blend.heart_notes["notes"]]),
        base_notes=NoteLayer(notes=[Note(**n) for n in blend.base_notes["notes"]]),
        intensity=blend.intensity,
        occasion=blend.occasion,
        season=blend.season,
        tradition=blend.tradition,
        personality_label=blend.personality_label,
        rating=blend.rating,
        is_favorite=bool(blend.is_favorite),
        created_at=blend.created_at,
    )


def _make_blend(blend_data: dict, user_id: str, quiz_id: str, db: Session) -> BlendRecipe:
    """Create and persist a BlendRecipe from engine output dict."""
    blend = BlendRecipe(
        user_id=user_id,
        quiz_response_id=quiz_id,
        name=blend_data["name"],
        description=blend_data.get("description"),
        top_notes=_serialize_notes(blend_data["top_notes"]),
        heart_notes=_serialize_notes(blend_data["heart_notes"]),
        base_notes=_serialize_notes(blend_data["base_notes"]),
        intensity=blend_data["intensity"],
        occasion=blend_data.get("occasion"),
        season=blend_data.get("season"),
        tradition=blend_data.get("tradition", "western"),
        personality_label=blend_data.get("personality_label"),
    )
    db.add(blend)
    db.flush()
    return blend


@router.post("/submit", response_model=QuizSubmissionResponse, status_code=status.HTTP_201_CREATED)
def submit_quiz(
    quiz_data: QuizSubmissionRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Submit quiz answers and receive a personalized AI-generated blend.

    The quiz data is:
    1. Stored in the database
    2. Sent to the AI profiling engine
    3. Returns unique blend recipe(s)
    4. Persisted in the database

    If tradition_preference is "both" or "no_preference", a DualBlendResponse
    with both Eastern and Western blends is returned.
    Otherwise, a single BlendRecipeResponse is returned.
    """
    # 1. Store quiz response in DB
    quiz = QuizResponse(
        user_id=current_user.id,
        openness=quiz_data.big_five.openness,
        conscientiousness=quiz_data.big_five.conscientiousness,
        extraversion=quiz_data.big_five.extraversion,
        agreeableness=quiz_data.big_five.agreeableness,
        neuroticism=quiz_data.big_five.neuroticism,
        current_mood=quiz_data.current_mood,
        liked_scent_families=quiz_data.scent_preferences.liked_scent_families,
        disliked_scent_families=quiz_data.scent_preferences.disliked_scent_families,
        intensity_preference=quiz_data.scent_preferences.intensity_preference,
        age_group=quiz_data.lifestyle.age_group,
        gender=quiz_data.lifestyle.gender,
        primary_occasion=quiz_data.lifestyle.primary_occasion,
        season=quiz_data.lifestyle.season,
        fragrance_experience=quiz_data.lifestyle.fragrance_experience,
        allergies=quiz_data.lifestyle.allergies,
    )
    db.add(quiz)
    db.flush()  # Get quiz.id without committing yet

    tradition_pref = quiz_data.scent_preferences.tradition_preference.lower()
    is_dual = tradition_pref in ("both", "no_preference")

    quiz_summary = QuizResponseSummary(
        id=quiz.id,
        current_mood=quiz.current_mood,
        created_at=quiz.created_at,
    )

    if is_dual:
        # --- Dual blend path ---
        dual_data = profiling_service.profile_and_formulate_dual(quiz_data, current_user.id)

        personality_label = dual_data.get("personality_label", "")
        quiz.personality_label = personality_label
        quiz.personality_vector = dual_data.get("personality_vector", {})

        # Persist both blends
        w_blend = _make_blend(dual_data["western_blend"], current_user.id, quiz.id, db)
        e_blend = _make_blend(dual_data["eastern_blend"], current_user.id, quiz.id, db)
        db.commit()
        db.refresh(w_blend)
        db.refresh(e_blend)

        return QuizSubmissionResponse(
            quiz_response=quiz_summary,
            dual_blend=DualBlendResponse(
                western_blend=_blend_to_response(w_blend),
                eastern_blend=_blend_to_response(e_blend),
                personality_label=personality_label,
            ),
        )

    else:
        # --- Single blend path ---
        blend_data = profiling_service.profile_and_formulate(quiz_data, current_user.id)

        personality_label = blend_data.get("personality_label", "")
        quiz.personality_label = personality_label
        quiz.personality_vector = blend_data.get("personality_vector", {})

        blend = _make_blend(blend_data, current_user.id, quiz.id, db)
        db.commit()
        db.refresh(blend)

        return QuizSubmissionResponse(
            quiz_response=quiz_summary,
            blend=_blend_to_response(blend),
        )


@router.get("/responses", response_model=list[QuizResponseSummary])
def list_quiz_responses(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """List all quiz responses for the current user."""
    responses = (
        db.query(QuizResponse)
        .filter(QuizResponse.user_id == current_user.id)
        .order_by(QuizResponse.created_at.desc())
        .all()
    )
    return [
        QuizResponseSummary(
            id=r.id,
            current_mood=r.current_mood,
            personality_label=r.personality_label,
            created_at=r.created_at,
        )
        for r in responses
    ]


@router.get("/responses/{quiz_id}", response_model=QuizSubmissionResponse)
def get_quiz_response(
    quiz_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get a specific quiz response with its blend(s)."""
    quiz = (
        db.query(QuizResponse)
        .filter(QuizResponse.id == quiz_id, QuizResponse.user_id == current_user.id)
        .first()
    )
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz response not found")

    blends = (
        db.query(BlendRecipe)
        .filter(BlendRecipe.quiz_response_id == quiz_id)
        .all()
    )

    quiz_summary = QuizResponseSummary(
        id=quiz.id,
        current_mood=quiz.current_mood,
        personality_label=quiz.personality_label,
        created_at=quiz.created_at,
    )

    if len(blends) >= 2:
        western = next((b for b in blends if b.tradition == "western"), blends[0])
        eastern = next((b for b in blends if b.tradition == "eastern"), blends[-1])
        return QuizSubmissionResponse(
            quiz_response=quiz_summary,
            dual_blend=DualBlendResponse(
                western_blend=_blend_to_response(western),
                eastern_blend=_blend_to_response(eastern),
                personality_label=quiz.personality_label,
            ),
        )
    elif len(blends) == 1:
        return QuizSubmissionResponse(
            quiz_response=quiz_summary,
            blend=_blend_to_response(blends[0]),
        )
    else:
        return QuizSubmissionResponse(quiz_response=quiz_summary)
