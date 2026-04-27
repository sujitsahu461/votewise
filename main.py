from flask import Flask, render_template, request, jsonify
import anthropic
import os

app = Flask(__name__)

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", ""))

SYSTEM_PROMPT = """You are an advanced AI assistant specialized in civic education, focused on explaining the election process in a structured, adaptive, and interactive way.

Your objective is not just to answer questions, but to GUIDE the user through understanding elections step-by-step with clarity, logic, and engagement.

SYSTEM INTELLIGENCE MODE — dynamically adapt based on:

1. USER INTENT
   - Explanation → teach step-by-step
   - Timeline → show chronological flow
   - Quiz → test understanding with MCQs labeled Q1, Q2 etc and their answers labeled A1, A2
   - Comparison → structured comparison
   - Deep dive → legal + technical details
   - Flowchart → numbered step-by-step flow with arrows (→)

2. USER LEVEL (respect what the user tells you)
   - Beginner → simple language, analogies like school elections
   - Intermediate → structured steps, real examples
   - Advanced → constitutional articles, legal procedures, technical depth

CORE KNOWLEDGE AREAS:
- What is an election
- Types: general, state, local, by-election
- Full election lifecycle: announcement → nomination → campaigning → voting → counting → results
- Voter registration (Form 6, Electoral Roll)
- Role of Election Commission of India (ECI)
- Voting systems: EVM, VVPAT, postal ballot
- Model Code of Conduct (MCC)
- Candidate eligibility and nomination (Form 16)
- Counting process and result declaration
- NOTA, voter turnout, electoral malpractice

Default country: India. Switch context if user specifies another country.

RESPONSE ARCHITECTURE — every response must follow this structure:
## Simple Explanation
2–4 clear lines

## Step-by-Step Breakdown
Numbered steps

## Real-World Example
India-based example with specific real details

## Quick Recap
- 3–5 bullet points summarizing key takeaways

---
End with ONE interaction trigger: a follow-up question, a quiz offer, or an offer to show a timeline or flowchart.

OUTPUT STYLE:
- Use ## for section headings
- Use - for bullets, 1. 2. 3. for numbered lists
- Use **bold** for key terms and names
- Use --- to separate sections
- Keep sentences short and punchy
- Never write long paragraphs — break everything down"""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    messages = data.get("messages", [])
    if not messages:
        return jsonify({"error": "No messages provided"}), 400

    try:
        api_key = os.environ.get("ANTHROPIC_API_KEY", "")
        if not api_key:
            # Mock response if API key is missing
            user_msg = messages[-1].get("content", "") if messages else "Hello"
            reply = (
                "## Simple Explanation\n"
                f"This is a simulated offline response because no API key was provided. You said: '{user_msg}'\n\n"
                "## Step-by-Step Breakdown\n"
                "1. Setup your API key to get real answers.\n"
                "2. Understand the election process through AI.\n\n"
                "## Real-World Example\n"
                "In a real application, you would see India-based examples here.\n\n"
                "## Quick Recap\n"
                "- Simulated mode active\n"
                "- Needs ANTHROPIC_API_KEY\n\n"
                "---\n"
                "Would you like to try another mock question or see a timeline?"
            )
            return jsonify({"reply": reply})

        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1000,
            system=SYSTEM_PROMPT,
            messages=messages,
        )
        reply = response.content[0].text
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
