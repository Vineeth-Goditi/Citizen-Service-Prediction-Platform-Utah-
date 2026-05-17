# State of Utah – Citizen Service Prediction Platform

Enterprise-style Machine Learning platform inspired by government analytics environments.

## Features

- End-to-end ML workflow
- Data preprocessing and feature engineering
- Random Forest classification
- Hyperparameter tuning
- Flask REST API
- Docker support
- AWS-ready architecture

## Setup

```bash
pip install -r requirements.txt
```

## Train the Model

```bash
python src/training/train_model.py
```

## Run the API

```bash
python src/api/app.py
```

## API Endpoint

POST `/predict`

Example JSON:

```json
{
  "citizen_age": 45,
  "region": "North",
  "service_type": "Healthcare",
  "request_priority": "High",
  "response_time_hours": 12,
  "escalated": 0,
  "department": "Public Health",
  "previous_requests": 2,
  "satisfaction_score": 4
}
```
