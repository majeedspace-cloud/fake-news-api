from fastapi import FastAPI
from pydantic import BaseModel
from app.model import predict

app = FastAPI(
    title="Fake News Detector API",
    description="BERT-based fake news detection REST API",
    version="1.0.0"
)

# Input structure
class NewsInput(BaseModel):
    text: str

# Output structure
class PredictionOutput(BaseModel):
    label: str
    confidence: float
    fake_probability: float
    real_probability: float

@app.get("/")
def home():
    return {"message": "Fake News Detector API is running!"}

@app.post("/predict", response_model=PredictionOutput)
def predict_news(input: NewsInput):
    result = predict(input.text)
    return result