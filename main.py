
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


# Load API configuration
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize history manager
history = ContentHistory()

# Initialize Gemini client
client = genai.Client(api_key=API_KEY) if API_KEY else None

# Store the last generation request
last_request = None


def generate_content(prompt):
    """Generate AI content using Google Gemini API."""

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


def generate_and_save(content_type, topic, prompt):
    """Generate content and save it to history."""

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


def regenerate_content():
    """Regenerate previous content with adjusted instructions."""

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


def main():

    global last_request

    print("\n==========================================")
    print("          CONTENTFORGE AI GENERATOR")
    print("==========================================")
    print("Welcome to ContentForge 2.0!")
    print("Generate different types of AI content.\n")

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
        print("5. Quit")
        print("=======================================")

        choice = input(
            "\nChoose an option (1-5): "
        ).strip()

        # Option 1: 2: 3: View history
        if choice == "4":

            print("\nOpening content history...")

            history.view_history()

            input(
                "\nPress Enter to return to the main menu..."
            )

            continue

        # Option 5: Exit application
        elif choice == "5":

            history.save_history()

            print("\nThank you for using ContentForge!")
            print("Goodbye!")

            break

        # Validate menu choice
        elif choice not in ["1", "2", "3"]:

            print("\nInvalid choice. Please select 1-5.")
            continue

        # Get topic
        topic = input(
            "\nEnter your topic: "
        ).strip()

        if not topic:
            print("\nPlease enter a valid topic.")
            continue

        # Caption generation
        if choice == "1":

            content_type = "Caption"

            tone = input(
                "Choose a tone (funny/professional/casual): "
            ).strip().lower()

            if tone not in ["funny", "professional", "casual"]:
                tone = "casual"
                print("Using casual tone.")

            prompt = caption_template(topic, tone)

        # Tweet generation
        elif choice == "2":

            content_type = "Tweet"
            prompt = tweet_template(topic)

        # Blog outline generation
        elif choice == "3":

            content_type = "Blog Outline"
            prompt = blog_outline_template(topic)

        # Generate and save content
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


if __name__ == "__main__":
    main()
