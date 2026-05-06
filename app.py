import sys

from flask import Flask, jsonify, render_template, request

from src.exception import CustomException
from src.logger import logging
from src.pipeline.prediction_pipeline import CustomData, PredictPipeline


app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    logging.info("Home page requested")
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        payload = request.get_json() if request.is_json else request.form
        data = CustomData(
            sepal_length=float(payload.get("sepal_length")),
            sepal_width=float(payload.get("sepal_width")),
            petal_length=float(payload.get("petal_length")),
            petal_width=float(payload.get("petal_width")),
        )

        input_df = data.get_data_as_data_frame()
        result = PredictPipeline().predict(input_df)
        return jsonify({"success": True, "prediction": result})
    except Exception as exc:
        wrapped_error = CustomException(exc, sys)
        logging.error("Prediction route error: %s", wrapped_error)
        return jsonify({"success": False, "error": str(exc)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
