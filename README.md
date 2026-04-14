# SkillMatch Pro

## Description
SkillMatch Pro is a smart job-skill recommender system that analyzes job listings and matches them with user skills while suggesting learning paths.

## Features
- Job scraping
- Skill extraction using NLP
- Skill matching
- Learning recommendations
- Graphical dashboards
- REST API and Flask UI

## Tech Stack
- Python
- Flask
- SQLite
- spaCy
- matplotlib

## Setup Instructions
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python app.py

## API Endpoint
POST /api/match

## Project Structure
Modular structure with separate folders for scraper, NLP, matcher, recommender, analytics, and database.