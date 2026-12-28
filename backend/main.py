import json
from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware
from model_builder import build_model
from train import train_model
from train import (
    train_model,
    SimpleCNN
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Backend is working!"
    }

@app.post("/architecture")
def receive_architecture(data: dict):

    model = build_model(data)

    print("\n=== GENERATED MODEL ===\n")

    print(model)

    return {
        "status": "received",
        "layer_count": len(data["layers"]),
        "model": str(model)
    }

@app.post("/train")
def train(data: dict):

    try:
        if data.get("dataset") != "MNIST":
            raise HTTPException(
                status_code=400,
                detail="Only MNIST is currently supported."
            )

        if not data.get("layers"):
            raise HTTPException(
                status_code=400,
                detail="Please add layers before training."
            )

        model = build_model(data)

        import torch

        model.eval()

        with torch.no_grad():
            dummy_input = torch.zeros(1, 1, 28, 28)
            output = model(dummy_input)

        if output.shape != (1, 10):
            raise HTTPException(
                status_code=400,
                detail=f"Expected output shape (1, 10), got {tuple(output.shape)}."
            )

        epochs = data.get("epochs", 3)

        if type(epochs) is not int or not 1 <= epochs <= 10:
            raise HTTPException(
                status_code=400,
                detail="Epochs must be an integer between 1 and 10."
            )

        results = train_model(model, epochs=epochs)

        return {
            "status": "completed",
            "model": str(model),
            "results": results
        }

    except HTTPException:
        raise

    except (RuntimeError, ValueError, KeyError, TypeError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )