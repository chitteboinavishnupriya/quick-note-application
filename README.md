# Quick Note Application

A one-page note-taking app built with **Python Flask**, **SQLite**, HTML, CSS and JavaScript Fetch API.

## Features

- Save notes through `POST /notes`.
- Retrieve all notes as JSON through `GET /notes`.
- Store notes persistently in SQLite (`notes.db`).
- Show notes newest-first without refreshing the page.
- Reject empty or whitespace-only notes on the server.
- Responsive single-page interface with a character counter.

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. (Recommended) Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the Flask server:

   ```bash
   python app.py
   ```

6. Open **http://127.0.0.1:5000** in your browser.

The SQLite database and `notes` table are created automatically the first time the app starts. The database file is stored locally as `notes.db` and is intentionally excluded from Git.

## API

### `GET /notes`

Returns all saved notes in newest-first order.

Example response:

```json
[
  {
    "id": 1,
    "text": "Remember to finish the project.",
    "created_at": "2026-12-11T12:30:00+00:00"
  }
]
```

### `POST /notes`

Request JSON:

```json
{ "text": "A note to save" }
```

Success: HTTP `201 Created`, with the saved note as JSON.

Empty or whitespace-only input: HTTP `400 Bad Request`.

## Project structure

```text
quick_note_application/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Test the requirements

1. Save two notes and confirm the newest one appears first.
2. Refresh the page; the notes should still be present.
3. Stop the Flask server with `Ctrl+C`, start it again, and confirm notes remain.
4. Try to submit an empty note. The browser displays a message.
5. Test server-side validation directly:

   ```bash
   curl -i -X POST http://127.0.0.1:5000/notes \
     -H "Content-Type: application/json" \
     -d "{\"text\":\"   \"}"
   ```

   The response should be `400 Bad Request` with `{"error":"Note cannot be empty."}`.

## Add a screenshot

After running the app, capture the page in your browser and save it as `screenshot.png` in the repository root. Add it to your GitHub repository. (A visual sample is included in this project as `sample_screenshot.png`.)

## Publish on GitHub

Create a **public** empty repository on GitHub, then run these commands from this folder (replace the URL with your repository URL):

```bash
git init
git add .
git commit -m "Build Quick Note Application"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/quick-note-application.git
git push -u origin main
```

Do not commit `notes.db` or your virtual environment.
