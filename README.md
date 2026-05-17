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

## Tech Stack

- Python
- Scikit-learn
- Pandas
- NumPy
- Flask
- PostgreSQL
- AWS S3
- AWS Glue
- AWS Lambda
- Docker

## Project Structure

```text
state-utah-ml-platform/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── outputs/
│
├── models/
│   └── random_forest.pkl
│
├── src/
│   ├── ingestion/
│   ├── preprocessing/
│   ├── features/
│   ├── training/
│   ├── evaluation/
│   ├── api/
│   └── utils/
│
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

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

## Example Response

```json
{
  "prediction": 1
}
```

## Docker Support

Build Docker image:

```bash
docker build -t state-utah-ml-platform .
```

Run Docker container:

```bash
docker run -p 5000:5000 state-utah-ml-platform
```

## AWS Architecture

- AWS Glue for ETL workflows
- Amazon S3 for data lake storage
- AWS Lambda for serverless inference
- API Gateway for API exposure
- CloudWatch for monitoring
- IAM for secure access control

## Machine Learning Workflow

```text
Citizen Data Sources
        ↓
AWS Glue ETL Pipelines
        ↓
Amazon S3 Data Lake
        ↓
Data Preprocessing
        ↓
Feature Engineering
        ↓
Scikit-learn ML Models
        ↓
Model Evaluation
        ↓
Serialized Model
        ↓
Flask REST API
        ↓
Prediction Service
```

## Model Evaluation

The project includes:

- Accuracy measurement
- Confusion matrix evaluation
- Hyperparameter tuning with GridSearchCV
- Cross-validation workflows

## Future Enhancements

- MLflow integration
- CI/CD pipelines
- Kubernetes deployment
- Streamlit dashboard
- Real-time monitoring
- Drift detection

## Author

### Vineeth Goditi

GenAI Engineer | AI/ML Engineer | Enterprise AI Systems

- Python
- Machine Learning
- AWS Cloud
- Generative AI
- MLOps
- Scalable AI Platforms
