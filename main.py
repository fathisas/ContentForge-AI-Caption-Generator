
import os
import time

from dotenv import load_dotenv
from google import genai

from prompts import (
    caption_template,
    tweet_template,
    blog_outline_template
)

from content_history import ContentHistory

from calendar_generator import (
    generate_calendar,
    save_calendar,
    view_calendar,
    regenerate_day
)


# ==========================================
# 1. LOAD API CONFIGURATION
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

history = ContentHistory()

client = genai.Client(api_key=API_KEY) if API_KEY else None

last_request = None


# ==========================================
# 2. GENERATE AI CONTENT
# ==========================================

def generate_content(prompt):

    if not API_KEY or not client:
        print("\nError: Gemini API key not found.")
        print("Please check your .env file.")
        return None

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            print("The AI returned an empty response.")
            return None

        return response.text.strip()

    except Exception as error:

        print("\nUnable to generate content.")
        print("Please check your API key and internet connection.")
        print(f"Error type: {type(error).__name__}")

        return None


# ==========================================
# 3. GENERATE AND SAVE CONTENT HISTORY
# ==========================================

def generate_and_save(content_type, topic, prompt):

    print("\nGenerating content...\n")

    output = generate_content(prompt)

    if output:

        print("\n========== GENERATED CONTENT ==========\n")
        print(output)
        print("\n=======================================\n")

        history.add_entry(
            content_type,
            topic,
            output
        )

        history.save_history()

        return output

    return None


# ==========================================
# 4. REGENERATE PREVIOUS CONTENT
# ==========================================

def regenerate_content():

    global last_request

    if not last_request:

        print("\nNo previous generation available.")
        return

    print("\nRegenerating your previous content...")

    adjusted_prompt = (
        last_request["prompt"]
        + "\n\nGenerate a noticeably different version. "
        "Make it shorter and avoid repeating the previous wording."
    )

    output = generate_and_save(
        last_request["type"] + " (Regenerated)",
        last_request["topic"],
        adjusted_prompt
    )

    if output:

        print("Regeneration completed successfully!")

        last_request["prompt"] = adjusted_prompt

    time.sleep(1)


# ==========================================
# 5. GENERATE WEEKLY CONTENT CALENDAR
# ==========================================

def create_weekly_calendar():

    print("\n========== WEEKLY CONTENT CALENDAR ==========")

    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    topics = []

    print("\nEnter one topic for each day.")

    for day in days:

        while True:

            topic = input(f"{day} topic: ").strip()

            if topic:
                topics.append(topic)
                break

            print("Please enter a valid topic.")

    try:

        print("\nGenerating your weekly content calendar...")

        calendar = generate_calendar(
            topics,
            days
        )

        save_calendar(calendar)

        print("\nYour weekly calendar is ready!")

        view_calendar()

    except Exception as error:

        print("\nUnable to generate the weekly calendar.")
        print(f"Error: {error}")


# ==========================================
# 6. VIEW SAVED CONTENT CALENDAR
# ==========================================

def open_saved_calendar():

    print("\nOpening saved content calendar...")

    view_calendar()


# ==========================================
# 7. REGENERATE A SPECIFIC DAY
# ==========================================

def regenerate_calendar_day():

    day = input(
        "\nEnter the day to regenerate (Monday-Sunday): "
    ).strip()

    if not day:
        print("\nPlease enter a valid day.")
        return

    try:

        regenerate_day(day)

    except Exception as error:

        print("\nUnable to regenerate the selected day.")
        print(f"Error: {error}")


# ==========================================
# 8. MAIN APPLICATION
# ==========================================

def main():

    global last_request

    print("\n==========================================")
    print("          CONTENTFORGE AI GENERATOR")
    print("==========================================")

    print("Welcome to ContentForge 3.0!")
    print("Your AI-powered content creation assistant.\n")

    if API_KEY:
        print("Gemini API: Connected")
    else:
        print("Warning: Gemini API key not found.")

    print("Content history: Loaded successfully")

    while True:

        print("\n============== MAIN MENU ==============")

        print("1. Generate Social Media Caption")
        print("2. Generate Tweet")
        print("3. Generate Blog Outline")
        print("4. View Content History")
        print("5. Generate Weekly Content Calendar")
        print("6. View Saved Calendar")
        print("7. Regenerate Calendar Day")
        print("8. Quit")

        print("=======================================")

        choice = input(
            "\nChoose an option (1-8): "
        ).strip()

        # Option 1: Generate Caption
        if choice == "1":

            topic = input(
                "\nEnter your topic: "
            ).strip()

            if not topic:
                print("\nPlease enter a valid topic.")
                continue

            tone = input(
                "Choose a tone (funny/professional/casual): "
            ).strip().lower()

            if tone not in ["funny", "professional", "casual"]:

                tone = "casual"
                print("Using casual tone.")

            content_type = "Caption"

            prompt = caption_template(topic, tone)

        # Option 2: Generate Tweet
        elif choice == "2":

            topic = input(
                "\nEnter your topic: "
            ).strip()

            if not topic:
                print("\nPlease enter a valid topic.")
                continue

            content_type = "Tweet"

            prompt = tweet_template(topic)

        # Option 3: Generate Blog Outline
        elif choice == "3":

            topic = input(
                "\nEnter your topic: "
            ).strip()

            if not topic:
                print("\nPlease enter a valid topic.")
                continue

            content_type = "Blog Outline"

            prompt = blog_outline_template(topic)

        # Option 4: View Content History
        elif choice == "4":

            history.view_history()

            input(
                "\nPress Enter to return to the main menu..."
            )

            continue

        # Option 5: Generate Weekly Calendar
        elif choice == "5":

            create_weekly_calendar()

            input(
                "\nPress Enter to return to the main menu..."
            )

            continue

        # Option 6: View Saved Calendar
        elif choice == "6":

            open_saved_calendar()

            input(
                "\nPress Enter to return to the main menu..."
            )

            continue

        # Option 7: Regenerate Calendar Day
        elif choice == "7":

            regenerate_calendar_day()

            input(
                "\nPress Enter to return to the main menu..."
            )

            continue

        # Option 8: Quit
        elif choice == "8":

            history.save_history()

            print("\nThank you for using ContentForge!")
            print("Goodbye!")

            break

        else:

            print("\nInvalid choice. Please select 1-8.")
            continue

        # Generate caption, tweet or blog outline
        output = generate_and_save(
            content_type,
            topic,
            prompt
        )

        if output:

            last_request = {
                "type": content_type,
                "topic": topic,
                "prompt": prompt
            }

            regenerate = input(
                "\nWould you like to regenerate this content? (y/n): "
            ).strip().lower()

            if regenerate == "y":
                regenerate_content()

        time.sleep(1)


# ==========================================
# 9. START APPLICATION
# ==========================================

if __name__ == "__main__":

    main()
