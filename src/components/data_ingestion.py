import os
import sys
from dataclasses import dataclass

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

from src.exception import CustomException
from src.logger import logging


@dataclass
class DataIngestionConfig:
    raw_data_path: str = os.path.join("artifacts", "iris.csv")
    train_data_path: str = os.path.join("artifacts", "train.csv")
    test_data_path: str = os.path.join("artifacts", "test.csv")


class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()

    def initiate_data_ingestion(self):
        """Load the Iris dataset and create raw, train, and test CSV files."""
        logging.info("Starting data ingestion")
        try:
            iris = load_iris(as_frame=True)
            df = iris.frame.copy()
            df.rename(columns={"target": "species"}, inplace=True)
            df["species"] = df["species"].map(dict(enumerate(iris.target_names)))

            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path), exist_ok=True)
            df.to_csv(self.ingestion_config.raw_data_path, index=False)
            logging.info("Raw dataset saved at %s", self.ingestion_config.raw_data_path)

            train_set, test_set = train_test_split(
                df, test_size=0.2, random_state=0, stratify=df["species"]
            )
            train_set.to_csv(self.ingestion_config.train_data_path, index=False)
            test_set.to_csv(self.ingestion_config.test_data_path, index=False)

            logging.info("Train and test datasets saved successfully")
            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path,
            )
        except Exception as exc:
            logging.error("Data ingestion failed")
            raise CustomException(exc, sys)
