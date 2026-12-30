# ContentForge – AI Content Generator

## Project Overview

ContentForge is a Python-based AI content generation tool powered by the Google Gemini API.

It helps users create different types of content, including social media captions, tweets, and blog outlines, using customizable prompt templates.

This project was developed as part of my Generative AI Internship at SkillMe.

## Features

- AI-powered social media caption generation
- Generates three unique caption options
- Supports different caption tones
- AI-powered tweet generation
- Few-shot prompting for improved tweet formatting
- Blog outline generation with structured headings
- Interactive command-line interface
- Content history tracking
- Saves generated content in a JSON file
- Loads previous content history when the application starts
- Regenerate content with adjusted instructions
- Empty input validation
- Error handling
- Secure API key management

## Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- python-dotenv
- JSON
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
ContentForge/
│
├── main.py
├── prompts.py
├── content_history.py
├── history.json
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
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

Get your API key from:

https://aistudio.google.com/api-keys

### 7. Run the application

```bash
python main.py
```

## How to Use

When you run the application, you can select from the following menu:

1. Generate Social Media Captions
2. Generate a Tweet
3. Generate a Blog Outline
4. View Content History
5. Quit

Enter your preferred option and provide a topic.

The application generates the requested content using the Google Gemini API.

Users can also regenerate their previous content with adjusted instructions and view previously generated content through the history feature.

## Prompt Engineering

ContentForge uses reusable prompt templates stored in `prompts.py`.

- Caption template: Generates three different caption options.
- Tweet template: Uses few-shot examples to guide the output style.
- Blog outline template: Generates a structured blog title, headings, descriptions, and conclusion.

A consistent system prompt helps maintain the content generation style.

## Content History Management

The `ContentHistory` class manages previously generated content.

It records:

- Content type
- Topic
- Generated output
- Timestamp

Generated content is stored in `history.json` and loaded automatically when the application starts.

## Security

The `.env` file is excluded through `.gitignore`.

Never share or upload your real API key to GitHub.

## Author

Fathima Sasni