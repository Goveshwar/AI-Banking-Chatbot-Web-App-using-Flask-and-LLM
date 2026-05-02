from flask import Flask, render_template, request
import requests

app = Flask(__name__)

URL = "http://192.168.0.243:9090/v1/chat/completions"
HEADERS = {"Content-Type": "application/json"}

SYSTEM_PROMPT = "You are a helpful voice banking service and respond in a crisp style"


@app.route("/", methods=["GET", "POST"])
def index():
    bot_response = None
    user_input = ""

    if request.method == "POST":
        user_input = request.form.get("message")

        conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ]

        payload = {"messages": conversation_history}

        try:
            res = requests.post(URL, json=payload, headers=HEADERS)

            if res.status_code == 200:
                data = res.json()

                # Adjust this depending on your model response format
                bot_response = data.get("choices", [{}])[0].get("message", {}).get("content", str(data))
            else:
                bot_response = f"Error: {res.status_code} - {res.text}"

        except requests.exceptions.RequestException as e:
            bot_response = f"Request failed: {str(e)}"

    return render_template("index.html", response=bot_response, user_input=user_input)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)