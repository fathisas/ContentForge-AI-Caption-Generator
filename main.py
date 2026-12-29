
import os
import time
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def generate_caption(topic):
    """
    Generate three different social media captions
    using the Google Gemini API.
    """

    # Check empty topic
    if not topic or not topic.strip():
        print("Please enter a valid topic.")
        return None

    # Check API key
    if not API_KEY:
        print("API key not found. Please check your .env file.")
        return None

    try:
        client = genai.Client(api_key=API_KEY)

        prompt = f"""
        You are a professional social media content writer.

        Generate exactly 3 unique Instagram captions
        about: {topic}

        Follow these instructions:

        Caption 1: Friendly, upbeat and engaging.
        Caption 2: Creative, catchy and fun.
        Caption 3: Professional and informative.

        Requirements:
        - Keep each caption short.
        - Use suitable emojis.
        - Make each caption different in tone.
        - Avoid repetitive sentences.
        - Make the captions relevant to the topic.

        Return the captions with clear numbering.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            print("Sorry, the AI returned an empty response.")
            return None

        return response.text.strip()

    except Exception as error:
        print(
            "Unable to generate captions. "
            "Please check your API key and internet connection."
        )
        print(f"Error type: {type(error).__name__}")
        return None


def main():

    print("\n======================================")
    print("       CONTENTFORGE AI GENERATOR")
    print("======================================")
    print("Generate social media captions using AI.")
    print("Type 'quit' to exit the application.\n")

    while True:

        topic = input("Enter a topic: ").strip()

        # Exit condition
        if topic.lower() == "quit":
            print("\nThank you for using ContentForge!")
            print("Goodbye!")
            break

        # Empty topic validation
        if not topic:
            print("\nPlease enter a topic. Empty input is not allowed.\n")
            continue

        print("\nGenerating your captions...\n")

        captions = generate_caption(topic)

        if captions:
            print("========== GENERATED CAPTIONS ==========")
            print(captions)
            print("========================================\n")

        # Respect free-tier rate limits
        time.sleep(1)


if __name__ == "__main__":
    main()
