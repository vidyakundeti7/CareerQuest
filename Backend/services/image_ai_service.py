import json

from google.genai import types

from services.ai_service import client


def evaluate_image(
    image_bytes: bytes,
    mission: str,
    career: str
):
    """
    Uses Gemini Vision to evaluate whether the uploaded
    image satisfies the given mission.
    """

    image = types.Part.from_bytes(
        data=image_bytes,
        mime_type="image/jpeg"
    )

    prompt = f"""
You are an AI judge for CareerQuest.

Career:
{career}

Mission:
{mission}

Look carefully at the uploaded image.

Evaluate ONLY whether the child completed this mission.

Return ONLY JSON.

{{
  "completed": true,
  "score": 95,
  "xp": 30,
  "feedback": "Excellent work! The mission has been completed correctly."
}}

Rules:

- Score must be between 0 and 100.
- XP must be between 0 and 30.
- If the mission is NOT completed:
    completed = false
    score <= 40
    xp = 0
    feedback should explain why.

- If the mission IS completed:
    completed = true
    score >= 80
    xp = 30
    feedback should praise the child.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                prompt,
                image
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.2
            )
        )

        return json.loads(response.text)

    except Exception as e:

        print("Gemini Vision Error:", e)

        return {
            "completed": False,
            "score": 0,
            "xp": 0,
            "feedback": "Unable to evaluate the image at the moment."
        }