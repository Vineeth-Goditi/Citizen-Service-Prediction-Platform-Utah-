from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


def preprocess_data(df):
    numeric_cols = [
        'citizen_age',
        'response_time_hours',
        'previous_requests',
        'satisfaction_score'
    ]

    imputer = SimpleImputer(strategy='mean')
    df[numeric_cols] = imputer.fit_transform(df[numeric_cols])

    scaler = StandardScaler()
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

    return df
