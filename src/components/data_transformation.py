import os
import sys
from dataclasses import dataclass

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import LabelEncoder, StandardScaler

from src.exception import CustomException
from src.logger import logging
from src.utils import save_object


@dataclass
class DataTransformationConfig:
    preprocessor_obj_file_path: str = os.path.join("artifacts", "preprocessor.pkl")
    label_encoder_file_path: str = os.path.join("artifacts", "label_encoder.pkl")


class DataTransformation:
    def __init__(self):
        self.transformation_config = DataTransformationConfig()

    def get_data_transformer_object(self) -> ColumnTransformer:
        """Create preprocessing object for numeric Iris measurements."""
        numeric_features = [
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)",
        ]
        return ColumnTransformer(
            transformers=[("scaler", StandardScaler(), numeric_features)],
            remainder="drop",
        )

    def initiate_data_transformation(self, train_path: str, test_path: str):
        logging.info("Starting data transformation")
        try:
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)

            target_column_name = "species"
            input_feature_train_df = train_df.drop(columns=[target_column_name])
            target_feature_train_df = train_df[target_column_name]
            input_feature_test_df = test_df.drop(columns=[target_column_name])
            target_feature_test_df = test_df[target_column_name]

            preprocessing_obj = self.get_data_transformer_object()
            label_encoder = LabelEncoder()

            input_feature_train_arr = preprocessing_obj.fit_transform(input_feature_train_df)
            input_feature_test_arr = preprocessing_obj.transform(input_feature_test_df)
            target_feature_train_arr = label_encoder.fit_transform(target_feature_train_df)
            target_feature_test_arr = label_encoder.transform(target_feature_test_df)

            save_object(self.transformation_config.preprocessor_obj_file_path, preprocessing_obj)
            save_object(self.transformation_config.label_encoder_file_path, label_encoder)
            logging.info("Preprocessor and label encoder saved successfully")

            return (
                input_feature_train_arr,
                input_feature_test_arr,
                target_feature_train_arr,
                target_feature_test_arr,
                preprocessing_obj,
                label_encoder,
            )
        except Exception as exc:
            logging.error("Data transformation failed")
            raise CustomException(exc, sys)
