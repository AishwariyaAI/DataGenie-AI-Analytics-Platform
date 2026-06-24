import streamlit as st
import pandas as pd
import time

from src.data_loader import load_data
from src.query_engine import generate_pandas_query
from src.chart_generator import generate_chart
from src.insight_generator import generate_insight
from src.data_summary import get_summary
from src.data_quality import analyze_quality

# ---------------------------
# Page Config
# ---------------------------

st.set_page_config(
    page_title="DataGenie AI Analytics Platform",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------
# Session State
# ---------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------------------
# Sidebar
# ---------------------------

with st.sidebar:

    st.title("🤖 DataGenie")

    st.caption(
        "Natural Language Business Intelligence"
    )

    st.divider()

    st.subheader("📜 Query History")

    if len(st.session_state.history) == 0:

        st.info("No queries yet")

    else:

        for i, q in enumerate(
            reversed(st.session_state.history[-10:]),
            start=1
        ):

            st.write(f"{i}. {q}")
# ---------------------------
# Header
# ---------------------------

st.markdown("""
# 🤖 DataGenie AI Analytics Platform

### Natural Language Business Intelligence Powered by LLMs

Upload a dataset, ask questions in plain English, generate visualizations, and receive AI-driven business insights.
""")

# ---------------------------
# Upload Dataset
# ---------------------------

uploaded_file = st.file_uploader(
    "📁 Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = load_data()

# ---------------------------
# Dynamic Columns
# ---------------------------

columns = "\n".join(df.columns)

# ---------------------------
# Dataset Preview
# ---------------------------

st.write("## Dataset Preview")
st.dataframe(df, use_container_width=True)

# ---------------------------
# Dataset Metrics
# ---------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Rows",
        f"{df.shape[0]:,}"
    )

with col2:
    st.metric(
        "Columns",
        df.shape[1]
    )

with col3:
    st.metric(
        "Numeric Columns",
        len(df.select_dtypes(include="number").columns)
    )

# ---------------------------
# Dataset Summary
# ---------------------------

with st.expander("📊 Dataset Summary"):
    st.write(get_summary(df))

# ---------------------------
# Data Quality
# ---------------------------

quality = analyze_quality(df)

st.write("## Data Quality")

dq1, dq2 = st.columns(2)

with dq1:
    st.metric(
        "Missing Values",
        quality["Missing Values"]
    )

with dq2:
    st.metric(
        "Duplicate Rows",
        quality["Duplicate Rows"]
    )

# ---------------------------
# Dataset Columns
# ---------------------------

with st.expander("📋 Dataset Columns"):

    for col in df.columns:
        st.write(f"• {col}")

# ---------------------------
# Suggested Questions
# ---------------------------

st.info("""
💡 Try These Questions

• Top 10 products by sales
• Which category has highest profit?
• Compare profit by region
• Show monthly sales trend
• Show sales by state
• Top 5 cities by sales
• Generate dashboard
""")

# ---------------------------
# Question Input
# ---------------------------

question = st.text_input(
    "Ask a question",
    placeholder="Show top 10 products by sales"
)

# ---------------------------
# Analyze
# ---------------------------

if st.button("Analyze", width="content"):

    if not question.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        try:

            # Dashboard Mode
            if "dashboard" in question.lower():

                st.subheader(
                    "📊 Executive Dashboard"
                )

                dash1, dash2, dash3 = st.columns(3)

                if "Sales" in df.columns:
                    with dash1:
                        st.metric(
                            "Total Sales",
                            f"${df['Sales'].sum():,.0f}"
                        )

                if "Profit" in df.columns:
                    with dash2:
                        st.metric(
                            "Total Profit",
                            f"${df['Profit'].sum():,.0f}"
                        )

                with dash3:
                    st.metric(
                        "Total Records",
                        f"{len(df):,}"
                    )

            start = time.time()

            # Generate Query
            query = generate_pandas_query(
                question,
                columns
            )

            query = query.replace(
                "```python",
                ""
            )

            query = query.replace(
                "```",
                ""
            )

            query = query.strip()

            st.write(
                "## Generated Pandas Query"
            )

            st.code(
                query,
                language="python"
            )

            # Execute Query
            result = eval(
                query,
                {"df": df}
            )

            end = time.time()

            st.success(
                f"Completed in {round(end-start, 2)} seconds"
            )

            if question not in st.session_state.history:
               st.session_state.history.append(question)

               st.rerun()


            # Results
            st.write("## Results")

            if hasattr(result, "reset_index"):

                display_result = result.reset_index()

                st.dataframe(
                    display_result,
                    use_container_width=True
                )

                csv = display_result.to_csv(
                    index=False
                )

                st.download_button(
                    "📥 Download Results",
                    csv,
                    file_name="analysis.csv",
                    mime="text/csv"
                )

            else:

                st.write(result)

            # Visualization
            try:

                chart = generate_chart(
                    result
                )

                if chart:

                    st.write(
                        "## 📈 Visualization"
                    )

                    st.plotly_chart(
                        chart,
                        use_container_width=True
                    )

            except Exception:
                st.info(
                    "Visualization not available."
                )

            # AI Insights
            try:

                insight = generate_insight(
                    result
                )

                st.write(
                    "## 🧠 AI Insights"
                )

                st.markdown(
                    insight
                )

            except Exception:
                st.info(
                    "Unable to generate insights."
                )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )