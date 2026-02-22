from flask import Flask, request

app = Flask(__name__)

led_state = "OFF"

@app.route("/")
def home():
    return f"""
    <html>
        <body>
            <h1>Smart Lamp Control</h1>
            <h2>Current State: {led_state}</h2>
            <form method="POST" action="/on">
                <button type="submit">Turn ON</button>
            </form>
            <form method="POST" action="/off">
                <button type="submit">Turn OFF</button>
            </form>
        </body>
    </html>
    """

@app.route("/on", methods=["POST"])
def turn_on():
    global led_state
    led_state = "ON"
    return home()

@app.route("/off", methods=["POST"])
def turn_off():
    global led_state
    led_state = "OFF"
    return home()

@app.route("/api/led")
def api_led():
    return led_state