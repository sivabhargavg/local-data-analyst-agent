from pathlib import Path

import pandas as pd

DATA_FILE = Path("data.csv")


def load_data():
    """Read the CSV file. Return None if it does not exist."""
    if not DATA_FILE.exists():
        return None
    return pd.read_csv(DATA_FILE)


def list_columns():
    """Return the column names of the dataset."""
    df = load_data()
    if df is None:
        return "data.csv not found."
    return ", ".join(df.columns)


def count_rows():
    """Return the number of rows in the dataset."""
    df = load_data()
    if df is None:
        return "data.csv not found."
    return f"The dataset has {len(df)} rows."


def column_average(column: str):
    """Return the average of a numeric column."""
    df = load_data()
    if df is None:
        return "data.csv not found."
    if column not in df.columns:
        return f"Column '{column}' not found. Available columns: {', '.join(df.columns)}"
    if not pd.api.types.is_numeric_dtype(df[column]):
        return f"Column '{column}' is not numeric."
    return f"The average of {column} is {df[column].mean():.2f}"


def top_values(column: str, n: int = 3):
    """Return the most common values in a column."""
    df = load_data()
    if df is None:
        return "data.csv not found."
    if column not in df.columns:
        return f"Column '{column}' not found. Available columns: {', '.join(df.columns)}"
    counts = df[column].value_counts().head(int(n))
    return counts.to_string()


# Tools available to the AI agent
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_columns",
            "description": "List the column names of the dataset.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "count_rows",
            "description": "Count how many rows the dataset has.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "column_average",
            "description": "Calculate the average of a numeric column, for example salary or age.",
            "parameters": {
                "type": "object",
                "properties": {
                    "column": {"type": "string", "description": "Name of the column"}
                },
                "required": ["column"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "top_values",
            "description": "Show the most common values in a column, for example department or city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "column": {"type": "string", "description": "Name of the column"},
                    "n": {"type": "integer", "description": "How many values to show"},
                },
                "required": ["column"],
            },
        },
    },
]


AVAILABLE_FUNCTIONS = {
    "list_columns": list_columns,
    "count_rows": count_rows,
    "column_average": column_average,
    "top_values": top_values,
}