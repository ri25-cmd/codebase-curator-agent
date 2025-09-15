# code_analyzer.py

import ast
import os

def find_functions_without_docstrings(repo_path):
    """
    Analyzes a local repository path to find Python functions missing docstrings.

    Args:
        repo_path (str): The local path to the cloned repository.

    Returns:
        list: A list of dictionaries, where each dict contains the file path,
              function name, and source code of a function without a docstring.
    """
    functions_to_fix = []
    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                
                # Ignore this logic for our own project files if run on itself
                if os.path.basename(root) == 'codebase-curator':
                    continue

                with open(file_path, "r") as f:
                    try:
                        source_code = f.read()
                        tree = ast.parse(source_code)
                        
                        for node in ast.walk(tree):
                            if isinstance(node, ast.FunctionDef):
                                # Check if the function has a docstring
                                if not ast.get_docstring(node):
                                    functions_to_fix.append({
                                        "file_path": file_path,
                                        "function_name": node.name,
                                        "code": ast.get_source_segment(source_code, node)
                                    })
                    except Exception as e:
                        print(f"⚠️ Could not parse {file_path}: {e}")

    return functions_to_fix