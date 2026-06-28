from pydantic import BaseModel
from typing import List


class HistoryItem(BaseModel):
    mission_title: str
    score: int
    xp_earned: int
    feedback: str
    completed: str
    completed_at: str


class HistoryResponse(BaseModel):
    user_id: int
    total_missions: int
    history: List[HistoryItem]