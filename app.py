from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load disease dataset
with open("diseases.json", "r") as f:
    diseases = json.load(f)


@app.route("/", methods=["GET", "POST"])
def index():

    bot_output = ""
    user_input = ""

    if request.method == "POST":

        user_input = request.form["message"].lower().strip()

        # check disease name
        if user_input in diseases:

            data = diseases[user_input]

            bot_output = f"""Disease: {user_input.title()}

Symptoms:
{data['symptoms']}

Precautions:
{data['precautions']}

Recommended Foods:
{data['food']}
"""

        else:

            # check symptoms
            for disease, data in diseases.items():

                if user_input in data["symptoms"].lower():

                    bot_output = f"""Possible Disease: {disease.title()}

Symptoms:
{data['symptoms']}

Precautions:
{data['precautions']}

Recommended Foods:
{data['food']}
"""
                    break

            if bot_output == "":
                bot_output = "Disease or symptom not found. Please try again."

    return render_template("index.html", user=user_input, bot=bot_output)


if __name__ == "__main__":
    app.run(debug=True)