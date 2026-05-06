import os
import sys
from dataclasses import dataclass

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from src.exception import CustomException
from src.logger import logging
from src.utils import save_object


@dataclass
class ModelTrainerConfig:
    trained_model_file_path: str = os.path.join("artifacts", "model.pkl")
    deployment_model_file_path: str = os.path.join("model", "iris_model.pkl")


class ModelTrainer:
    def __init__(self):
        self.model_trainer_config = ModelTrainerConfig()

    def initiate_model_trainer(self, train_array, test_array, y_train, y_test):
        """Train Random Forest and persist the fitted estimator."""
        logging.info("Starting model training")
        try:
            model = RandomForestClassifier(
                n_estimators=150,
                max_depth=5,
                min_samples_split=2,
                random_state=42,
                class_weight="balanced",
            )
            model.fit(train_array, y_train)
            y_pred = model.predict(test_array)
            accuracy = accuracy_score(y_test, y_pred)

            logging.info("Model accuracy: %.4f", accuracy)
            logging.info("Classification report:\n%s", classification_report(y_test, y_pred))
            logging.info("Confusion matrix:\n%s", confusion_matrix(y_test, y_pred))

            save_object(self.model_trainer_config.trained_model_file_path, model)
            save_object(self.model_trainer_config.deployment_model_file_path, model)
            return accuracy
        except Exception as exc:
            logging.error("Model training failed")
            raise CustomException(exc, sys)


if __name__ == "__main__":
    from src.components.data_ingestion import DataIngestion
    from src.components.data_transformation import DataTransformation

    train_data_path, test_data_path = DataIngestion().initiate_data_ingestion()
    (
        train_arr,
        test_arr,
        y_train_arr,
        y_test_arr,
        _,
        _,
    ) = DataTransformation().initiate_data_transformation(train_data_path, test_data_path)
    score = ModelTrainer().initiate_model_trainer(
        train_arr, test_arr, y_train_arr, y_test_arr
    )
    print(f"Training completed. Accuracy: {score:.2%}")
