from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_input = request.json["message"]
        api_key = "AIzaSyCqxLWh30PXPVxttK1_WWNgrNuXcbhHi54"
        #os.getenv("GEMINI_API_KEY")

        if not api_key:
            return jsonify({"reply": "API key not found. Set GEMINI_API_KEY."})

        # ✅ Updated to the current stable model (gemini-1.5-flash)
        model_name = "gemini-2.5-flash" 
        url = f"https://generativelanguage.googleapis.com/v1/models/{model_name}:generateContent?key={api_key}"

        headers = {
            "Content-Type": "application/json"
        }

        data = {
            "contents": [
                {
                    "parts": [
                        {"text": user_input}
                    ]
                }
            ]
        }

        response = requests.post(url, headers=headers, json=data)
        result = response.json()

        print("FULL RESPONSE:", result)

        # ✅ Safe extraction
        if "candidates" in result:
            reply = result["candidates"][0]["content"]["parts"][0]["text"]
        else:
            # Better error handling: capture the specific API error message
            reply = result.get("error", {}).get("message", "Error from API: Could not generate a response.")

        return jsonify({"reply": reply})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"reply": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)