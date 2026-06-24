def analyze_quality(df):

    return {
        "Missing Values": int(
            df.isnull().sum().sum()
        ),
        "Duplicate Rows": int(
            df.duplicated().sum()
        )
    }