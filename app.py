from flask import Flask, render_template, request, redirect, url_for
from timetable import generate_timetable

app = Flask(__name__)

faculty_list = []


@app.route("/", methods=["GET", "POST"])
def home():

    global faculty_list

    timetable = None
    clashes = []

    if request.method == "POST":

        action = request.form.get("action")

        # ADD ENTRY
        if action == "add_faculty":

            faculty_list.append({

                "sem_type":
                    request.form.get("sem_type"),

                "semester":
                    request.form.get("semester"),

                "section":
                    request.form.get("section"),

                "teacher":
                    request.form.get("teacher"),

                "subject":
                    request.form.get("subject"),

                "day":
                    request.form.get("day"),

                "period":
                    request.form.get("period")
            })

            return redirect(url_for("home"))

        # GENERATE TIMETABLE
        elif action == "generate":

            timetable, clashes = generate_timetable(
                faculty_list
            )

            return render_template(
                "index.html",
                faculty_list=faculty_list,
                timetable=timetable,
                clashes=clashes
            )

    return render_template(
        "index.html",
        faculty_list=faculty_list,
        timetable=None,
        clashes=[]
    )


@app.route("/delete/<int:index>")
def delete_entry(index):

    global faculty_list

    if 0 <= index < len(faculty_list):
        faculty_list.pop(index)

    return redirect(url_for("home"))


@app.route("/clear")
def clear_all():

    global faculty_list

    faculty_list.clear()

    return redirect(url_for("home"))


if __name__ == "__main__":

    app.run(
        debug=True
    )