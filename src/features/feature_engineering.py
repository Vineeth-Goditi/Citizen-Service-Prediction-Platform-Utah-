import pandas as pd


def create_features(df):
    priority_map = {
        'Low': 1,
        'Medium': 2,
        'High': 3
    }

    df['request_priority'] = df['request_priority'].map(priority_map)

    categorical_cols = ['region', 'service_type', 'department']

    df = pd.get_dummies(
        df,
        columns=categorical_cols,
        drop_first=True
    )

    return df
