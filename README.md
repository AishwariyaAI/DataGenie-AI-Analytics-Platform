# 🤖 DataGenie AI Analytics Platform

An AI-powered Natural Language Business Intelligence platform that enables users to analyze datasets using plain English queries. DataGenie converts natural language into executable Pandas operations, generates interactive visualizations, and provides AI-generated business insights using Large Language Models (LLMs).

## 🌐 Live Demo

**Render Deployment:** https://datagenie-ai.onrender.com

---

## 📌 Features

* 📁 Upload any CSV dataset
* 💬 Ask questions in natural language
* 🤖 AI-generated Pandas query generation using Groq LLM
* 📊 Interactive Plotly visualizations
* 🧠 AI-powered business insights
* 📈 Executive dashboard generation
* 📋 Dataset summary and column explorer
* ✅ Data quality analysis (missing values & duplicates)
* 📜 Query history tracking
* 📥 Download analysis results as CSV
* ⚡ Fast execution with performance tracking

---

## 🚀 Example Questions

```
Show top 10 products by sales

Show sales by category

Which region has the highest profit?

Compare profit by region

Show monthly sales trend

Show total sales by state

Top 5 cities by sales

Generate dashboard
```

---

## 🛠️ Tech Stack

| Category               | Technologies         |
| ---------------------- | -------------------- |
| Programming Language   | Python               |
| LLM                    | Groq (Llama 3.3 70B) |
| Framework              | Streamlit            |
| AI Framework           | LangChain            |
| Data Processing        | Pandas               |
| Visualization          | Plotly               |
| Environment Management | Python Dotenv        |
| Version Control        | Git & GitHub         |
| Deployment             | Render               |

---

## 📂 Project Structure

```
DataGenie/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── Superstore.csv
│
├── screenshots/
│
└── src/
    ├── chart_generator.py
    ├── data_loader.py
    ├── data_quality.py
    ├── data_summary.py
    ├── insight_generator.py
    ├── llm.py
    └── query_engine.py
```

---

## 📸 Screenshots

### Dashboard

<img width="1920" height="1080" alt="dataset loader" src="https://github.com/user-attachments/assets/d48f810c-7c0b-4e8d-a466-aebe88402cc6" />


### AI Query Analysis
<img width="1920" height="1080" alt="Analyzer" src="https://github.com/user-attachments/assets/ad31038b-237f-4f52-bce1-43bc09d2eb70" />


### Results
<img width="1920" height="1080" alt="Results" src="https://github.com/user-attachments/assets/7e7ecdb8-0632-4715-9a8f-03b41ddbfd5a" />



### Visualization
<img width="1920" height="1080" alt="visualization" src="https://github.com/user-attachments/assets/1d746f87-6f6b-4c7a-a1de-833e2457b25a" />



### AI Insights
<img width="1920" height="1080" alt="AI insights" src="https://github.com/user-attachments/assets/99532427-e322-453c-92d8-bff9bbe7ffb8" />



---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/AishwariyaAI/DataGenie-AI-Analytics-Platform.git
```

Navigate to the project:

```bash
cd DataGenie-AI-Analytics-Platform
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Run the application:

```bash
streamlit run app.py
```

---

## 📊 Workflow

1. Upload a CSV dataset.
2. Ask a business question in natural language.
3. The LLM converts the request into an executable Pandas query.
4. The generated query is executed on the dataset.
5. Results are displayed as tables and interactive Plotly charts.
6. AI generates business insights based on the analysis.
7. Users can download the analysis results as a CSV file.

---

## 🎯 Key Highlights

* AI-powered Natural Language Analytics
* Dynamic CSV Upload Support
* Automated Pandas Query Generation
* Interactive Business Visualizations
* AI-Generated Business Insights
* Executive Dashboard Mode
* Data Quality Analysis
* Downloadable Analysis Results
* Render Deployment

---

## 📈 Future Enhancements

* PDF Report Generation
* SQL Database Support
* Multiple Chart Recommendations
* User Authentication
* Chat-based Conversation Memory
* Dashboard Export
* Multi-file Dataset Analysis

---

## 👩‍💻 Author

**Aishwariya A**

* GitHub: https://github.com/AishwariyaAI
* Portfolio: https://ai-portfolio-puto.vercel.app/
* LinkedIn: https://www.linkedin.com/in/aishwariyaa

---

## 📄 License

This project is developed for educational and portfolio purposes.
