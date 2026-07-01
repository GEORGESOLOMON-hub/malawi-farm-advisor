from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///farmers.db"
db = SQLAlchemy(app)

class Assessment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    crop = db.Column(db.String(100))
    rainfall = db.Column(db.Integer)
    temperature = db.Column(db.Integer)
    soil = db.Column(db.String(50))
    danger_score = db.Column(db.Integer)
    advice = db.Column(db.String(200))
    date = db.Column(db.String(50))

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Malawi Farm Advisory System</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f4f6f4; padding: 40px; max-width: 600px; margin: auto; }
            h1 { color: #2e7d32; }
            input { width: 100%; padding: 8px; margin: 6px 0; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box; }
            button { background: #2e7d32; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; margin-top: 10px; }
            a { color: #2e7d32; }
        </style>
    </head>
    <body>
        <h1>Malawi Farm Advisory System</h1>
        <form action="/advice" method="post">
            <p>Farmer Name:</p>
            <input type="text" name="name" required>
            <p>Crop:</p>
            <input type="text" name="crop" required>
            <p>Rainfall (mm):</p>
            <input type="number" name="rainfall" required>
            <p>Temperature (C):</p>
            <input type="number" name="temperature" required>
            <p>Soil (dry/normal/waterlogged):</p>
            <input type="text" name="soil" required>
            <button type="submit">Get Advice</button>
        </form>
        <br>
        <a href="/records">View All Records</a>
    </body>
    </html>
    """

@app.route("/advice", methods=["POST"])
def advice():
    name = request.form["name"]
    crop = request.form["crop"]
    rainfall = int(request.form["rainfall"])
    temperature = int(request.form["temperature"])
    soil = request.form["soil"]

    danger_score = 0
    if rainfall < 20:
        danger_score += 40
    if temperature > 32:
        danger_score += 30
    if soil == "dry":
        danger_score += 30
    if soil == "waterlogged":
        danger_score += 20
    if rainfall > 70:
        danger_score += 20

    if danger_score >= 70:
        advice_text = "CRITICAL - Irrigate immediately or crop will fail."
    elif danger_score >= 40:
        advice_text = "WARNING - Monitor closely and prepare to irrigate."
    elif danger_score >= 20:
        advice_text = "CAUTION - Conditions manageable. Watch carefully."
    else:
        advice_text = "OPTIMAL - Crops healthy. Apply fertiliser this week."

    record = Assessment(
        name=name, crop=crop, rainfall=rainfall,
        temperature=temperature, soil=soil,
        danger_score=danger_score, advice=advice_text,
        date=str(datetime.datetime.now().strftime("%d/%m/%Y %H:%M"))
    )
    db.session.add(record)
    db.session.commit()

    if danger_score >= 70:
        score_color = "#c62828"
    elif danger_score >= 40:
        score_color = "#ef6c00"
    else:
        score_color = "#2e7d32"

    return """
    <html>
    <head>
        <title>Assessment Result</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f4f6f4; padding: 40px; max-width: 600px; margin: auto; }
            h1 { color: #2e7d32; }
            .card { background: white; padding: 24px; border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }
            .score { font-size: 28px; font-weight: bold; color: """ + score_color + """; }
            a { color: #2e7d32; text-decoration: none; margin-right: 12px; }
        </style>
    </head>
    <body>
        <h1>Assessment for """ + name + """</h1>
        <div class="card">
            <p><strong>Crop:</strong> """ + crop + """</p>
            <p><strong>Danger Score:</strong></p>
            <p class="score">""" + str(danger_score) + """ / 100</p>
            <p><strong>Advice:</strong> """ + advice_text + """</p>
        </div>
        <br>
        <a href="/">Advise another farmer</a>
        <a href="/records">View all records</a>
    </body>
    </html>
    """

@app.route("/records")
def records():
    all_records = Assessment.query.all()
    table = "<html><head><title>Records</title></head><body>"
    table += "<h1 style='color:#2e7d32'>All Farmer Records</h1>"
    table += "<table border='1' cellpadding='8'>"
    table += "<tr><th>Name</th><th>Crop</th><th>Rainfall</th><th>Temp</th><th>Score</th><th>Advice</th><th>Date</th></tr>"
    for r in all_records:
        table += "<tr><td>" + r.name + "</td><td>" + r.crop + "</td><td>" + str(r.rainfall) + "</td><td>" + str(r.temperature) + "</td><td>" + str(r.danger_score) + "</td><td>" + r.advice + "</td><td>" + r.date + "</td></tr>"
    table += "</table><br><a href='/' style='color:#2e7d32'>Back to form</a></body></html>"
    return table

if __name__ == "__main__":
    app.run(debug=True)