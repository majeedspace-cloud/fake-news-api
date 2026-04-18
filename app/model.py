import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_PATH = "./fake-news-model"

# Load once when server starts
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()

def predict(text: str) -> dict:
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=256,
        padding="max_length"
    )
    
    with torch.no_grad():
        outputs = model(**inputs)
    
    probs = torch.softmax(outputs.logits, dim=1).squeeze()
    labels = ["FAKE", "REAL"]
    predicted_label = labels[torch.argmax(probs).item()]
    confidence = torch.max(probs).item()
    
    return {
        "label": predicted_label,
        "confidence": round(confidence, 4),
        "fake_probability": round(probs[0].item(), 4),
        "real_probability": round(probs[1].item(), 4)
    }