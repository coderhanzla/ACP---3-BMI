from flask import Flask, render_template, request


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate_bmi", methods=["POST"])
def calculate_bmi():
    weight = request.form.get("weight")
    height = request.form.get("height")

    if not weight or not height:
        return render_template("index.html", error="Please enter both weight and height.")
    try:
        weight = float(weight)
        height = float(height) / 100 # Convert cm to meters
        bmi = weight / (height ** 2)
        bmi_value = round(bmi, 2)


        if bmi < 18.5:
            status = "Underweight"
        elif 18.5 <= bmi < 24.9:
            status = "Normal weight"
        elif 25 <= bmi < 29.9:
            status = "Overweight"
        else:
            status = "Obese"


        result = {
            "weight": weight,
            "height": height * 100,
            "bmi": bmi_value,
            "status": status
        }

        return render_template("index.html", result=result)


    except ValueError:
        return render_template("index.html", error="Invalid input. Please enter valid numbers.")




if __name__ == "__main__":
    app.run(debug=True)