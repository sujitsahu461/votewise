# VoteWise — Election Education AI

AI-powered civic education app for understanding the Indian election process. Built with Flask + Anthropic Claude.

## Deploy on Antigravity

1. Upload this zip to [antigravity.dev](https://antigravity.dev)
2. Set environment variable: `ANTHROPIC_API_KEY=your_key_here`
3. Antigravity auto-runs `main.py` on port 8080

## Run locally

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here
python main.py
```
Open: http://localhost:8080

## Features
- Beginner / Intermediate / Advanced learning levels
- 6 interaction modes: Explain, Timeline, Quiz, Compare, Flowchart, Deep Dive
- Quick-topic sidebar and chip shortcuts
- Full conversation memory per session
- Structured responses: Simple Explanation → Steps → Example → Recap
