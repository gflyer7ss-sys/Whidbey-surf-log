from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/current')
def current():
    # Placeholder current report
    report = {
        "condition": "Flat",
        "swell_height": "0-0.5 ft",
        "period": "8s",
        "wind": "Light onshore",
        "tide": "Mid falling"
    }
    return render_template('current.html', report=report)

@app.route('/forecast')
def forecast():
    # Placeholder 7-day forecast
    forecast_data = [
        {"day": "Day 1", "swell": "1 ft @ 9s", "wind": "Calm", "tide": "Rising mid"},
        {"day": "Day 2", "swell": "1.5 ft @ 10s", "wind": "Light offshore", "tide": "High"},
        {"day": "Day 3", "swell": "2 ft @ 11s", "wind": "Offshore", "tide": "Mid falling"},
        {"day": "Day 4", "swell": "2.5 ft @ 12s", "wind": "Variable", "tide": "Rising"},
        {"day": "Day 5", "swell": "1.2 ft @ 8s", "wind": "Light onshore", "tide": "High"},
        {"day": "Day 6", "swell": "0.8 ft @ 7s", "wind": "Calm", "tide": "Mid"},
        {"day": "Day 7", "swell": "1.8 ft @ 10s", "wind": "Offshore", "tide": "Rising"}
    ]
    return render_template('forecast.html', forecast=forecast_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
