import os
import sys
from dataclasses import dataclass

import pandas as pd

from src.exception import CustomException
from src.logger import logging
from src.utils import load_object


SPECIES_DETAILS = {
    "setosa": {
        "display_name": "Setosa",
        "image": "setosa.svg",
        "description": (
            "Iris setosa is known for compact petals, broad sepals, and excellent "
            "separation from the other Iris species in measurement-based models."
        ),
        "fact": "Setosa usually has the shortest petals in the classic Iris dataset.",
    },
    "versicolor": {
        "display_name": "Versicolor",
        "image": "versicolor.svg",
        "description": (
            "Iris versicolor sits between Setosa and Virginica in many petal and "
            "sepal measurements, making it a useful test for classification boundaries."
        ),
        "fact": "Versicolor often overlaps with Virginica, so confidence is especially useful.",
    },
    "virginica": {
        "display_name": "Virginica",
        "image": "virginica.svg",
        "description": (
            "Iris virginica generally has longer petals and larger blooms, which helps "
            "the Random Forest identify it from measurement patterns."
        ),
        "fact": "Virginica commonly has the largest petal length values in the dataset.",
    },
}


@dataclass
class CustomData:
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

    def get_data_as_data_frame(self) -> pd.DataFrame:
        try:
            data = {
                "sepal length (cm)": [self.sepal_length],
                "sepal width (cm)": [self.sepal_width],
                "petal length (cm)": [self.petal_length],
                "petal width (cm)": [self.petal_width],
            }
            return pd.DataFrame(data)
        except Exception as exc:
            raise CustomException(exc, sys)


class PredictPipeline:
    def __init__(self):
        self.model_path = os.path.join("model", "iris_model.pkl")
        self.preprocessor_path = os.path.join("artifacts", "preprocessor.pkl")
        self.label_encoder_path = os.path.join("artifacts", "label_encoder.pkl")

    def predict(self, features: pd.DataFrame) -> dict:
        logging.info("Starting prediction for payload: %s", features.to_dict("records"))
        try:
            model = load_object(self.model_path)
            preprocessor = load_object(self.preprocessor_path)
            label_encoder = load_object(self.label_encoder_path)

            transformed_features = preprocessor.transform(features)
            prediction_index = model.predict(transformed_features)[0]
            probabilities = model.predict_proba(transformed_features)[0]
            confidence = round(float(probabilities[prediction_index]) * 100, 2)
            species_key = label_encoder.inverse_transform([prediction_index])[0]
            details = SPECIES_DETAILS[species_key]

            logging.info(
                "Prediction completed: %s with %.2f%% confidence",
                details["display_name"],
                confidence,
            )
            return {
                "species": details["display_name"],
                "confidence": confidence,
                "image": details["image"],
                "description": details["description"],
                "fact": details["fact"],
            }
        except Exception as exc:
            logging.error("Prediction failed")
            raise CustomException(exc, sys)
