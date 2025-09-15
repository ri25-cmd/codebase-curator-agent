# prompts.py

def get_docstring_prompt(function_code):
    """
    Generates the prompt for creating a Python docstring.
    """
    prompt = f"""
    You are an expert Python programmer. Your task is to write a concise and clear Google-style docstring for the following Python function.
    Do not include the function signature or any other code in your response, only the docstring itself, enclosed in triple quotes.

    Function Code:
    ```python
    {function_code}
    ```

    Docstring:
    """
    return prompt