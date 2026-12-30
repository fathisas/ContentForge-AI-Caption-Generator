
import json
import re
from pathlib import Path

import streamlit as st
import pandas as pd

from calendar_generator import generate_calendar


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ContentForge AI Planner",
    page_icon="📝",
    layout="wide"
)

st.title("📝 ContentForge – AI Content Planner")
st.write(
    "Generate, edit and manage your AI-powered "
    "weekly social media content calendar."
)

CALENDAR_FILE = Path(__file__).parent / "calendar.json"


# ==========================================
# 2. GUARDRAILS
# ==========================================

BANNED_WORDS = [
    "hate speech",
    "violence",
    "terrorism",
    "racism",
    "illegal drugs",
    "self-harm"
]


def check_guardrail(text):
    text = str(text).lower()

    for word in BANNED_WORDS:
        if re.search(
            r"(?<!\w)" + re.escape(word) + r"(?!\w)",
            text
        ):
            return False, word

    return True, None


# ==========================================
# 3. SAVE AND LOAD CALENDAR
# ==========================================

def save_calendar(calendar):
    with CALENDAR_FILE.open("w", encoding="utf-8") as file:
        json.dump(calendar, file, indent=4, ensure_ascii=False)


def load_calendar():
    if not CALENDAR_FILE.exists():
        return []

    try:
        with CALENDAR_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

    except (json.JSONDecodeError, OSError):
        st.warning("Could not load the saved calendar.")

    return []


# ==========================================
# 4. SESSION STATE
# ==========================================

if "calendar_data" not in st.session_state:
    st.session_state.calendar_data = load_calendar()

if "flash_message" not in st.session_state:
    st.session_state.flash_message = ""

if "calendar_version" not in st.session_state:
    st.session_state.calendar_version = 0


if st.session_state.flash_message:
    st.success(st.session_state.flash_message)
    st.session_state.flash_message = ""


# ==========================================
# 5. CREATE CONTENT CALENDAR
# ==========================================

st.header("📅 Create Your Content Calendar")

with st.form("calendar_form"):

    topics_input = st.text_area(
        "Enter your topics (one topic per line)",
        placeholder=(
            "Artificial Intelligence\n"
            "Python Programming\n"
            "Cybersecurity\n"
            "Digital Marketing\n"
            "Machine Learning\n"
            "Sri Lankan Tourism\n"
            "Technology Trends"
        )
    )

    number_of_days = st.number_input(
        "Number of days",
        min_value=1,
        max_value=7,
        value=7
    )

    brand_voice = st.text_input(
        "Brand voice (optional)",
        placeholder="Friendly, professional and informative"
    )

    generate_button = st.form_submit_button(
        "🚀 Generate Content Calendar",
        width="stretch"
    )


# ==========================================
# 6. GENERATE CALENDAR
# ==========================================

if generate_button:

    topics = [
        topic.strip()
        for topic in topics_input.splitlines()
        if topic.strip()
    ]

    if len(topics) != number_of_days:

        st.error(
            f"Please enter exactly {number_of_days} topics."
        )

    else:

        blocked_topic = None

        for topic in topics:
            safe, word = check_guardrail(topic)

            if not safe:
                blocked_topic = word
                break

        if blocked_topic:

            st.error(
                f"Generation blocked because a topic contains: {blocked_topic}"
            )

        else:

            days = [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday"
            ][:number_of_days]

            with st.spinner("Generating your content calendar..."):

                try:

                    generated_calendar = generate_calendar(
                        topics,
                        days
                    )

                    if brand_voice.strip():
                        for item in generated_calendar:
                            item["text"] = (
                                item["text"]
                                + f" Brand voice: {brand_voice.strip()}."
                            )

                    unsafe_items = []

                    for item in generated_calendar:

                        content = (
                            item["text"]
                            + " "
                            + " ".join(item["hashtags"])
                        )

                        safe, word = check_guardrail(content)

                        if not safe:
                            unsafe_items.append(
                                f"{item['day']}: {word}"
                            )

                    if unsafe_items:

                        st.error(
                            "Generated content failed the safety check."
                        )

                        for issue in unsafe_items:
                            st.warning(issue)

                    else:

                        st.session_state.calendar_data = generated_calendar

                        save_calendar(generated_calendar)

                        st.session_state.calendar_version += 1

                        st.session_state.flash_message = (
                            "Calendar generated and saved successfully!"
                        )

                        st.rerun()

                except Exception as error:

                    st.error(
                        f"Calendar generation failed: {error}"
                    )


# ==========================================
# 7. DISPLAY AND EDIT CALENDAR
# ==========================================

if st.session_state.calendar_data:

    st.divider()

    st.header("📋 Your Content Calendar")

    dataframe = pd.DataFrame(
        st.session_state.calendar_data
    )

    dataframe["hashtags"] = dataframe["hashtags"].apply(
        lambda tags: ", ".join(tags)
    )

    edited_dataframe = st.data_editor(
        dataframe,
        width="stretch",
        hide_index=True,
        num_rows="fixed",
        disabled=["day"],
        key=f"calendar_editor_{st.session_state.calendar_version}"
    )

    if st.button("💾 Save Edited Calendar"):

        updated_calendar = []
        valid_calendar = True

        for _, row in edited_dataframe.iterrows():

            text = str(row["text"])

            hashtags = [
                tag.strip()
                for tag in str(row["hashtags"]).split(",")
                if tag.strip()
            ]

            safe, word = check_guardrail(
                text + " " + " ".join(hashtags)
            )

            if not safe:

                st.error(
                    f"Blocked content for {row['day']}: {word}"
                )

                valid_calendar = False
                break

            updated_calendar.append({
                "day": str(row["day"]),
                "type": str(row["type"]),
                "topic": str(row["topic"]),
                "text": text,
                "hashtags": hashtags
            })

        if valid_calendar:

            st.session_state.calendar_data = updated_calendar

            save_calendar(updated_calendar)

            st.session_state.calendar_version += 1

            st.session_state.flash_message = (
                "Edited calendar saved successfully!"
            )

            st.rerun()


# ==========================================
# 8. REGENERATE A SPECIFIC DAY
# ==========================================

if st.session_state.calendar_data:

    st.divider()

    st.subheader("🔄 Regenerate a Specific Day")

    selected_day = st.selectbox(
        "Select a day",
        [
            item["day"]
            for item in st.session_state.calendar_data
        ]
    )

    if st.button("Regenerate Selected Day"):

        selected_item = next(
            item
            for item in st.session_state.calendar_data
            if item["day"] == selected_day
        )

        with st.spinner(f"Regenerating {selected_day}..."):

            try:

                regenerated = generate_calendar(
                    [selected_item["topic"]],
                    [selected_day]
                )

                new_item = regenerated[0]

                content = (
                    new_item["text"]
                    + " "
                    + " ".join(new_item["hashtags"])
                )

                safe, word = check_guardrail(content)

                if not safe:

                    st.error(
                        f"Regenerated content blocked: {word}"
                    )

                else:

                    updated_calendar = [
                        new_item if item["day"] == selected_day else item
                        for item in st.session_state.calendar_data
                    ]

                    st.session_state.calendar_data = updated_calendar

                    save_calendar(updated_calendar)

                    st.session_state.calendar_version += 1

                    st.session_state.flash_message = (
                        f"{selected_day} regenerated and saved successfully! "
                        "The other days remain unchanged."
                    )

                    st.rerun()

            except Exception as error:

                st.error(
                    f"Regeneration failed: {error}"
                )


# ==========================================
# 9. DOWNLOAD CALENDAR
# ==========================================

if st.session_state.calendar_data:

    st.divider()

    st.subheader("📥 Export Your Calendar")

    json_data = json.dumps(
        st.session_state.calendar_data,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        label="Download Calendar as JSON",
        data=json_data,
        file_name="calendar.json",
        mime="application/json",
        width="stretch"
    )


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.caption(
    "ContentForge | Generative AI Internship Project | SkillMe"
)

