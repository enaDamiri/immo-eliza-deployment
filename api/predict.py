import joblib
import pandas as pd

# Load preprocessing pipeline (handles all transformations)
pipeline = joblib.load("models/preprocessing.pkl")

# Load trained model
model = joblib.load("models/XGBoost.pkl")


def predict(input_data: dict):
    """
    Takes raw user input (from FastAPI) and returns a predicted price.
    """

    # Convert dict to DataFrame
    df = pd.DataFrame([input_data])

    # Apply the preprocessing pipeline
    df_processed = pipeline.transform(df)

    # Predict using the trained model
    prediction = model.predict(df_processed)[0]

    return float(prediction)