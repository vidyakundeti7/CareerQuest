from pydantic import BaseModel
from typing import List


class RecommendationResponse(BaseModel):
    user_id: int
    name: str
    age: int
    current_career: str
    recommendations: List[str]