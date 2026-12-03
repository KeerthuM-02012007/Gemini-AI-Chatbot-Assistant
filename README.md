# Custom AI Chatbot with Memory

## Project Overview

Custom AI Chatbot with Memory is a Generative AI application developed using Python, Streamlit and the Google Gemini API.

The chatbot generates intelligent responses and maintains conversation history, allowing users to interact with the AI using previous messages as context.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Streamlit
- Python-dotenv

## Features

- Interactive AI chatbot interface
- AI-generated responses using Gemini API
- Conversation history management
- Contextual responses using previous messages
- Session-based conversation memory
- Input validation
- Error handling
- Clear conversation functionality

## Project Structure

```text
Custom-AI-Chatbot/
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## Installation and Setup

1. Clone this repository.
2. Create a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project directory.
5. Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

6. Run the application:

```bash
streamlit run app.py
```

## API Configuration

This project uses the Google Gemini API. Obtain an API key through Google AI Studio.

Keep your API key private. Never upload your `.env` file to GitHub.

## Running the Application

The Streamlit application runs locally in your web browser.

Default address: `http://localhost:8501`

## Project Objective

To develop an interactive Generative AI chatbot capable of maintaining conversation context through memory management.

## Author

Keerthana M.

## Project

Generative AI – Custom AI Chatbot with Memory
