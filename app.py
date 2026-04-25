from flask import Flask, request, render_template_string
import pickle

app = Flask(__name__)

# Load the AI brain we created
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

HTML_LAYOUT = '''
<!DOCTYPE html>
<html>
<head>
    <title>Temple Food Predictor</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f7f6;
            display: flex;
            justify-content: center;
            padding-top: 50px;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
            width: 400px;
        }
        h2 {
            color: #2c3e50;
            text-align: center;
        }
        label {
            display: block;
            margin-top: 15px;
            font-weight: bold;
            color: #34495e;
        }
        select, input {
            width: 100%;
            padding: 10px;
            margin-top: 5px;
            border: 1px solid #ddd;
            border-radius: 8px;
            box-sizing: border-box;
        }
        button {
            width: 100%;
            background: #27ae60;
            color: white;
            border: none;
            padding: 12px;
            margin-top: 25px;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
        }
        button:hover {
            background: #219150;
        }
        .result {
            text-align: center;
            margin-top: 20px;
            padding: 20px;
            background: #e8f5e9;
            border-radius: 8px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Temple Food Predictor 🍛</h2>
        <form method="POST">

            <label>What day is it?</label>
            <select name="day">
                <option value="1">Monday</option>
                <option value="2">Tuesday</option>
                <option value="3">Wednesday</option>
                <option value="4">Thursday</option>
                <option value="5">Friday</option>
                <option value="6">Saturday</option>
                <option value="7">Sunday</option>
            </select>

            <label>Is it a Festival?</label>
            <select name="festival">
                <option value="0">No</option>
                <option value="1">Yes</option>
            </select>

            <label>Morning Visitor Count:</label>
            <input type="number" name="visitors" required>

            <label>Weather:</label>
            <select name="weather">
                <option value="1">Sunny</option>
                <option value="2">Cloudy</option>
                <option value="3">Rainy</option>
                <option value="4">Hot</option>
            </select>

            <label>Public Holiday?</label>
            <select name="holiday">
                <option value="0">No</option>
                <option value="1">Yes</option>
            </select>

            <button type="submit">Calculate Food Needed</button>
        </form>

        {% if prediction %}
        <div class="result">
            <h3>Estimated Eaters:</h3>
            <h1 style="color: #27ae60;">{{ prediction }} People</h1>
        </div>
        {% endif %}

    </div>
</body>
</html>
'''

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    if request.method == "POST":
        data = [
            int(request.form["day"]),
            int(request.form["festival"]),
            int(request.form["visitors"]),
            int(request.form["weather"]),
            int(request.form["holiday"])
        ]
        result = model.predict([data])
        prediction = int(result[0])

    return render_template_string(HTML_LAYOUT, prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)