import plotly.express as px

def generate_chart(result):

    if not hasattr(result, "reset_index"):
        return None

    df_chart = result.reset_index()

    if len(df_chart.columns) < 2:
        return None

    x_col = df_chart.columns[0]
    y_col = df_chart.columns[1]

    fig = px.bar(
        df_chart,
        x=x_col,
        y=y_col,
        title="Analysis Result"
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        height=600
    )

    return fig