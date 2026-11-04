from fastapi import APIRouter

from backend.app.schemas.password_shema import PasswordRequest
from backend.app.services.password_service import predict_password_strength

router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "ok"
    }


@router.post("/predict")
def predict(request: PasswordRequest):

    result = predict_password_strength(request.password)

    return {
        "password": request.password,
        "strength": result
    }