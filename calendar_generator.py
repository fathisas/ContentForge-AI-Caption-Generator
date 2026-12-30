
import json
import re
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. API CONFIGURATION
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-3.5-flash-lite"

CALENDAR_FILE = Path(__file__).parent / "calendar.json"


# ==========================================
# 2. PARSE AND VALIDATE JSON
# ==========================================

def parse_and_validate(response_text):
    """
    Parse and validate the AI-generated JSON calendar.
    """

    if not isinstance(response_text, str) or not response_text.strip():
        raise ValueError("AI response is empty.")

    response_text = response_text.strip()

    # Remove Markdown code fences
    response_text = re.sub(
        r"^```(?:json)?\s*", "", response_text, flags=re.IGNORECASE
    )

    response_text = re.sub(r"\s*```$", "", response_text)

    try:
        calendar = json.loads(response_text)

    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON format: {error}")

    if not isinstance(calendar, list):
        raise ValueError("Calendar must be a JSON array.")

    if not calendar:
        raise ValueError("Calendar cannot be empty.")

    required_keys = [
        "day",
        "type",
        "topic",
        "text",
        "hashtags"
    ]

    for index, item in enumerate(calendar, start=1):

        if not isinstance(item, dict):
            raise ValueError(
                f"Item {index} must be a JSON object."
            )

        # Check required fields
        for key in required_keys:

            if key not in item:
                raise ValueError(
                    f"Item {index} is missing required key: {key}"
                )

        # Validate text fields
        for key in ["day", "type", "topic", "text"]:

            if not isinstance(item[key], str) or not item[key].strip():

                raise ValueError(
                    f"Item {index}: '{key}' must be a non-empty string."
                )

        # Validate hashtags
        if not isinstance(item["hashtags"], list):

            raise ValueError(
                f"Item {index}: hashtags must be a list."
            )

        if not all(
            isinstance(tag, str)
            for tag in item["hashtags"]
        ):

            raise ValueError(
                f"Item {index}: every hashtag must be a string."
            )

    return calendar


# ==========================================
# 3. GENERATE WEEKLY CONTENT CALENDAR
# ==========================================

def generate_calendar(topics, days):
    """
    Generate a weekly content calendar using Gemini.
    Retries up to two times if generation or validation fails.
    """

    if not API_KEY:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    if not isinstance(topics, list) or not isinstance(days, list):
        raise ValueError("Topics and days must be lists.")

    if not topics or not days:
        raise ValueError("Topics and days cannot be empty.")

    if len(topics) != len(days):
        raise ValueError(
            "Topics and days must have the same length."
        )

    if not all(isinstance(topic, str) and topic.strip() for topic in topics):
        raise ValueError("Every topic must be a non-empty string.")

    if not all(isinstance(day, str) and day.strip() for day in days):
        raise ValueError("Every day must be a non-empty string.")

    client = genai.Client(api_key=API_KEY)

    prompt = f"""
You are ContentForge, a professional AI social media
content calendar generator.

Create exactly one social media post for each requested day.

Requested days and topics:
{list(zip(days, topics))}

Return ONLY a valid JSON array.

Each item must follow this exact schema:

{{
    "day": "Monday",
    "type": "caption",
    "topic": "Artificial Intelligence",
    "text": "Explore the exciting world of AI!",
    "hashtags": ["#AI", "#Technology"]
}}

Requirements:

1. Generate exactly {len(days)} items.
2. Use the requested day and topic for each item.
3. Include all five required fields.
4. The type should describe the content type.
5. Write engaging and original social media content.
6. Hashtags must be a JSON array of strings.
7. Return only valid JSON.
8. Do not include Markdown code fences.
9. Do not include explanations outside the JSON.
"""

    # Maximum 3 attempts: first attempt + 2 retries
    for attempt in range(3):

        response_text = ""

        try:

            print(
                f"\nGenerating calendar... Attempt {attempt + 1}/3"
            )

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            response_text = response.text or ""

            # Parse and validate response
            calendar = parse_and_validate(response_text)

            # Check number of generated days
            if len(calendar) != len(days):

                raise ValueError(
                    f"Expected {len(days)} items, "
                    f"but received {len(calendar)}."
                )

            print("\nCalendar generated successfully!")

            return calendar

        except Exception as error:

            print(
                f"\nAttempt {attempt + 1} failed: {error}"
            )

            if attempt < 2:

                # Wait longer for temporary API errors
                if (
                    "503" in str(error)
                    or "UNAVAILABLE" in str(error)
                    or "429" in str(error)
                ):

                    wait_time = 5 * (attempt + 1)

                    print(
                        f"Gemini is temporarily busy. "
                        f"Waiting {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                # Ask Gemini to correct malformed output
                prompt = f"""
Your previous response was invalid or unsuccessful.

Previous response:
{response_text}

Error:
{error}

Please try again and generate the complete content calendar.

Return ONLY a valid JSON array.

Generate exactly {len(days)} items.

Every item must contain these five fields:
day, type, topic, text, hashtags.

The hashtags field must be a JSON array of strings.

Do not include Markdown code fences or explanations.
"""

    raise ValueError(
        "Calendar generation failed after 3 attempts. "
        "Please try again later."
    )


# ==========================================
# 4. SAVE CALENDAR TO JSON FILE
# ==========================================

def save_calendar(calendar):
    """
    Save the generated calendar to calendar.json.
    """

    try:

        # Validate before saving
        validated_calendar = parse_and_validate(
            json.dumps(calendar)
        )

        with CALENDAR_FILE.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                validated_calendar,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(
            "\nCalendar saved successfully to calendar.json!"
        )

    except (OSError, ValueError) as error:

        print(f"\nUnable to save calendar: {error}")


# ==========================================
# 5. LOAD SAVED CALENDAR
# ==========================================

def load_calendar():
    """
    Load the saved calendar from calendar.json.
    """

    try:

        if not CALENDAR_FILE.exists():
            return []

        with CALENDAR_FILE.open(
            "r",
            encoding="utf-8"
        ) as file:

            calendar = json.load(file)

        return parse_and_validate(
            json.dumps(calendar)
        )

    except (OSError, json.JSONDecodeError, ValueError) as error:

        print(f"\nUnable to load calendar: {error}")

        return []


# ==========================================
# 6. VIEW CALENDAR IN TABLE FORMAT
# ==========================================

def view_calendar():
    """
    Display the saved weekly calendar.
    """

    calendar = load_calendar()

    if not calendar:

        print("\nNo saved calendar available.")

        return

    print("\n")
    print("=" * 100)

    print(
        " " * 25
        + "CONTENTFORGE WEEKLY CONTENT CALENDAR"
    )

    print("=" * 100)

    for item in calendar:

        print(f"\nDay       : {item['day']}")
        print(f"Type      : {item['type']}")
        print(f"Topic     : {item['topic']}")
        print(f"Content   : {item['text']}")
        print(
            f"Hashtags  : {' '.join(item['hashtags'])}"
        )

        print("-" * 100)

    print("\nTotal calendar entries:", len(calendar))


# ==========================================
# 7. REGENERATE A SPECIFIC DAY
# ==========================================

def regenerate_day(day):
    """
    Regenerate only the selected day's content.
    Keep all other calendar entries unchanged.
    """

    calendar = load_calendar()

    if not calendar:

        print("\nNo saved calendar available.")

        return

    selected_item = next(
        (
            item for item in calendar
            if item["day"].lower() == day.lower()
        ),
        None
    )

    if selected_item is None:

        print(f"\nNo calendar entry found for {day}.")

        return

    print(f"\nRegenerating content for {day}...")

    new_calendar = generate_calendar(
        [selected_item["topic"]],
        [selected_item["day"]]
    )

    updated_calendar = []

    for item in calendar:

        if item["day"].lower() == day.lower():

            updated_calendar.append(new_calendar[0])

        else:

            updated_calendar.append(item)

    save_calendar(updated_calendar)

    print(
        f"\n{day} content regenerated successfully!"
    )


# ==========================================
# 8. TEST CALENDAR GENERATOR
# ==========================================

if __name__ == "__main__":

    print("=" * 50)

    print(
        "       CONTENTFORGE WEEKLY CALENDAR"
    )

    print("=" * 50)

    sample_days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    sample_topics = [
        "Artificial Intelligence",
        "Learning Python",
        "Cybersecurity",
        "Digital Marketing",
        "Machine Learning",
        "Sri Lankan Tourism",
        "Technology Trends"
    ]

    try:

        generated_calendar = generate_calendar(
            sample_topics,
            sample_days
        )

        save_calendar(generated_calendar)

        print("\nGenerated Calendar:")

        view_calendar()

    except Exception as error:

        print(
            f"\nCalendar generation error: {error}"
        )
