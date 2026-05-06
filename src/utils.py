import os
import pickle
import sys

from src.exception import CustomException
from src.logger import logging


def save_object(file_path: str, obj) -> None:
    """Persist a Python object with pickle."""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "wb") as file_obj:
            pickle.dump(obj, file_obj)
        logging.info("Object saved successfully at %s", file_path)
    except Exception as exc:
        logging.error("Failed to save object at %s", file_path)
        raise CustomException(exc, sys)


def load_object(file_path: str):
    """Load a pickled Python object."""
    try:
        with open(file_path, "rb") as file_obj:
            obj = pickle.load(file_obj)
        logging.info("Object loaded successfully from %s", file_path)
        return obj
    except Exception as exc:
        logging.error("Failed to load object from %s", file_path)
        raise CustomException(exc, sys)
