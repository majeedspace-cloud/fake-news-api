# Fake News Detector API

A production-ready REST API for fake news detection 
built with FastAPI and BERT.

## Live Demo
[Gradio App](https://huggingface.co/spaces/ABMajeed2025/fake-news-detector)

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Health check |
| POST | /predict | Predict fake or real |

## Example Request
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"text": "your news article here"}'
```

## Example Response
```json
{
  "label": "FAKE",
  "confidence": 0.9999,
  "fake_probability": 0.9999,
  "real_probability": 0.0001
}
```

## Tech Stack
- FastAPI
- BERT (bert-base-uncased)
- HuggingFace Transformers
- PyTorch
- Uvicorn

## Run Locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Author
Abdul Majeed  
[HuggingFace](https://huggingface.co/ABMajeed2025) | 
[GitHub](https://github.com/majeedspace-cloud)