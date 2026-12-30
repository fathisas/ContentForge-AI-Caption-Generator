# ContentForge – AI Content Generator

## Project Overview

ContentForge is a Python-based AI content generation application powered by the Google Gemini API.

It helps users create social media captions, tweets, blog outlines and structured weekly content calendars using customizable prompt templates and AI-powered generation.

The application includes a Streamlit interface that allows users to generate, edit, manage and export content calendars.

This project was developed as part of my Generative AI Internship at SkillMe.

## Features

### 1. AI Content Generation
- AI-powered social media caption generation
- Generates three unique caption options
- Supports different caption tones
- AI-powered tweet generation
- Few-shot prompting for improved tweet formatting
- Blog outline generation with structured headings
- Interactive command-line interface

### 2. Content History Management
- Content history tracking
- Saves generated content in a JSON file
- Loads previous content history when the application starts
- Regenerates content with adjusted instructions

### 3. Structured JSON Content Calendar
- AI-powered weekly content calendar generation
- Generates social media content for seven days
- Structured JSON output using a defined schema
- JSON parsing and validation
- Automatic retry for invalid JSON responses
- Handles temporary Gemini API errors
- Saves generated calendars in `calendar.json`
- Loads previously saved calendars
- Displays the weekly calendar in a readable format
- Regenerates selected days without changing other days

### 4. Streamlit Web Interface
- User-friendly web-based content planner
- Enter multiple topics through a form
- Select the number of planning days
- Customize the brand voice
- Generate content calendars using the Streamlit interface
- Display calendars in an editable table
- Edit generated content and hashtags
- Save edited calendar data
- Regenerate content for a specific day
- Download the calendar as a JSON file

### 5. Content Guardrails
- Checks topics against a predefined banned-words list
- Blocks inappropriate topics before generation
- Scans generated content for prohibited terms
- Helps maintain safer and more appropriate content output

### 6. Evaluation and Testing
- Evaluation dataset containing multiple test topics
- Automated content generation evaluation
- Checks required JSON fields
- Validates generated content
- Checks for prohibited words
- Tests maximum content length
- Reports passed and failed evaluation tests

### 7. Additional Features
- Empty input validation
- Error handling
- Secure API key management
- JSON file storage and retrieval

## Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- Streamlit
- Pandas
- python-dotenv
- JSON
- Regular Expressions
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
ContentForge/
│
├── .venv/
├── .env
├── .gitignore
│
├── main.py
├── app.py
├── prompts.py
├── content_history.py
├── calendar_generator.py
│
├── history.json
├── calendar.json
├── eval_prompts.json
│
├── evaluate.py
├── test_calendar.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/fathisas/ContentForge-AI-Caption-Generator.git
```

### 2. Open the project folder

```bash
cd ContentForge-AI-Caption-Generator
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the API key

Create a file named `.env` in the project folder.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Get an API key from:

https://aistudio.google.com/api-keys

### 7. Run the application

To launch the Streamlit web interface:

```bash
streamlit run app.py
```

To launch the command-line application:

```bash
python main.py
```

## How to Use

### Streamlit Web Application

1. Run `streamlit run app.py`.
2. Open the application in your browser.
3. Enter one topic per line.
4. Select the number of days.
5. Enter an optional brand voice.
6. Click **Generate Content Calendar**.
7. Review and edit the generated calendar.
8. Save your edited calendar.
9. Regenerate a specific day if required.
10. Download the final calendar as JSON.

### Command-Line Application

Run `python main.py` and select an option from the main menu:

1. Generate Social Media Caption
2. Generate Tweet
3. Generate Blog Outline
4. View Content History
5. Generate Weekly Content Calendar
6. View Saved Calendar
7. Regenerate Calendar Day
8. Quit

## Prompt Engineering

ContentForge uses reusable prompt templates stored in `prompts.py`.

- Caption template: Generates three different caption options.
- Tweet template: Uses few-shot examples to guide the output style.
- Blog outline template: Generates a structured blog title, headings, descriptions and conclusion.

A consistent system prompt helps maintain the content generation style.

## Structured JSON Output

The `calendar_generator.py` module generates content calendars using structured JSON output.

Each calendar item follows this schema:

```json
{
    "day": "Monday",
    "type": "caption",
    "topic": "Artificial Intelligence",
    "text": "Explore the exciting world of AI!",
    "hashtags": ["#AI", "#Technology"]
}
```

The application validates generated JSON using Python's `json` module.

It checks:
- Required JSON fields
- Data types
- Hashtag list format
- JSON structure

If the response is invalid, the application attempts to generate a corrected response, with a maximum of three attempts.

## Content Guardrails

The application includes a simple guardrail mechanism to improve content safety.

- Checks user-provided topics before generation.
- Blocks topics containing predefined prohibited words.
- Scans generated output for prohibited terms.
- Prevents flagged content from being accepted as normal output.

## Evaluation

The `evaluate.py` script evaluates the content generation pipeline using test cases stored in `eval_prompts.json`.

Evaluation checks include:
- JSON structure validation
- Required fields
- Content length
- Prohibited-word detection
- Handling inappropriate topics

The evaluation run completed with **9 tests passed and 0 failed** in the tested run.

Run the evaluation using:

```bash
python evaluate.py
```

## Testing

The calendar validation functionality is tested using `test_calendar.py`.

Testing includes:
- Valid JSON input
- Invalid JSON format
- Missing required fields
- JSON data validation
- Calendar saving and loading

## Security

The `.env` file is excluded through `.gitignore`.

Never share or upload your real API key to GitHub.

## Future Improvements

- Support additional AI models.
- Add user authentication.
- Improve content moderation.
- Add more content formats.
- Deploy the application online.

## Week 4 – Streamlit UI, Evaluation and Guardrails

Developed a Streamlit-based web interface for the ContentForge AI Content Planner.

### New Features
- Interactive Streamlit interface
- AI-powered content calendar generation
- Editable content and hashtags
- Regenerate individual calendar days
- Content safety guardrails
- JSON calendar download
- Automated prompt evaluation

### Evaluation Results
- Total test cases: 9
- Passed: 9
- Failed: 0
- Success rate: 100% in the tested run


## Author

Fathima Sasni