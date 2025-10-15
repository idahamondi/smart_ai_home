from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simulated device states
devices = {
    "light": False,
    "fan": False,
    "heater": False
}

@app.route("/")
def index():
    return render_template("index.html", devices=devices)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.form["message"].lower().strip()
    response = "Sorry, I didn’t understand that."

    if "light" in user_message:
        if "on" in user_message:
            devices["light"] = True
            response = "The light is now ON 💡"
        elif "off" in user_message:
            devices["light"] = False
            response = "The light is now OFF 💡"

    elif "fan" in user_message:
        if "on" in user_message:
            devices["fan"] = True
            response = "The fan is now ON 🌀"
        elif "off" in user_message:
            devices["fan"] = False
            response = "The fan is now OFF 🌀"

    elif "heater" in user_message:
        if "on" in user_message:
            devices["heater"] = True
            response = "The heater is now ON 🔥"
        elif "off" in user_message:
            devices["heater"] = False
            response = "The heater is now OFF 🔥"

    return jsonify({"response": response, "devices": devices})


@app.route("/toggle", methods=["POST"])
def toggle():
    device = request.form["device"]
    if device in devices:
        devices[device] = not devices[device]
        state = "ON" if devices[device] else "OFF"
        response = f"{device.capitalize()} turned {state} manually."
    else:
        response = "Unknown device."

    return jsonify({"response": response, "devices": devices})


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)

