import os
import sys

import pandas as pd

from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
from networksecurity.utils.main_utils.utils import load_object
from networksecurity.utils.ml_utils.model.estimator import NetworkModel

PREPROCESSOR_PATH = os.path.join("final_models", "preprocessor.pkl")
MODEL_PATH = os.path.join("final_models", "model.pkl")
PREDICTION_OUTPUT_DIR = "prediction_output"
PREDICTION_OUTPUT_FILE_NAME = "output.csv"


def run_batch_prediction(dataframe: pd.DataFrame) -> pd.DataFrame:
    try:
        preprocessor = load_object(PREPROCESSOR_PATH)
        model = load_object(MODEL_PATH)
        network_model = NetworkModel(preprocessor=preprocessor, model=model)

        logging.info("Running batch prediction")
        y_pred = network_model.predict(dataframe)

        result_df = dataframe.copy()
        result_df["predicted_column"] = y_pred

        os.makedirs(PREDICTION_OUTPUT_DIR, exist_ok=True)
        result_df.to_csv(os.path.join(PREDICTION_OUTPUT_DIR, PREDICTION_OUTPUT_FILE_NAME), index=False)

        return result_df
    except Exception as e:
        raise NetworkSecurityException(e, sys) from e
