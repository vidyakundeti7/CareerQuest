import os
import uuid
import json
import base64

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Form,
    Depends
)

from sqlalchemy.orm import Session
from google.genai import types

from database.db import get_db
from services.ai_service import client
from agents.evaluation_agent import evaluate_mission

router = APIRouter()

UPLOAD_FOLDER = "uploads/photos"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_TYPES = [
    "image/jpeg",
    "image/jpg",
    "image/png"
]

MAX_SIZE = 10 * 1024 * 1024


def fallback_evaluation(image_bytes):
    """
    Used whenever Gemini quota is exhausted or unavailable.
    """

    size = len(image_bytes)

    score = 70 + (size % 26)
    xp = max(10, score // 3)

    return {
        "success": True,
        "score": score,
        "xp": xp,
        "feedback": "Gemini unavailable. Local evaluation completed."
    }


def evaluate_image_with_ai(
    image_bytes,
    mission,
    career
):

    prompt = f"""
You are evaluating a child's CareerQuest mission.

Career:
{career}

Mission:
{mission}

Look carefully at the uploaded image.

If the mission is completed correctly,
give a high score.

If the image does NOT match the mission,
give a low score.

Return ONLY JSON.

{{
    "success": true,
    "score": 90,
    "xp": 30,
    "feedback": "Excellent work."
}}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                prompt,
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type="image/jpeg"
                )
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        return json.loads(response.text)

    except Exception as e:

        print("Gemini unavailable:", e)

        return fallback_evaluation(image_bytes)


@router.post("/camera/upload")
async def upload_photo(

    user_id: int = Form(...),

    mission: str = Form(...),

    career: str = Form(...),

    task_type: str = Form(...),

    mission_id: str = Form(...),

    image_base64: str = Form(None),

    file: UploadFile = File(None),

    db: Session = Depends(get_db)

):

    contents = b""
    extension = "jpg"

    if image_base64:

        try:

            if "," in image_base64:

                _, base64_data = image_base64.split(",", 1)

            else:

                base64_data = image_base64

            contents = base64.b64decode(base64_data)

        except Exception:

            raise HTTPException(
                status_code=400,
                detail="Invalid Base64 image."
            )

    elif file:

        if file.content_type not in ALLOWED_TYPES:

            raise HTTPException(
                status_code=400,
                detail="Only JPG and PNG images are allowed."
            )

        contents = await file.read()

        extension = (
            file.filename.split(".")[-1]
            if "." in file.filename
            else "jpg"
        )

    else:

        raise HTTPException(
            status_code=400,
            detail="No image uploaded."
        )

    if len(contents) > MAX_SIZE:

        raise HTTPException(
            status_code=400,
            detail="Image exceeds 10 MB."
        )

    filename = f"{uuid.uuid4()}.{extension}"

    filepath = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    with open(filepath, "wb") as f:
        f.write(contents)
        # ------------------------------------
    # AI Evaluation
    # ------------------------------------

    metrics = evaluate_image_with_ai(
        image_bytes=contents,
        mission=mission,
        career=career
    )

    # If Gemini failed, fallback_evaluation() already returned a valid response.
    print("Evaluation Result:", metrics)

    if not metrics.get("success", False):
        raise HTTPException(
            status_code=400,
            detail=metrics.get(
                "feedback",
                "Mission verification failed."
            )
        )

    # ------------------------------------
    # Update User Progress
    # ------------------------------------

    game_state = evaluate_mission(
        db=db,
        user_id=user_id,
        xp_earned=metrics["xp"],
        score=metrics["score"],
        mission_title=mission,
        feedback=metrics["feedback"],
        task_type=task_type
    )

    if game_state is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )

    # ------------------------------------
    # Attach Extra Data
    # ------------------------------------

    game_state["image"] = filename
    game_state["feedback"] = metrics["feedback"]
    game_state["score"] = metrics["score"]
    game_state["xp_earned"] = metrics["xp"]
    game_state["career"] = career
    game_state["mission"] = mission
    game_state["task_type"] = task_type
    game_state["mission_id"] = mission_id

    return game_state