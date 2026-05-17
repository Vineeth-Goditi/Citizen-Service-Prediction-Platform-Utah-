import os
import sys
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import GridSearchCV

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.preprocessing.preprocess import preprocess_data
from src.features.feature_engineering import create_features


def train():
    df = pd.read_csv('data/raw/citizen_service_requests.csv')

    df = preprocess_data(df)
    df = create_features(df)

    X = df.drop(['resolved', 'request_id'], axis=1)
    y = df['resolved']

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier(random_state=42)

    params = {
        'n_estimators': [100],
        'max_depth': [5, 10]
    }

    grid = GridSearchCV(model, params, cv=3)
    grid.fit(X_train, y_train)

    predictions = grid.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print(f'Accuracy: {accuracy}')

    os.makedirs('models', exist_ok=True)

    joblib.dump(grid.best_estimator_, 'models/random_forest.pkl')

    print('Model saved successfully.')


if __name__ == '__main__':
    train()
