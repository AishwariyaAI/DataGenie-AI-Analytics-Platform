def get_summary(df):

    return f"""
Rows: {df.shape[0]}

Columns: {df.shape[1]}

Column Names:

{', '.join(df.columns)}
"""