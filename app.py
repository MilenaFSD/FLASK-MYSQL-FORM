from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from dotenv import load_dotenv
import os

# load .env variables
load_dotenv()

# main flask app
app = Flask(__name__)

# function for database connection
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DB")
    )

# home page
@app.route("/")
def home():
    return render_template("home.html")

# page with form
@app.route("/form")
def form():
    return render_template("form.html")

# when user submits form
@app.route("/submit", methods=["POST"])
def submit():
    data = request.form

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO user_forms
        (full_name, email, phone, address, city, state, country, postal_code, date_of_birth, gender)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        data["full_name"],
        data["email"],
        data["phone"],
        data["address"],
        data["city"],
        data["state"],
        data["country"],
        data["postal_code"],
        data["date_of_birth"],
        data["gender"]
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for("users"))

# page to show all users
@app.route("/users")
def users():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM user_forms")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("users.html", users=users)

# run app
if __name__ == "__main__":
    app.run(debug=True)
