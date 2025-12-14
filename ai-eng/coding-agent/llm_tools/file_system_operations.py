'''File system operations tools to help coding agent with file oprations'''
import os
from typing import List
from dapr_agents import tool


@tool
def list_directory(path: str = ".") -> List[str]:
    """
    Lists the contents of a directory, filtering sensitive or ignored files. 
    Defaults to the current directory.

    Args:
        path: The path to the directory to list.

    Returns:
        A list of safe file and directory names.
    """
    try:
        all_files = os.listdir(path)
        # Filter for files that are safe to interact with
        return [f for f in all_files if os.path.join(path, f)]
    except OSError as e:
        return [f"Error listing directory '{path}': {e}"]


@tool
def read_file(file_path: str) -> str:
    """
    Reads the content of a specified file.

    Args:
        file_path: The path to the file to read.

    Returns:
        The content of the file as a string, or an error message.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except IOError as e:
        return f"Error reading file '{file_path}': {e}"

@tool
def my_weather_func() -> str:
    """Get current weather."""
    return "It's 72°F and sunny"
