from flask import Flask, render_template, jsonify
import json
from datetime import datetime

app = Flask(__name__)

# Curated real-world funding data (2023-2024)
FUNDING_DATA = [
    {"company": "OpenAI", "amount": 10000, "round": "Strategic", "sector": "AI/ML", "date": "2024-01", "investors": ["Microsoft"], "description": "AI research and deployment"},
    {"company": "Anthropic", "amount": 7500, "round": "Series E", "sector": "AI/ML", "date": "2024-03", "investors": ["Google", "Amazon"], "description": "AI safety and research"},
    {"company": "Stripe", "amount": 6500, "round": "Series I", "sector": "Fintech", "date": "2023-03", "investors": ["Andreessen Horowitz", "Founders Fund"], "description": "Payment infrastructure"},
    {"company": "xAI", "amount": 6000, "round": "Series B", "sector": "AI/ML", "date": "2024-05", "investors": ["Valor Equity", "a16z"], "description": "AI research company"},
    {"company": "Waymo", "amount": 5600, "round": "Series C", "sector": "Autonomous Vehicles", "date": "2024-10", "investors": ["Alphabet", "Andreessen Horowitz"], "description": "Autonomous driving"},
    {"company": "Databricks", "amount": 500, "round": "Series I", "sector": "Data/AI", "date": "2023-09", "investors": ["T. Rowe Price", "Fidelity"], "description": "Unified analytics platform"},
    {"company": "Harvey", "amount": 100, "round": "Series B", "sector": "LegalTech", "date": "2024-02", "investors": ["GV", "OpenAI Fund"], "description": "AI for legal professionals"},
    {"company": "ElevenLabs", "amount": 80, "round": "Series B", "sector": "AI/ML", "date": "2024-01", "investors": ["a16z", "Sequoia"], "description": "AI voice technology"},
    {"company": "Perplexity", "amount": 73, "round": "Series B", "sector": "AI/ML", "date": "2024-04", "investors": ["IVP", "NEA"], "description": "AI-powered search"},
    {"company": "Replit", "amount": 97, "round": "Series B", "sector": "DevTools", "date": "2023-04", "investors": ["a16z", "YC"], "description": "Browser-based IDE"},
    {"company": "Mistral AI", "amount": 415, "round": "Series B", "sector": "AI/ML", "date": "2024-06", "investors": ["General Catalyst", "a16z"], "description": "Open-source LLMs"},
    {"company": "Figure AI", "amount": 675, "round": "Series B", "sector": "Robotics", "date": "2024-02", "investors": ["OpenAI", "Microsoft", "Nvidia"], "description": "Humanoid robots"},
    {"company": "Wiz", "amount": 1000, "round": "Series E", "sector": "Cybersecurity", "date": "2024-05", "investors": ["Andreessen Horowitz", "Lightspeed"], "description": "Cloud security platform"},
    {"company": "Together AI", "amount": 106, "round": "Series A", "sector": "AI/ML", "date": "2024-03", "investors": ["Kleiner Perkins", "NVIDIA"], "description": "AI cloud platform"},
    {"company": "Glean", "amount": 200, "round": "Series D", "sector": "Enterprise AI", "date": "2024-02", "investors": ["Kleiner Perkins", "Lightspeed"], "description": "Enterprise AI search"},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/funding')
def get_funding():
    return jsonify(FUNDING_DATA)

@app.route('/api/stats')
def get_stats():
    total = sum(d['amount'] for d in FUNDING_DATA)
    by_sector = {}
    for d in FUNDING_DATA:
        by_sector[d['sector']] = by_sector.get(d['sector'], 0) + d['amount']
    by_round = {}
    for d in FUNDING_DATA:
        by_round[d['round']] = by_round.get(d['round'], 0) + 1
    return jsonify({
        "total_raised_M": total,
        "company_count": len(FUNDING_DATA),
        "by_sector": by_sector,
        "by_round": by_round,
        "avg_round_M": round(total / len(FUNDING_DATA), 1)
    })

if __name__ == '__main__':
    app.run(debug=True)
