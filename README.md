# MongoDB Social Media Platform

A Flask + PyMongo social media mini-project demonstrating document modeling, indexing, embedded comments, and array-based likes in MongoDB.

## Collections
- `users`: `username` (unique index), `password_hash`, `bio`, `created_at`
- `posts`: `author_id`, `author_username`, `title`, `content`, `tags`, `status`, `likes[]`, `comments[]`, `created_at`

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

## Push to GitHub (PowerShell)
```powershell
git init
git add .
git commit -m "Initial commit: MongoDB social media platform"
git branch -M main
git remote add origin https://github.com/<your-username>/mongo-social-portal.git
git push -u origin main
```
