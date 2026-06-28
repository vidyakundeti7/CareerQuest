from datetime import datetime

from sqlalchemy.orm import Session

from database.user_model import (
    get_user,
    update_user
)

from database.game_result_model import (
    create_game_result
)

from agents.progress_agent import (
    calculate_progress
)


def evaluate_mission(
    db: Session,
    user_id: int,
    xp_earned: int,
    score: int,
    mission_title="Mission Completed",
    feedback="",
    task_type="virtual"
):

    user = get_user(
        db,
        user_id
    )

    if not user:
        return None

    old_level = user.level

    total_xp = user.xp + xp_earned

    progress = calculate_progress(
        total_xp
    )

    update_user(
        db,
        user_id,
        {
            "xp": total_xp,
            "missions": user.missions + 1,
            "level": progress["level"],
            "badge": progress["badge"]
        }
    )

    create_game_result(
        db,
        {
            "user_id": user_id,
            "mission_title": mission_title,
            "score": score,
            "xp_earned": xp_earned,
            "feedback": feedback,
            "completed": "Yes",
            "completed_at": datetime.now().isoformat()
        }
    )

    return {
        "mission_completed": True,
        "score": score,
        "xp_earned": xp_earned,
        "total_xp": total_xp,
        "level": progress["level"],
        "missions": user.missions + 1,
        "streak": user.streak,
        "badge": progress["badge"],
        "progress_percentage": progress["progress_percentage"],
        "xp_to_next_level": progress["xp_to_next_level"],
        "achievement_unlocked": progress["level"] > old_level
    }