from pydantic import BaseModel
from typing import List


class Achievement(BaseModel):
    title: str
    icon: str


class AchievementResponse(BaseModel):
    user_id: int
    name: str
    totalAchievements: int
    achievements: List[Achievement]