
from flask import Flask, render_template, request

from . import algorithms, process


# Create the Flask application
app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)


# Home page
@app.route("/")
def home():

    return render_template(
        "index.html",
        algorithms=algorithms(),
        result=None,
        error=None
    )


# Encryption and decryption
@app.route("/process", methods=["POST"])
def handle_process():

    text = request.form.get("text", "")
    algorithm = request.form.get("algorithm", "")
    mode = request.form.get("mode", "")
    key = request.form.get("key", "")

    try:

        # Check whether the selected algorithm exists
        available_algorithms = {
            item["id"]: item for item in algorithms()
        }

        if algorithm not in available_algorithms:
            raise ValueError("Please select a valid algorithm.")

        selected = available_algorithms[algorithm]

        # Check required keys
        if selected["key_type"] is not None and not key.strip():
            raise ValueError("Please enter a key.")

        # Call your existing cipher code
        result = process(
            algorithm,
            mode,
            text,
            key if key.strip() else None
        )

        return render_template(
            "index.html",
            algorithms=algorithms(),
            result=result,
            error=None
        )

    except (ValueError, TypeError) as e:

        return render_template(
            "index.html",
            algorithms=algorithms(),
            result=None,
            error=str(e)
        )


# Run the application
if __name__ == "__main__":
    app.run(debug=True)
