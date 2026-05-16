from fastapi import FastAPI
from pydantic import BaseModel

import torch
import torch.nn.functional as F

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

app = FastAPI()

model_path = "phobert_model"

tokenizer = AutoTokenizer.from_pretrained(model_path)

model = AutoModelForSequenceClassification.from_pretrained(
    model_path
)

model.eval()

label_map = {
    0: "REFUTED",
    1: "SUPPORTED"
}


class FactRequest(BaseModel):
    claim: str
    evidence: str


@app.get("/")
def home():

    return {
        "message": "Vietnamese Fact Checking API"
    }


@app.post("/predict")
def predict(data: FactRequest):

    inputs = tokenizer(
        data.claim,
        data.evidence,
        return_tensors="pt",
        truncation=True,
        padding="max_length",
        max_length=256
    )

    with torch.no_grad():

        outputs = model(**inputs)

        probabilities = F.softmax(
            outputs.logits,
            dim=1
        )

        predicted_class = torch.argmax(
            probabilities,
            dim=1
        ).item()

    return {
        "predicted_label": label_map[predicted_class],
        "class_id": predicted_class,
        "probabilities": probabilities.tolist()[0]
    }

