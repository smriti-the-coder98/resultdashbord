from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

FILE = "students.json"

def load_students():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)

def save_students(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/")
def home():
    students = load_students()
    return render_template("index.html", students=students)

@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"]
        math = int(request.form["math"])
        science = int(request.form["science"])
        english = int(request.form["english"])

        total = math + science + english
        percentage = total / 3

        result = "Pass" if percentage >= 40 else "Fail"

        student = {
            "name": name,
            "math": math,
            "science": science,
            "english": english,
            "total": total,
            "percentage": round(percentage, 2),
            "result": result
        }

        students = load_students()
        students.append(student)

        save_students(students)

        return redirect("/")

    return render_template("add.html")

if __name__ == "__main__":
    app.run(debug=True)