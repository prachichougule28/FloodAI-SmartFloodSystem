import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


# ==========================
# Gmail Configuration
# ==========================

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "floodwave.alert@gmail.com"
SENDER_PASSWORD = "vyyfrpsbkwynhevq"


# ==========================
# Risk Levels
# ==========================

RISK_LABELS = {
    "safe": ("✅ Safe", "#22c55e"),
    "medium": ("⚠️ Warning", "#f59e0b"),
    "danger": ("🚨 Flood Alert", "#ef4444")
}


def get_risk_level(probability):

    if probability < 0.40:
        return "safe"

    elif probability < 0.70:
        return "medium"

    else:
        return "danger"


# ==========================
# Precaution Steps
# ==========================

def get_precautionary_steps(level):

    if level == "safe":

        return [
            "Continue monitoring water levels",
            "Stay informed through local news",
            "Keep emergency contacts available",
            "No immediate action required"
        ]

    elif level == "medium":

        return [
            "Monitor updates closely",
            "Prepare emergency supplies",
            "Keep phone fully charged",
            "Move valuables to safer locations",
            "Review evacuation routes"
        ]

    else:

        return [
            "Move to higher ground immediately",
            "Avoid flooded roads and bridges",
            "Turn off electricity supply",
            "Keep emergency kit ready",
            "Follow government instructions",
            "Call emergency services if needed"
        ]


# ==========================
# Welcome Email
# ==========================

def send_welcome_email(
    to_email,
    username
):

    subject = "Welcome to FloodAI Sentinel 🌊"

    html = f"""
    <html>
    <body style="font-family:Arial;padding:30px;background:#0f172a;color:white;">

        <div style="
            max-width:600px;
            margin:auto;
            background:#1e293b;
            padding:30px;
            border-radius:15px;
        ">

            <h2 style="color:#22c55e;">
                ✅ Registration Successful
            </h2>

            <p>
                Hello <b>{username}</b>,
            </p>

            <p>
                Welcome to FloodAI Sentinel.
            </p>

            <p>
                You will now receive flood alerts,
                AI predictions and emergency
                notifications.
            </p>

            <hr>

            <p>
                Stay Safe 🌊
            </p>

            <p>
                FloodAI Sentinel Team
            </p>

        </div>

    </body>
    </html>
    """

    msg = MIMEMultipart("alternative")

    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email

    msg.attach(
        MIMEText(
            html,
            "html"
        )
    )

    try:

        with smtplib.SMTP(
            SMTP_HOST,
            SMTP_PORT
        ) as server:

            server.starttls()

            server.login(
                SENDER_EMAIL,
                SENDER_PASSWORD
            )

            server.sendmail(
                SENDER_EMAIL,
                to_email,
                msg.as_string()
            )

        print(
            f"✅ Welcome Email Sent -> {to_email}"
        )

    except Exception as e:

        print(
            "❌ Welcome Email Error:",
            e
        )


# ==========================
# Flood Alert Email
# ==========================

def send_flood_alert(
    to_email,
    username,
    probability,
    timestamp
):

    level = get_risk_level(probability)

    label, color = RISK_LABELS[level]

    pct = round(probability * 100, 1)

    precautions = get_precautionary_steps(level)

    precaution_html = ""

    for step in precautions:

        precaution_html += f"<li>{step}</li>"

    # Different subjects for Warning and Flood

    if level == "medium":

        subject = (
            f"⚠️ FloodAI Warning Alert - "
            f"{pct}% Risk"
        )

    elif level == "danger":

        subject = (
            f"🚨 FloodAI Emergency Flood Alert - "
            f"{pct}% Risk"
        )

    else:

        subject = (
            f"✅ FloodAI Status Update - "
            f"{pct}%"
        )

    html = f"""
    <html>
    <body style="
        font-family:Arial;
        background:#0f172a;
        color:white;
        padding:30px;
    ">

    <div style="
        max-width:700px;
        margin:auto;
        background:#1e293b;
        padding:30px;
        border-radius:15px;
    ">

        <h2 style="color:{color};">
            🌊 FloodAI Sentinel Alert
        </h2>

        <p>Hello <b>{username}</b>,</p>

        <p>
            A new flood prediction has been generated.
        </p>

        <div style="
            background:{color};
            padding:20px;
            border-radius:10px;
            margin-top:15px;
            margin-bottom:15px;
        ">

            <h2>{label}</h2>

            <h3>
                Flood Probability:
                {pct}%
            </h3>

        </div>

        <h3>
            Recommended Actions
        </h3>

        <ul>
            {precaution_html}
        </ul>

        <hr>

        <p>
            Prediction Time:
            {timestamp}
        </p>

        <p>
            Emergency: 112
        </p>

        <p>
            Flood Control: 1070
        </p>

        <hr>

        <p>
            FloodAI Sentinel Automated Alert System
        </p>

    </div>

    </body>
    </html>
    """

    msg = MIMEMultipart("alternative")

    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email

    msg.attach(
        MIMEText(
            html,
            "html"
        )
    )

    try:

        with smtplib.SMTP(
            SMTP_HOST,
            SMTP_PORT
        ) as server:

            server.starttls()

            server.login(
                SENDER_EMAIL,
                SENDER_PASSWORD
            )

            server.sendmail(
                SENDER_EMAIL,
                to_email,
                msg.as_string()
            )

        print(
            f"✅ Alert Email Sent -> {to_email}"
        )

    except Exception as e:

        print(
            "❌ Email Error:",
            e
        )