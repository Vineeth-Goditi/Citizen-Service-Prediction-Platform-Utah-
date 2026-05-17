import os
import sys
import joblib
import pandas as pd

from flask import Flask, request, jsonify

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.preprocessing.preprocess import preprocess_data
from src.features.feature_engineering import create_features

app = Flask(__name__)

model = joblib.load('models/random_forest.pkl')


@app.route('/')
def home():
    return {'message': 'State of Utah ML API Running'}


@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    input_df = pd.DataFrame([data])

    input_df['resolved'] = 0
    input_df['request_id'] = 0

    input_df = preprocess_data(input_df)
    input_df = create_features(input_df)

    expected_columns = [
        'citizen_age',
        'request_priority',
        'response_time_hours',
        'escalated',
        'previous_requests',
        'satisfaction_score',
        'region_North',
        'region_South',
        'region_West',
        'service_type_Transport',
        'service_type_Utilities',
        'service_type_Housing',
        'department_Housing',
        'department_Public Health',
        'department_Transport'
    ]

    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[expected_columns]

    prediction = model.predict(input_df)

    return jsonify({
        'prediction': int(prediction[0])
    })


if __name__ == '__main__':
    app.run(debug=True)
