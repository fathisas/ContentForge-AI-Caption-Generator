# ContentForge – AI Content Generator

## Project Overview

ContentForge is a Python-based AI content generation application powered by the Google Gemini API.

It helps users create social media captions, tweets, blog outlines and structured weekly content calendars using customizable prompt templates and AI-powered generation.

This project was developed as part of my Generative AI Internship at SkillMe.

## Features

### AI Content Generation
- AI-powered social media caption generation
- Generates three unique caption options
- Supports different caption tones
- AI-powered tweet generation
- Few-shot prompting for improved tweet formatting
- Blog outline generation with structured headings
- Interactive command-line interface

### Content History Management
- Content history tracking
- Saves generated content in a JSON file
- Loads previous content history when the application starts
- Regenerate content with adjusted instructions

### Structured JSON Content Calendar
- AI-powered weekly content calendar generation
- Generates social media content for seven days
- Structured JSON output using a defined schema
- JSON parsing and validation
- Automatic retry for invalid JSON responses
- Handles temporary Gemini API errors
- Saves generated calendars in `calendar.json`
- Loads previously saved calendars
- Displays the weekly calendar in a readable format
- Regenerates content for a selected day without changing the other days

### Additional Features
- Empty input validation
- Error handling
- Secure API key management

## Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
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
├── prompts.py
├── content_history.py
├── calendar_generator.py
│
├── history.json
├── calendar.json
│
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

```bash
python main.py
```

## How to Use

When you run the application, select an option from the main menu:

1. Generate Social Media Caption
2. Generate Tweet
3. Generate Blog Outline
4. View Content History
5. Generate Weekly Content Calendar
6. View Saved Calendar
7. Regenerate Calendar Day
8. Quit

Enter your preferred option and follow the instructions.

The application uses the Google Gemini API to generate the requested content.

## Prompt Engineering

ContentForge uses reusable prompt templates stored in `prompts.py`.

- Caption template: Generates three different caption options.
- Tweet template: Uses few-shot examples to guide the output style.
- Blog outline template: Generates a structured blog title, headings, descriptions and conclusion.

A consistent system prompt helps maintain the content generation style.

## Structured JSON Output

The `calendar_generator.py` module generates a weekly content calendar using structured JSON output.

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

The application validates the generated JSON using Python's `json` module.

It checks:
- Required JSON fields
- Data types
- Hashtag list format
- JSON structure

If the response is invalid, the application attempts to generate a corrected response, with a maximum of three attempts.

## Content Calendar Management

The content calendar feature supports:

- Generating a seven-day content calendar
- Saving calendar data to `calendar.json`
- Loading previously saved calendar data
- Viewing the weekly content plan
- Regenerating content for a selected day

The application preserves the other calendar entries when regenerating an individual day.

## Content History Management

The `ContentHistory` class manages previously generated content.

It records:

- Content type
- Topic
- Generated output
- Timestamp

Generated content is stored in `history.json` and loaded automatically when the application starts.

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

## Author

Fathima Sasni