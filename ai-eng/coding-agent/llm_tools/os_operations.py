'''OS operations tools to help coding agent with file oprations'''
import os
from dapr_agents import tool


@tool
def create_directory(directory_path: str) -> str:
    """
    Creates a new directory (folder) at the specified path if it does not already exist.

    Args:
        directory_path: The path of the directory to create.

    Returns:
        A status message indicating success or failure.
    """
    try:
        os.makedirs(directory_path, exist_ok=True)
        return f"Directory created or already exists: {directory_path}"
    except OSError as e:
        return f"Error creating directory {directory_path}: {e}"


@tool
def delete_file(file_path: str) -> str:
    """
    Deletes a file at the specified path.

    Args:
        file_path: The path of the file to delete.

    Returns:
        A status message.
    """
    try:
        os.remove(file_path)
        return f"Deleted file: {file_path}"
    except FileNotFoundError:
        return f"Error: File not found at {file_path}"
    except Exception as e:
        return f"Error deleting file: {e}"
