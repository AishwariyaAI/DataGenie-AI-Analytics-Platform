# src/insight_generator.py

from src.llm import llm

def generate_insight(result):

    prompt = f"""
Analyze this business data.

Data:
{result}

Provide:

1. Key Findings
2. Trends
3. Business Recommendations
"""

    response = llm.invoke(prompt)

    return response.content