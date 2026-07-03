Prompt Used

The following prompt was used with Claude (Anthropic) to generate this project:

Create a simple chatbot application using the Google Gemini API that can answer user queries in natural conversation.

Requirements:


Build two versions: a command-line (CLI) chatbot for quick local testing, and a web-based chatbot with a simple, clean chat interface (using Flask for the backend).
Use the Gemini API (gemini-2.5-flash model) to generate responses, with the API key loaded securely from a .env file — never hardcoded.
Maintain conversation history within a session so the chatbot has context of previous messages.
Include a requirements.txt listing all dependencies.
Include a .env.example file showing the expected environment variable format, and a .gitignore that excludes .env, virtual environments, and cache files so secrets are never committed.
Include a README.md with clear setup instructions: getting a Gemini API key, installing dependencies, running the CLI and web versions locally, and pushing the project to GitHub using Git commands.
Handle errors gracefully (e.g., missing API key, failed API requests) with clear messages instead of crashes.