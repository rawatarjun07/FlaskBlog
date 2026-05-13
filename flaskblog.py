from flask import Flask, render_template, url_for, flash, redirect
from forms import Registration_Form, Login_Form
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from models import User, Post

app = Flask(__name__)
app.config["SECRET_KEY"] = "97407082dbf9e06426095f1829b2834a"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)



Posts = [
    {
        "author": "Arjun Rawat",
        "title": "flaskBlog",
        "content": "First",
        "date_posted": "20April, 2026",
    },
    {
        "author": "Jane Doe",
        "title": "Blog 2",
        "content": "Second",
        "date_posted": "18 May, 2026",
    },
]


@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html", posts=Posts)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/login", methods=["POST", "GET"])
def login():
    form = Login_Form()
    if form.email.data == "arjun@gmail.com" and form.password.data == "12345678":
        flash(f"Account logged In with {form.email.data} successfully", "success")
        return redirect(url_for("home"))
    else:
        flash("Login Failed. Please Check your credentials", "danger")
    return render_template("login.html", title="Login", form=form)


@app.route("/register", methods=["POST", "GET"])
def register():
    form = Registration_Form()
    if form.validate_on_submit():
        flash(f"Account created for {form.username.data} successfully", "success")
        return redirect(url_for("home"))
    return render_template("register.html", title="Register", form=form)


if __name__ == "__main__":
    app.run(debug=True)
