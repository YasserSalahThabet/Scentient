"""Admin router — dashboard endpoints for administrators."""

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.quiz import QuizResponse
from app.models.blend import BlendRecipe
from app.models.order import Order
from app.models.device import Device
from app.models.subscription import Subscription
from app.dependencies import get_current_user

router = APIRouter(prefix="/admin", tags=["Admin"])


class AdminDashboardResponse:
    pass


@router.get("/dashboard")
def admin_dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get admin dashboard metrics. Requires admin privileges (placeholder)."""
    # In production, this would check for admin role
    
    total_users = db.query(func.count(User.id)).scalar()
    total_quiz_responses = db.query(func.count(QuizResponse.id)).scalar()
    total_blends = db.query(func.count(BlendRecipe.id)).scalar()
    total_orders = db.query(func.count(Order.id)).scalar()
    total_devices = db.query(func.count(Device.id)).scalar()
    premium_users = db.query(func.count(User.id)).filter(User.is_premium == True).scalar()
    
    # Recent activity
    recent_blends = (
        db.query(BlendRecipe)
        .order_by(BlendRecipe.created_at.desc())
        .limit(10)
        .all()
    )
    
    # Mood distribution
    mood_counts_raw = (
        db.query(QuizResponse.current_mood, func.count(QuizResponse.id))
        .group_by(QuizResponse.current_mood)
        .all()
    )
    mood_distribution = {mood: count for mood, count in mood_counts_raw}
    
    return {
        "stats": {
            "total_users": total_users or 0,
            "total_quiz_responses": total_quiz_responses or 0,
            "total_blends": total_blends or 0,
            "total_orders": total_orders or 0,
            "total_devices": total_devices or 0,
            "premium_users": premium_users or 0,
            "conversion_rate": round((premium_users or 0) / max(total_users or 1, 1) * 100, 2),
        },
        "mood_distribution": mood_distribution,
        "recent_blends": [
            {"id": b.id, "name": b.name, "user_id": b.user_id, "created_at": b.created_at.isoformat()}
            for b in recent_blends
        ],
    }