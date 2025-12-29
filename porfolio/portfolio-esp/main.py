from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# -------------------------
# CREAR TABLA (una vez)
# -------------------------
def crear_tabla():
    conn = sqlite3.connect("feedback.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL,
        text TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

crear_tabla()

# -------------------------
# RUTA PRINCIPAL
# -------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    button_python = False
    button_discord = False
    button_html = False
    button_db = False

    if request.method == "POST":

        # BOTONES DE SKILLS
        if "button_python" in request.form:
            button_python = True
        if "button_discord" in request.form:
            button_discord = True
        if "button_html" in request.form:
            button_html = True
        if "button_db" in request.form:
            button_db = True

        # FEEDBACK
        if "email" in request.form and "text" in request.form:
            email = request.form["email"]
            text = request.form["text"]

            conn = sqlite3.connect("feedback.db")
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO feedback (email, text) VALUES (?, ?)",
                (email, text)
            )
            conn.commit()
            conn.close()

            return redirect("/")

    return render_template(
        "index.html",
        button_python=button_python,
        button_discord=button_discord,
        button_html=button_html,
        button_db=button_db
    )

# -------------------------
# RUN
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
