# StartupPulse — Venture Funding Tracker

A data dashboard that tracks and visualizes startup funding rounds across sectors like AI/ML, Fintech, and Robotics. Built to answer a real question: *where is venture capital flowing, and what does that tell us about where the world is heading?*

## Problem
Keeping up with startup funding is noisy — news is scattered, raw data is behind paywalls, and there's no single clean view for founders or investors to spot sector trends quickly.

## What it does
- Visualizes funding rounds with interactive charts (sector breakdown, round distribution)
- Filters by sector and searches by company name
- Computes real-time stats: total capital deployed, avg round size, sector leaders
- Clean REST API (`/api/funding`, `/api/stats`) — extensible to real data sources

## Tech stack
- **Backend:** Python / Flask
- **Frontend:** Vanilla JS + Chart.js
- **Data:** Curated from public sources (Crunchbase, TechCrunch)

## Run locally
```bash
pip install -r requirements.txt
python app.py
# Visit http://localhost:5000
```

## What I'd build next
- Connect to live Crunchbase / Dealroom API
- Add email alerts for new rounds in tracked sectors
- NLP-based investor pattern detection

## Why I built this
I'm interested in how capital allocation shapes technology trends. This project was my way of building intuition about the startup ecosystem while shipping something real.
