from flask import Flask, render_template, request, redirect, session
from db import Base, engine, SessionLocal
import models
import PyPDF2
import docx
import json
from ai import analyze_resume

import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

Base.metadata.create_all(bind=engine)

#Home

@app.route("/")
def home():
    session.clear()          # Clear previous login
    return redirect("/login")

#---SIGNUP
@app.route("/signup", methods=["GET", "POST"])
def signup():
    db = SessionLocal()

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        existing_user = db.query(models.User).filter_by(email=email).first()

        if existing_user:
            return "User already exists"

        user = models.User(
            email=email,
            password=password
        )

        db.add(user)
        db.commit()

        return redirect("/login")

    return render_template("signup.html")

#LOGIN-------

@app.route("/login", methods=["GET", "POST"])
def login():
    db = SessionLocal()

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        # Check email and password
        user = db.query(models.User).filter_by(
            email=email,
            password=password
        ).first()

        if user:
            session["user"] = user.email
            db.close()
            return redirect("/dashboard")

        db.close()
        return render_template(
            "login.html",
            error="Invalid email or password"
        )

    db.close()
    return render_template("login.html")


#DASHBOARD---------
# DASHBOARD
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect("/login")

    db = SessionLocal()
    result = None

    if request.method == "POST":
        user_goal = request.form.get("role")
        resume_text = request.form.get("resume")
        file = request.files.get("file")

        # Read uploaded file
        if file and file.filename:

            if file.filename.lower().endswith(".pdf"):
                try:
                    pdf_reader = PyPDF2.PdfReader(file)
                    resume_text = ""

                    for page in pdf_reader.pages:
                        resume_text += page.extract_text() or ""

                except Exception as e:
                    result = {"error": f"PDF Error: {e}"}

            elif file.filename.lower().endswith(".docx"):
                try:
                    doc = docx.Document(file)
                    resume_text = ""

                    for para in doc.paragraphs:
                        resume_text += para.text + "\n"

                except Exception as e:
                    result = {"error": f"DOCX Error: {e}"}

        if resume_text and user_goal and result is None:
            try:
                result = analyze_resume(resume_text, user_goal)

                user = db.query(models.User).filter_by(
                    email=session["user"]
                ).first()

                report = models.Report(
                user_id=user.id,
                resume_text=resume_text,
                result=json.dumps(result)
            )

                db.add(report)
                db.commit()

            except Exception as e:
                db.rollback()
                result = {"error": f"AI Error: {e}"}

    db.close()

    return render_template(
        "dashboard.html",
        user=session["user"],
        result=result
    )

    
#HISTORY---------
# HISTORY
@app.route("/history")
def history():
    # Check if user is logged in
    if "user" not in session:
        return redirect("/login")

    db = SessionLocal()

    # Get logged-in user
    user = db.query(models.User).filter_by(email=session["user"]).first()

    if not user:
        return redirect("/login")

    # Get all reports of this user
    reports = db.query(models.Report).filter_by(user_id=user.id).all()

    # Convert JSON string to Python dictionary
    parsed_reports = []

    for r in reports:
        try:
            parsed_result = json.loads(r.result)
        except:
            parsed_result = {}

        parsed_reports.append({
        "resume": r.resume_text,
        "result": parsed_result
        })

    db.close()

    return render_template(
        "history.html",
        reports=parsed_reports
    )
#LOGOUT ROUTE------

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


if __name__ == "__main__":
    app.run()
