from backend.app.ml.predictor import predict_strength


def predict_password_strength(password):

    result = predict_strength(password)

    return result