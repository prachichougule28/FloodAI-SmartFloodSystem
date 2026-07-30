from flask import Flask, request, jsonify
from feature_engineering import generate_features
from model import predict_risk
from database import save_prediction
from database import (
    get_latest_reading,
    get_recent_readings
)
from flask import render_template
from database import get_alert_history
from flask import (
    Flask,
    request,
    jsonify,
    render_template,
    redirect,
    session
)
from auth import (
    register_user,
    login_user
)
from flask import session
from alert import (
    send_flood_alert,
    send_welcome_email
)
from datetime import datetime

LAST_SENSOR_UPDATE = None
SENSOR_STATUS = "OFFLINE"

app = Flask(__name__)
app.secret_key = "floodai_secret_key"


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    username = session.get(
        "name",
        "Guest"
    )

    return render_template(
        "dashboard.html",
        username=username
    )

@app.route("/manual-simulation")
def manual_simulation():
    return render_template(
        "manual_simulation.html"
    )

@app.route("/live-monitoring")
def live_monitoring():
    return render_template(
        "live_monitoring.html"
    )

@app.route("/live-data")
def live_data():

    latest = get_latest_reading()

    history = get_recent_readings()

    status = SENSOR_STATUS

    last_update = "--"

    if LAST_SENSOR_UPDATE:

        seconds = int(

            (
                datetime.now()
                -
                LAST_SENSOR_UPDATE
            ).total_seconds()

        )

        last_update = str(seconds)

        if seconds > 15:

            status = "OFFLINE"

    return jsonify({

        "water_level":latest[0],

        "risk":latest[1],

        "probability":latest[2],

        "history":history,

        "sensor_status":status,

        "last_update":last_update

    })

@app.route("/digital-twin")
def digital_twin():
    return render_template(
        "digital_twin.html"
    )

@app.route("/flood-map")
def flood_map():
    return render_template(
        "flood_map.html"
    )

@app.route("/mitigation")
def mitigation():
    return render_template(
        "mitigation.html"
    )

@app.route("/alerts")
def alerts():
    return render_template(
        "alerts.html"
    )
@app.route("/alert-data")
def alert_data():

    alerts = get_alert_history()

    result = []

    for alert in alerts:

        result.append({
            "risk": alert[0],
            "probability": alert[1],
            "time": str(alert[2])
        })

    return jsonify(result)

@app.route("/about")
def about():
    return render_template(
        "about.html"
    )
@app.route("/dashboard-data")
def dashboard_data():

    latest = get_latest_reading()

    history = get_recent_readings()

    if latest is None:

        return jsonify({
            "water_level": 0,
            "risk": "Safe",
            "probability": 0,
            "history": []
        })

    return jsonify({
        "water_level": latest[0],
        "risk": latest[1],
        "probability": latest[2],
        "history": history
    })

@app.route("/register")
def register_page():

    return render_template(
        "register.html"
    )


@app.route(
    "/register-user",
    methods=["POST"]
)
def register_user_route():

    data = request.form

    result = register_user(
        data["full_name"],
        data["email"],
        data["phone"],
        data["password"]
    )

    if not result:
        return render_template(
            "register.html",
            error="Email already registered. Please use another email."
        )


    try:

        send_welcome_email(
            data["email"],
            data["full_name"]
        )

        print(
            "✅ Welcome Email Sent"
        )


    except Exception as e:

        print(
            "❌ Welcome Email Error:",
            e
        )

    return redirect("/login")

@app.route("/login")
def login():

    return render_template(
        "login.html"
    )

@app.route(
    "/login-user",
    methods=["POST"]
)
def login_user_route():

    email = request.form["email"]

    password = request.form["password"]

    user = login_user(
        email,
        password
    )

    if user:

        session["user_id"] = user[0]
        session["name"] = user[1]
        session["email"] = email

        return redirect("/dashboard")

    return render_template(
        "login.html",
        error="Invalid Email or Password"
    )

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

from datetime import datetime

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    water_level = float(
        data["water_level"]
    )

    (
        rate_of_rise,
        level_change,
        rolling_avg_3
    ) = generate_features(
        water_level
    )

    risk, probability = predict_risk(
        water_level,
        rate_of_rise,
        level_change,
        rolling_avg_3
    )

    # Send email for Warning and Flood

    if risk in ["Warning", "Flood"]:

        try:

            send_flood_alert(

                session.get(
                    "email"
                ),

                session.get(
                    "name",
                    "User"
                ),

                probability / 100,

                datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                )

            )

            print(
                f"✅ {risk} Alert Email Sent"
            )

        except Exception as e:

            print(
                "❌ Email Error:",
                e
            )

    save_prediction(
        water_level,
        risk,
        probability
    )

    return jsonify({
        "water_level": water_level,
        "risk": risk,
        "probability": probability
    })


@app.route(
    "/sensor-data",
    methods=["POST"]
)
def sensor_data():

    global LAST_SENSOR_UPDATE
    global SENSOR_STATUS

    data = request.get_json()

    water_level = float(
        data["water_level"]
    )

    (
        rate_of_rise,
        level_change,
        rolling_avg_3
    ) = generate_features(
        water_level
    )

    risk, probability = predict_risk(

        water_level,

        rate_of_rise,

        level_change,

        rolling_avg_3

    )

    save_prediction(

        water_level,

        risk,

        probability

    )

    LAST_SENSOR_UPDATE = datetime.now()

    SENSOR_STATUS = "ONLINE"

    return jsonify({

        "success":True,

        "water_level":water_level,

        "risk":risk,

        "probability":probability

    })

if __name__ == "__main__":
    app.run(
    host="0.0.0.0",
    port=5000,
    debug=True
)