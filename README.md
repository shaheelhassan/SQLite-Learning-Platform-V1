# SQLite Learning Platform

A beautifully crafted, Google-inspired platform to learn and practice SQLite.

## Features
- **Interactive SQL Playground**: Type queries and see results instantly in a clean HTML table.
- **Sample Database**: Practice on a pre-loaded `School` database (Students, Courses, Enrollments).
- **Interactive Quizzes**: Test your knowledge with multiple-choice questions.
- **Tutorials**: Quick reference for SQLite basics.
- **Modern UI**: Clean, white "Google Style" interface.

## Tech Stack
- **Backend**: Python (Flask)
- **Database**: SQLite (SQLAlchemy)
- **Frontend**: Vanilla JS, CSS (Google Sans/Roboto)
- **Utilities**: Pandas (for result formatting)

## How to Run Locally

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Seed Sample Data** (Optional, app does it if missing):
   ```bash
   python scripts/seed_samples.py
   ```

3. **Start the Application**:
   ```bash
   python main.py
   ```

4. **Access the Platform**:
   Open your browser and go to `http://127.0.0.1:5000`

## Project Structure
- `main.py`: Main Flask application entry point.
- `app/`: Python package containing logic and templates.
- `app/engine.py`: SQL execution logic.
- `app/models.py`: Database schema for the platform.
- `app/templates/`: UI layouts (Base, Playground, Quizzes, Tutorials).
- `app/static/`: Styling and assets.
- `data/samples/`: contains practice SQLite databases.
