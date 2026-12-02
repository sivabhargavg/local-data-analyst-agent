import ollama

from tools import TOOLS, AVAILABLE_FUNCTIONS

MODEL = "qwen3:4b"

SYSTEM_PROMPT = """
You are a Data Analyst Helper working with a CSV file called data.csv.

Rules:
1. Never guess numbers. Always use a tool to get facts from the data.
2. If you do not know the column names, use list_columns first.
3. Use column_average for averages and top_values for counts of categories.
4. Explain results in simple, clear English.
5. If a tool returns an error, tell the user what went wrong.
"""


def run_agent(user_input, conversation_history):

    conversation_history.append({"role": "user", "content": user_input})

    while True:

        response = ollama.chat(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}, *conversation_history],
            tools=TOOLS,
        )

        message = response.message

        # No tool required: return the answer
        if not message.tool_calls:
            conversation_history.append(
                {"role": "assistant", "content": message.content}
            )
            return message.content

        # Store the assistant's tool request
        conversation_history.append(message)

        # Execute requested tools
        for tool_call in message.tool_calls:

            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            if function_name not in AVAILABLE_FUNCTIONS:
                result = "Error: Tool not available."
            else:
                try:
                    function = AVAILABLE_FUNCTIONS[function_name]
                    result = function(**arguments)
                except Exception as error:
                    result = f"Tool execution failed: {error}"

            # Return the tool result to the model
            conversation_history.append(
                {"role": "tool", "name": function_name, "content": str(result)}
            )