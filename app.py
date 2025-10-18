from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    # Show form initially
    return render_template('index.html', bmi=None, category=None)

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        weight = float(request.form.get('weight'))
        height = float(request.form.get('height'))  # Height in cm
        height_m = height / 100  # Convert to meters

        if height_m <= 0:
            return render_template('index.html', bmi="Invalid", category="")

        bmi = weight / (height_m ** 2)

        # Determine category
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        return render_template('index.html', bmi=round(bmi, 2), category=category)
    except:
        return render_template('index.html', bmi="Invalid input", category="")

if __name__ == '__main__':
    app.run(debug=True)

