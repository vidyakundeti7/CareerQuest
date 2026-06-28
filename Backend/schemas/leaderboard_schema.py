from pydantic import BaseModel
from typing import List


class LeaderboardUser(BaseModel):
    rank: int
    id: int
    name: str
    age: int
    xp: int
    level: int
    missions: int
    badge: str


class LeaderboardResponse(BaseModel):
    total_users: int
    leaderboard: List[LeaderboardUser]