from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge

from inference import InvalidImageError, predict_image


app = Flask(__name__, static_folder="static", template_folder="templates")
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


@app.errorhandler(RequestEntityTooLarge)
def handle_file_too_large(_error):
    return jsonify({"error": "Please upload an image smaller than 10 MB."}), 413


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    file = request.files.get("image")
    if file is None or not file.filename:
        return jsonify({"error": "Please choose an image to classify."}), 400

    try:
        result = predict_image(file.read())
    except InvalidImageError as error:
        return jsonify({"error": str(error)}), 400
    except FileNotFoundError as error:
        app.logger.exception("Model files are missing")
        return jsonify({"error": str(error)}), 500
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify(
            {"error": "The image could not be classified. Please try another image."}
        ), 500

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
