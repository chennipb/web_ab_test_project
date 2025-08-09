# Web A/B Test Project

## Overview

This is a simple Flask web application that demonstrates A/B testing with session stickiness and CSV-based click tracking.

## Features

- Intro page → Login → Version A or B
- Random assignment of users to Version A or B
- Session stickiness (user always sees the same version during session)
- Click tracking stored in `metrics.csv` with:
  - Username
  - Page Version
  - IP Address
  - Timestamp

## Installation

1. Clone this repository:

```bash
git clone <your_repo_url>
cd web_ab_test_project

2. install dependencies:

pip install -r requirements.txt

Run the App
python app.py

Open your browser at: http://127.0.0.1:5000

Files
app.py → Flask backend

templates/ → HTML pages

static/style.css → Styling

metrics.csv → Auto-created tracking file

Notes
The CSV file is created when the first click is tracked.

Sessions reset when the browser is closed.

