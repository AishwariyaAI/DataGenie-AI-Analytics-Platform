from src.llm import llm


def generate_pandas_query(question, columns):

    prompt = f"""
You are a Pandas expert.

The dataframe name is df.

Dataset columns:

{columns}

Rules:
1. Return ONLY executable Pandas code.
2. Do not use markdown.
3. Do not use backticks.
4. Do not explain anything.
5. Use only the provided columns.
6. Return a Pandas expression that can be executed directly.
7. Use df as the dataframe name.

Examples:

Question: Show top selling products

Answer:
df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

Question: Show sales by category

Answer:
df.groupby('Category')['Sales'].sum()

Question: Which region has highest profit

Answer:
df.groupby('Region')['Profit'].sum().sort_values(ascending=False)

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content.strip()