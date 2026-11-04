import joblib

from backend.app.ml.feature_extractor import extract_features


model = joblib.load(
    "backend/app/ml/model/password_model.pkl"
)


strength_map = {
    0: "weak",
    1: "medium",
    2: "strong"
}


def predict_strength(password):

    features = extract_features(password)

    prediction = model.predict([features])

    result = strength_map[prediction[0]]

    return result