
# ContentForge – AI Caption Generator

## Project Overview

ContentForge is a Python-based AI social media
caption generator powered by the Google Gemini API.

Users can enter any topic and receive three different
social media caption options generated using AI.

## Features

- AI-powered caption generation
- Three unique caption options
- Friendly, creative and professional tones
- Interactive command-line interface
- Multiple topic generation
- Empty input validation
- Error handling
- Secure API key management
- Exit using the quit command

## Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- python-dotenv
- Git and GitHub

## Installation and Setup

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open the project folder

cd ContentForge-AI-Caption-Generator

### 3. Create a virtual environment

python -m venv .venv

### 4. Activate the environment

Windows PowerShell:

.venv\Scripts\Activate.ps1

### 5. Install dependencies

pip install -r requirements.txt

### 6. Configure the API key

Create a file named .env in the project folder.

Add your Gemini API key:

GEMINI_API_KEY=your_api_key_here

Get an API key from:
https://aistudio.google.com/api-keys

### 7. Run the application

python main.py

## Usage

1. Enter a topic.
2. Wait for the AI-generated captions.
3. Enter another topic to generate more captions.
4. Type quit to exit the application.

## Security

The .env file is excluded through .gitignore.
Never share or upload your real API key.

## Author

Fathima Sasni
