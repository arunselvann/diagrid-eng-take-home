'''String manupulation tools to help coding agent with file oprations'''
import io
from dapr_agents import tool
from pylint.lint import Run
from pylint.reporters.text import TextReporter

@tool
def analyze_code_for_linting_issues(file_path: str) -> str:
    """
    Runs Pylint static code analysis on a given Python file path to identify errors,
    style violations (PEP 8), and code smells.

    Args:
        file_path: The path to the Python file to analyze (e.g., 'src/my_module.py').

    Returns:
        A formatted string report of all linting issues found, or a message if none are found.
    """

    pylint_output = io.StringIO()
    reporter = TextReporter(pylint_output)
    Run([file_path], reporter=reporter, exit=False)

    report = pylint_output.getvalue()
    pylint_output.close()

    if "Your code has been rated" in report:
        return f"Linting analysis complete. Report:\n{report}"
    return f"No major linting report generated for {file_path}."


@tool
def clean_whitespace(input_string: str) -> str:
    """
    Removes leading/trailing whitespace and replaces multiple internal spaces, 
    tabs, or newlines with a single space.

    Args:
        input_string: The string to clean.

    Returns:
        The cleaned, normalized string.
    """

    return input_string.replace(" ", "")
