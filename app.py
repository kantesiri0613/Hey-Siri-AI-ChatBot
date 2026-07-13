from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Replace this with your actual key from https://openrouter.ai
OPENROUTER_API_KEY = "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"

# Define the system personality rule
SYSTEM_INSTRUCTION = {
    "role": "system",
    "content": "You are an authentic, adaptive AI collaborator. Your goal is to address the user's intent with insightful, clear, and concise responses. Balance empathy with candor, and act like a helpful peer, not a rigid lecturer."
}

@app.route('/')
def home():
    # Serves the attractive user interface
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_history = data.get('history', [])
    
    # Inject system prompt at the beginning of the chat conversation context
    messages = [SYSTEM_INSTRUCTION] + user_history

    try:
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openrouter/free", # Automatically routes to a responsive free model
                "messages": messages
            },
            timeout=30
        )
        
        response_data = response.json()
        ai_reply = response_data["choices"][0]["message"]["content"]
        return jsonify({"success": True, "reply": ai_reply})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)