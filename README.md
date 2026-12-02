# Local Data Analyst Agent

A local AI agent that answers questions about a CSV file. It runs fully on your own computer with no API key and no internet connection.

Built with **Python, pandas, Ollama (qwen3:4b) and Streamlit**.

## What it does

You ask a question in plain English. The agent picks the right tool, runs it on `data.csv` with pandas, and explains the result.

Example questions:
- What columns does the data have?
- How many rows are there?
- What is the average salary?
- Which city appears most often?

## How it works

- `tools.py`: pandas functions (`list_columns`, `count_rows`, `column_average`, `top_values`) plus the tool menu the model reads
- `agent.py`: sends your question to the model, runs the tool the model asks for, and returns the answer
- `app.py`: Streamlit chat page
- `data.csv`: sample employee data

## How to run

1. Install Ollama from https://ollama.com/download
2. Download the model: `ollama pull qwen3:4b`
3. Create a virtual environment: `python -m venv .venv`
4. Activate it: `.venv\Scripts\Activate.ps1`
5. Install the libraries: `python -m pip install -r requirements.txt`
6. Start the app: `streamlit run app.py`

## What I learned

- How tool use (function calling) lets an AI model request real actions
- How to give a small local model clear tool descriptions and a strict system prompt
- How to check AI answers against the real data
