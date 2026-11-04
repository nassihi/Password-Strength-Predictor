import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

from backend.app.ml.feature_extractor import extract_features


# lecture dataset

df = pd.read_csv(
    "backend/app/data.csv",
    engine="python",
    on_bad_lines="skip"
)
# supprimer valeurs nulles

df = df.dropna()

# convertir password en string

df["password"] = df["password"].astype(str)


# features

X = df["password"]

X_features = X.apply(extract_features).tolist()


# labels

y = df["strength"]


# split

X_train, X_test, y_train, y_test = train_test_split(
    X_features,
    y,
    test_size=0.2,
    random_state=42
)


# model

model = LogisticRegression()


# training

model.fit(X_train, y_train)


# prediction

y_pred = model.predict(X_test)


# accuracy

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)


# save model

joblib.dump(model, "backend/app/ml/model/password_model.pkl")

print("Model saved successfully")