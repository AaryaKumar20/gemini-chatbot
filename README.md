# Gemini Chatbot

A simple chatbot powered by Google's Gemini API. Includes two versions:
- `chatbot_cli.py` — a terminal chatbot (fastest way to test your key)
- `app.py` + `templates/` + `static/` — a small web chat UI built with Flask

## 1. Get a Gemini API key

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in and click "Create API key"
3. Copy the key

## 2. Run it locally

```bash
# clone or cd into the project folder
cd gemini-chatbot

# create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# add your API key
cp .env.example .env
# then open .env and paste your key after GEMINI_API_KEY=
```

### Run the CLI version
```bash
python chatbot_cli.py
```

### Run the web version
```bash
python app.py
```
Then open **http://localhost:5000** in your browser.

## 3. Push the code to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Gemini chatbot"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```

Your `.env` file is excluded via `.gitignore`, so your API key will **not** be uploaded — never commit it.

## 4. Deploying so it's live on the internet (optional)

GitHub itself only hosts your code — it doesn't run Python/Flask backends (GitHub Pages only serves static sites). To make the web version publicly accessible, deploy it to a free host that runs Python apps, such as:

- **Render** (render.com) — connect your GitHub repo, set the start command to `python app.py`, and add `GEMINI_API_KEY` as an environment variable in its dashboard.
- **Railway** (railway.app) — similar flow: connect repo, add the env variable, deploy.
- **PythonAnywhere** — good for simple Flask apps, free tier available.

In all cases: never put your real API key in the code or in the GitHub repo — set it as an environment variable in the hosting platform's dashboard, the same way `.env` does locally.

## Notes

- The model used is `gemini-2.5-flash`. You can swap this in `chatbot_cli.py` and `app.py` for any other Gemini model you have access to.
- The web app keeps chat history in memory per browser tab (via a random session id) — restarting the server clears it. For a persistent multi-user app you'd want a real database, but this is intentionally simple for local/personal use.
