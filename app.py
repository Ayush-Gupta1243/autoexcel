from flask import Flask, request, render_template
import pandas as pd
import os

app = Flask(__name__)

FILE = "leads.xlsx"

@app.route("/")
def index():
    return render_template("form.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = {
        "Name": [request.form.get("name")],
        "Email": [request.form.get("email")],
        "Message": [request.form.get("message")]
    }

    df_new = pd.DataFrame(data)

    # agar file exist karti hai aur valid hai
    if os.path.exists(FILE) and os.path.getsize(FILE) > 0:
        df_old = pd.read_excel(FILE, engine="openpyxl")
        df = pd.concat([df_old, df_new], ignore_index=True)
    else:
        df = df_new

    df.to_excel(FILE, index=False, engine="openpyxl")
    return "Lead saved successfully!"

if __name__ == "__main__":
    app.run(debug=True)
